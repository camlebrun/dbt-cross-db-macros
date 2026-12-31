"""Compile chaque cas pour DuckDB et BigQuery, exécute le SQL, compare.

  uv run python scripts/run.py            compare à results/results.json, sort en erreur si un résultat change
  uv run python scripts/run.py --update   réécrit results/
"""
import datetime as dt
import decimal
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

import clickhouse_connect
import duckdb
import psycopg2
import trino
from google.cloud import bigquery

from cases import CASES

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENGINES = ("duckdb", "bigquery", "postgres", "trino", "clickhouse")
LABELS = ("DuckDB", "BigQuery", "Postgres", "Trino", "ClickHouse")
BOOLEAN_MACROS = {"current_timestamp", "bool_or"}  # ClickHouse répond 0/1
NAMES = [f"c{i:02}_{macro}" for i, (macro, _, _) in enumerate(CASES)]


def compile_models(engine):
    models = ROOT / "models"
    shutil.rmtree(models, ignore_errors=True)
    models.mkdir()
    for name, (_, _, sql) in zip(NAMES, CASES):
        (models / f"{name}.sql").write_text(sql + "\n")
    target = ROOT / "target" / engine
    shutil.rmtree(target, ignore_errors=True)
    failed = {}
    # dbt s'arrête à la première erreur : on retire le cas fautif et on recompile.
    while True:
        run = subprocess.run(
            ["dbt", "compile", "--profiles-dir", ".", "--target", engine, "--target-path", str(target)],
            cwd=ROOT, capture_output=True, text=True,
        )
        if run.returncode == 0:
            break
        log = run.stdout + run.stderr
        bad = [n for n in NAMES if n not in failed and f"{n}.sql" in log]
        if not bad:
            sys.exit(log[-3000:])
        for name in bad:
            failed[name] = "erreur de compilation"
            (models / f"{name}.sql").unlink()
    compiled = {p.stem: p.read_text().strip() for p in target.glob("compiled/**/c*.sql")}
    if engine == "clickhouse":
        # Sans Nullable(), ClickHouse refuse le NULL typé avant même d'atteindre la macro testée.
        compiled = {n: re.sub(r"cast\(null as (\w+)\)", r"cast(null as Nullable(\1))", q) for n, q in compiled.items()}
    for name, (_, _, sql) in zip(NAMES, CASES):  # models/ reste complet après le run
        (models / f"{name}.sql").write_text(sql + "\n")
    return compiled, failed


def normalise(value):
    """Gomme les différences de représentation des clients Python, pas celles des moteurs."""
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, list):
        return "[" + ", ".join(normalise(v) for v in value) + "]"
    if isinstance(value, dt.datetime):
        if value.tzinfo:
            value = value.astimezone(dt.timezone.utc).replace(tzinfo=None)
        # Date ou horodatage à minuit : même valeur, on ne compare pas le type de retour.
        return value.isoformat(" ").removesuffix(" 00:00:00")
    if isinstance(value, decimal.Decimal):
        return format(value.normalize(), "f")
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def executor(engine):
    if engine == "duckdb":
        connection = duckdb.connect()
        return lambda sql: connection.execute(sql).fetchall()
    if engine == "postgres":
        pg = psycopg2.connect(host="127.0.0.1", port=55432, user="xdb", password="xdb", dbname="xdb")
        pg.autocommit = True

        def run_pg(sql):
            with pg.cursor() as cursor:
                cursor.execute(sql)
                return cursor.fetchall()

        return run_pg
    if engine == "trino":
        def run_trino(sql):
            cursor = trino.dbapi.connect(host="127.0.0.1", port=58080, user="xdb", catalog="memory", schema="default").cursor()
            cursor.execute(sql)
            return cursor.fetchall()

        return run_trino
    if engine == "clickhouse":
        ch = clickhouse_connect.get_client(host="127.0.0.1", port=58123, username="xdb", password="xdb")
        return lambda sql: ch.query(sql).result_rows
    client = bigquery.Client(
        project=os.environ["DBT_BQ_PROJECT"], location=os.environ.get("DBT_BQ_LOCATION", "EU")
    )
    config = bigquery.QueryJobConfig(maximum_bytes_billed=10_000_000)
    return lambda sql: [tuple(row) for row in client.query(sql, job_config=config).result()]


def verdict(text):
    """Deux erreurs comptent comme un même comportement, quel que soit le message."""
    return "ERREUR" if text.startswith("ERREUR") else text


def differs(row):
    return len({verdict(row[e]) for e in ENGINES}) > 1


def cell(text):
    return text.replace("|", "\\|")


def main():
    if "DBT_BQ_PROJECT" not in os.environ:
        sys.exit("Définir DBT_BQ_PROJECT (projet GCP qui exécute les requêtes).")
    rows = [{"macro": m, "cas": label} for m, label, _ in CASES]
    for engine in ENGINES:
        compiled, failed = compile_models(engine)
        execute = executor(engine)
        for name, row in zip(NAMES, rows):
            row[f"sql_{engine}"] = " ".join(compiled.get(name, "").split())
            if name in failed:
                row[engine] = "ERREUR: " + failed[name]
                continue
            try:
                result = execute(compiled[name])
                value = result[0][0] if result else "(aucune ligne)"
                if engine == "clickhouse" and row["macro"] in BOOLEAN_MACROS and value in (0, 1):
                    value = bool(value)
                row[engine] = normalise(value)
            except Exception as error:
                message = str(getattr(error, "message", error)).splitlines()[0]
                row[engine] = "ERREUR: " + re.sub(r"^.*?(Error:|query:)\s*", "", message)[:100]

    macros = {r["macro"] for r in rows}
    different = [r for r in rows if differs(r)]
    summary = (
        f"{len(macros)} macros, {len(rows)} cas. {len(different)} cas diffèrent entre les {len(ENGINES)} moteurs, "
        f"sur {len({r['macro'] for r in different})} macros."
    )
    print(summary)
    for r in different:
        print(f"  {r['macro']} | {r['cas']} | " + " | ".join(f"{e}={r[e][:60]}" for e in ENGINES))

    reference = ROOT / "results" / "results.json"
    if "--update" not in sys.argv:
        old = json.loads(reference.read_text())
        key = lambda rs: [(r["macro"], r["cas"], *(verdict(r[e]) for e in ENGINES)) for r in rs]
        sys.exit(0 if key(old) == key(rows) else "Résultats différents de results/results.json")

    reference.parent.mkdir(exist_ok=True)
    reference.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n")
    table = ["# Résultats", "", summary, "", "| | Macro | Cas | " + " | ".join(LABELS) + " |", "|---" * (3 + len(ENGINES)) + "|"]
    table += [
        f"| {'≠' if differs(r) else ''} | `{r['macro']}` | {cell(r['cas'])} | {' | '.join(cell(r[e]) for e in ENGINES)} |"
        for r in rows
    ]
    (ROOT / "results" / "RESULTS.md").write_text("\n".join(table) + "\n")


if __name__ == "__main__":
    main()

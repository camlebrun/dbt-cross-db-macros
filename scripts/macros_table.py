"""Écrit results/MACROS.md : le SQL généré par chaque macro sur chaque moteur, depuis results.json."""
import json
import pathlib

from run import ENGINES, LABELS, differs

RESULTS = pathlib.Path(__file__).resolve().parent.parent / "results"


def cell(row, engine):
    sql = row[f"sql_{engine}"].removeprefix("select ").replace(" as r", "", 1) or "(ne compile pas)"
    return "`" + sql.replace("|", "\\|") + "`"


rows = json.loads((RESULTS / "results.json").read_text())
macros = dict.fromkeys(r["macro"] for r in rows)
lines = [
    "# SQL généré par macro et par moteur",
    "",
    "Pour chaque macro, le premier cas qui diffère entre les moteurs, sinon le premier cas testé. "
    "`≠` : au moins un cas donne un résultat différent. Fichier généré par `scripts/macros_table.py`.",
    "",
    "| | Macro | Cas | " + " | ".join(LABELS) + " |",
    "|---" * (3 + len(ENGINES)) + "|",
]
for macro in macros:
    cases = [r for r in rows if r["macro"] == macro]
    row = next((r for r in cases if differs(r)), cases[0])
    label = row["cas"].replace("|", "\\|")
    lines.append(f"| {'≠' if differs(row) else ''} | `{macro}` | {label} | " + " | ".join(cell(row, e) for e in ENGINES) + " |")
(RESULTS / "MACROS.md").write_text("\n".join(lines) + "\n")
print(len(macros), "macros")

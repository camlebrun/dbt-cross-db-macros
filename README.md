# Les macros cross-database de dbt donnent-elles le même résultat ?

Les [38 macros cross-database](https://docs.getdbt.com/reference/dbt-jinja-functions/cross-database-macros) de dbt, compilées puis exécutées sur DuckDB, BigQuery, Postgres, Trino et ClickHouse.

**Résultat : 19 cas sur 65 ne se comportent pas pareil sur les cinq moteurs**, sur 18 macros. Le tableau complet est dans [results/RESULTS.md](results/RESULTS.md), le SQL généré par macro et par moteur dans [results/MACROS.md](results/MACROS.md), et celui de chaque cas dans [results/results.json](results/results.json).

## Quelques écarts

| Cas | Ce qui se passe |
|---|---|
| `date_trunc` à la semaine | La semaine commence le dimanche sur BigQuery, le lundi sur les quatre autres. |
| `datediff` en semaines | DuckDB, BigQuery et Postgres comptent les passages du dimanche, Trino et ClickHouse ceux du lundi. |
| `type_int` sur 3 000 000 000 | BigQuery accepte, ClickHouse renvoie `-1294967296` sans erreur, les trois autres refusent. |
| `safe_cast('abc')` | `NULL` sur DuckDB, BigQuery et Trino, erreur sur Postgres et ClickHouse. |
| `length('é€a')` | 6 sur ClickHouse (octets), 3 ailleurs. |
| `dbt.date()` | Échoue sur Trino et ClickHouse avec ces adaptateurs. |

## Versions

| Composant | Version |
|---|---|
| dbt Core | 1.12.8 |
| Adaptateurs | duckdb 1.12.0, bigquery 1.12.5, postgres 1.11.0, trino 1.12.0, clickhouse 1.10.4 |
| Moteurs | DuckDB 1.5.5, Postgres 17.12, Trino 484, ClickHouse 26.12.13.5, BigQuery (service) |

Les résultats valent pour ces versions. Une autre version d'adaptateur peut écrire un autre SQL.

## Relancer le test

Il faut [uv](https://docs.astral.sh/uv/), Docker, et un projet GCP avec BigQuery, authentifié par `gcloud auth application-default login`.

```bash
docker compose up -d          # Postgres, Trino, ClickHouse ; attendre qu'ils répondent
export DBT_BQ_PROJECT=mon-projet-gcp
uv run python scripts/run.py  # échoue si un résultat diffère de results/results.json
docker compose down
```

`--update` réécrit `results/`. Les requêtes BigQuery portent sur des valeurs écrites en dur : elles ne lisent aucune table et ne créent rien.

Les identifiants de `compose.yaml` et `profiles.yml` sont jetables. Les ports ne sont ouverts que sur la machine locale.

## Comment lire les résultats

- `≠` : les cinq moteurs ne se comportent pas pareil.
- Deux erreurs comptent comme un même comportement, même si les messages diffèrent.
- `1.0` et `1`, ou une date et un horodatage à minuit, sont comptés comme égaux. Le type de retour n'est donc pas comparé.
- Pour ClickHouse, le banc réécrit `cast(null as T)` en `cast(null as Nullable(T))`, sinon l'erreur survient avant la macro testée.

## Limites

- 65 cas, soit un ou quelques cas par macro. Ce n'est pas une suite exhaustive.
- Des valeurs écrites en dur, pas des données de production.
- Certains cas sortent volontairement du cadre prévu (apostrophe non échappée, date impossible, `last_day` à l'année) : ils montrent un comportement, pas un défaut de la macro.

## Macros maison pour les écarts

Le dossier [exemples](exemples) est un petit projet dbt à part. Il contient un modèle portable et des macros qui corrigent certains écarts, chacune avec ses tests.

| Macro | `dispatch` | Ce qu'elle fait |
|---|---|---|
| `week_start` | oui | La semaine commence le lundi partout |
| `weeks_between` | non | Nombre de semaines entre deux dates. Échoue sur ClickHouse si une date est `NULL` |
| `to_utc` | oui | Texte avec décalage horaire vers un horodatage UTC |
| `safe_right` | non | Derniers caractères, même si le texte est plus court |
| `safe_int` | oui | Texte vers entier, `NULL` si la valeur est invalide |
| `full_days_between` | non | Jours complets entre deux horodatages, comme `date_diff` natif sur Trino |
| `median_low` | oui | Médiane basse exacte : une valeur présente dans les données |

`models/deux_versions` montre un modèle écrit deux fois, une par moteur. `surcharge/` est un second projet, où `dbt.date_trunc` est remplacée pour BigQuery : `cd exemples/surcharge && uv run dbt test --profiles-dir ../.. --target bigquery`.

`safe_int` ne donne pas le même résultat partout : `'12.5'` devient 13 sur DuckDB et `NULL` ailleurs, `' 7 '` donne `NULL` sur ClickHouse et 7 ailleurs, et `'3000000000'` ne passe que sur BigQuery. Sur Postgres, elle demande la version 16 ou plus récente, et une colonne plutôt qu'une constante.

```bash
cd exemples
uv run dbt build --profiles-dir .. --target duckdb   # ou trino : crée les modèles et lance tous les tests
uv run dbt test --profiles-dir .. --target bigquery  # ou postgres, clickhouse : teste les macros sans rien créer
```

`models/orders.sql` est le modèle portable, `models/orders_natif.sql` sa version en SQL natif. Les tests `assert_reecriture` et `assert_reecriture_lignes` les comparent sur le même moteur. Sur Trino, `assert_datediff_trino` montre que `date_diff` natif et `dbt.datediff` ne comptent pas la même chose.

## Mesures complémentaires (31 décembre 2026)

**`safe_cast` selon la version de dbt, sur DuckDB.** `dbt compile` avec dbt 2.0.20 génère `cast('abc' as integer)`. Avec dbt Core 1.12.8, il génère `try_cast('abc' as integer)`.

**Partitions BigQuery.** Octets lus en simulation (`dry_run`) pour filtrer un mois :

| Table publique | Partition | Plage de dates | `dbt.date_trunc` |
|---|---|---|---|
| `google_trends.top_terms` (décembre 2026) | `DATE` | 268 242 240 | 268 242 240 |
| `wikipedia.pageviews_2024` (janvier 2024) | `TIMESTAMP` | 40 990 139 736 | 40 990 139 736 |
| `noaa_global_forecast_system.NOAA_GFS0P25` (janvier 2024) | `DATETIME` | 1 030 649 312 | 125 223 891 408 |

Sur la partition `DATETIME`, `datetime_trunc` écrit à la main lit autant que la macro. Ajouter la plage de dates au filtre ramène la lecture à 1 030 649 312 octets. Avec la plage dans le filtre et la macro dans le `select`, la lecture est aussi de 1 030 649 312 octets.

**Médiane de 170, 175, 180 et 190.** `approx_quantiles(x, 2)[offset(1)]` donne 175 sur BigQuery, `median` 177,5 sur DuckDB et ClickHouse, `percentile_cont(0.5)` 177,5 sur Postgres, `approx_percentile(x, 0.5)` 180 sur Trino. `median_low` donne 175 partout.

**Filtre par plage.** `c >= cast('2026-03-01' as date) and c < cast('2026-04-01' as date)` fonctionne sur les cinq moteurs, pour une colonne date et une colonne horodatage (`DATETIME` sur BigQuery). Avec des bornes en texte (`c >= '2026-03-01'`), Trino répond « Cannot apply operator: date <= varchar(10) ».

**Remplacer une macro de dbt.** Une macro `bigquery__date_trunc` placée dans le projet est utilisée à la place de celle de dbt, sans réglage `dispatch` dans `dbt_project.yml`. Voir `exemples/surcharge`.

## Ajouter un cas

Ajouter une ligne dans [scripts/cases.py](scripts/cases.py) : le nom de la macro, une description, et un `select` dbt qui renvoie une colonne `r`. Puis relancer avec `--update`. Le dossier `models/` est généré à partir de ce fichier.

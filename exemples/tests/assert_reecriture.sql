-- Compare le modèle natif et le modèle réécrit avec les macros, sur le même moteur.
{{ config(enabled = target.type in ('trino', 'duckdb')) }}
(select * from {{ ref('orders_natif') }} {{ dbt.except() }} select * from {{ ref('orders') }})
union all
(select * from {{ ref('orders') }} {{ dbt.except() }} select * from {{ ref('orders_natif') }})

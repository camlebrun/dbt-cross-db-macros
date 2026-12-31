-- except ignore les doublons : on vérifie aussi le nombre de lignes.
{{ config(enabled = target.type in ('trino', 'duckdb')) }}
select 1 as ecart
where (select count(*) from {{ ref('orders_natif') }}) <> (select count(*) from {{ ref('orders') }})

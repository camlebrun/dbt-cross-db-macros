-- ClickHouse exclu : type_int y génère un Int32, qui refuse NULL.
{{ config(enabled = target.type != "clickhouse") }}
with cases as (select nullif(cast('2026-01-03' as date), cast('2026-01-03' as date)) as a, cast('2026-01-04' as date) as b)
select * from (select {{ weeks_between('a', 'b') }} as actual from cases) as t where actual is not null

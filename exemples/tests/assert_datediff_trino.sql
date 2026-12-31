-- Trino : date_diff natif compte les périodes complètes, dbt.datediff les changements de jour ou de mois.
{{ config(enabled = target.type == 'trino') }}
with cases as (
    select timestamp '2026-01-01 23:00:00' as a, timestamp '2026-01-02 01:00:00' as b, date '2026-01-31' as c, date '2026-02-01' as d
)
select * from cases
where date_diff('day', a, b) <> 0 or {{ dbt.datediff('a', 'b', 'day') }} <> 1
   or date_diff('month', c, d) <> 0 or {{ dbt.datediff('c', 'd', 'month') }} <> 1

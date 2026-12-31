with cases as (select cast('2026-03-18' as date) as d)
select d from cases
where cast({{ dbt.date_trunc('week', 'd') }} as date) <> cast('2026-03-16' as date)
   or cast({{ dbt.date_trunc('month', 'd') }} as date) <> cast('2026-03-01' as date)

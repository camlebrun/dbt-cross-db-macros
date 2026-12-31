with cases as (
    select cast('2026-03-15 23:30:00' as {{ dbt.type_timestamp() }}) as d, cast('2026-03-09' as date) as expected
),
results as (select cast({{ week_start('d') }} as date) as actual, expected from cases)
select * from results
where actual <> expected or (actual is null) <> (expected is null)

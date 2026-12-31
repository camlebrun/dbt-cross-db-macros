with cases as (select '2026-03-09 12:00:00+02:00' as x, cast('2026-03-09 10:00:00' as {{ dbt.type_timestamp() }}) as expected),
results as (select {{ to_utc('x') }} as actual, expected from cases)
select * from results
where actual <> expected or (actual is null) <> (expected is null)

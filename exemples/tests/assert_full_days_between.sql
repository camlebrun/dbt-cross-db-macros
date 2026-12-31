with cases as (
    select cast('2026-01-01 23:00:00' as {{ dbt.type_timestamp() }}) as a, cast('2026-01-02 01:00:00' as {{ dbt.type_timestamp() }}) as b, 0 as expected
    union all select cast('2026-01-01 23:00:00' as {{ dbt.type_timestamp() }}), cast('2026-01-02 23:00:00' as {{ dbt.type_timestamp() }}), 1
    union all select cast('2026-01-01 00:00:00' as {{ dbt.type_timestamp() }}), cast('2026-01-04 12:00:00' as {{ dbt.type_timestamp() }}), 3
),
results as (select {{ full_days_between('a', 'b') }} as actual, expected from cases)
select * from results
where actual <> expected or actual is null

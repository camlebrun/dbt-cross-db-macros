with cases as (
    select cast('2026-01-03' as date) as a, cast('2026-01-04' as date) as b, 0 as expected
    union all select cast('2026-01-04' as date), cast('2026-01-05' as date), 1
    union all select cast('2026-01-26' as date), cast('2026-01-05' as date), -3
),
results as (select {{ weeks_between('a', 'b') }} as actual, expected from cases)
select * from results
where actual <> expected or (actual is null) <> (expected is null)

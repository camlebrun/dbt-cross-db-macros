with cases as (
    select cast('2026-03-18' as date) as d, cast('2026-03-16' as date) as expected
    union all select cast('2026-03-15' as date), cast('2026-03-09' as date)
    union all select cast('2026-03-16' as date), cast('2026-03-16' as date)
    union all select nullif(cast('2026-03-16' as date), cast('2026-03-16' as date)), nullif(cast('2026-03-16' as date), cast('2026-03-16' as date))
),
results as (select d, {{ week_start('d') }} as actual, expected from cases)
select * from results
where actual <> expected or (actual is null) <> (expected is null)

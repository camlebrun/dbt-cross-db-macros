with cases as (
    select 'abc' as x, 'abc' as expected
    union all select 'abcdefghijkl', 'cdefghijkl'
    union all select '', ''
),
results as (select {{ safe_right('x', 10) }} as actual, expected from cases)
select * from results
where actual <> expected or (actual is null) <> (expected is null)

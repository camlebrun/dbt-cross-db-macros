-- Le group by empêche Postgres de réduire le jeu de test à des constantes, qu'il convertirait avant le case.
with cases as (
    select x, max(expected) as expected
    from (
        select '12' as x, nullif(12, 0) as expected
        union all select 'abc', nullif(0, 0)
    ) as t
    group by x
),
results as (select {{ safe_int('x') }} as actual, expected from cases)
select * from results
where actual <> expected or (actual is null) <> (expected is null)

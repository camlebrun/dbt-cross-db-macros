with prix as (
    select 'pair' as cas, 170 as x union all select 'pair', 175 union all select 'pair', 180 union all select 'pair', 190
    union all select 'impair', 3 union all select 'impair', 1 union all select 'impair', 2
    union all select 'seul', 5
),
results as (select cas, {{ median_low('x') }} as actual from prix group by cas)
select * from results
where actual <> case cas when 'pair' then 175 when 'impair' then 2 else 5 end or actual is null

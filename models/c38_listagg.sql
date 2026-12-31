select {{ dbt.listagg("x", "','", "order by x", 2) }} as r from (select 'b' as x union all select 'a' union all select 'b') as t

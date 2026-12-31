select {{ dbt.listagg("distinct x", "','", "order by x") }} as r from (select 'b' as x union all select 'a' union all select 'b') as t

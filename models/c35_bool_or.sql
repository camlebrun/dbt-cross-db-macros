select {{ dbt.bool_or("x") }} as r from (select cast(null as boolean) as x) as t

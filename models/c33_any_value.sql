select {{ dbt.any_value("x") }} as r from (select 7 as x) as t

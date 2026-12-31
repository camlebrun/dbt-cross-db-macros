select {{ dbt.bool_or("x") }} as r from (select false as x union all select true union all select cast(null as boolean)) as t

select {{ dbt.cast("'abc'", dbt.type_int()) }} as r

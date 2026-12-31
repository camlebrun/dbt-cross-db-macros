select {{ dbt.safe_cast("'abc'", dbt.type_int()) }} as r

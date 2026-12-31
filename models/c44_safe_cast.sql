select {{ dbt.safe_cast("'12'", dbt.type_int()) }} as r

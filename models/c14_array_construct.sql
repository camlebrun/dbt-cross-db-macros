select {{ dbt.array_construct([], dbt.type_int()) }} as r

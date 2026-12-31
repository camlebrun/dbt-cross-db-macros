select {{ dbt.array_concat(dbt.array_construct([1]), dbt.array_construct([2])) }} as r

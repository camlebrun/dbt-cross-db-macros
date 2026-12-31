select {{ dbt.array_append(dbt.array_construct([1,2]), 3) }} as r

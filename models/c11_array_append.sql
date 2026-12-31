select {{ dbt.array_append(dbt.array_construct([1,2]), "cast(null as {})".format(dbt.type_int())) }} as r

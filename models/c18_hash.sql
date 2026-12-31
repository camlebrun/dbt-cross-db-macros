select {{ dbt.hash("cast(null as {})".format(dbt.type_string())) }} as r

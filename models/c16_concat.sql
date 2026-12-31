select {{ dbt.concat(["'a'", "cast(null as {})".format(dbt.type_string())]) }} as r

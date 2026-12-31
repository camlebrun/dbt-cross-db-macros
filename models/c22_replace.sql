select {{ dbt.replace("'a-a'", "'-'", "'_'") }} as r

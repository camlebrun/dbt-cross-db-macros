select {{ dbt.split_part("'1|2|3'", "'|'", -1) }} as r

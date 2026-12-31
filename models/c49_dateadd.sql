select {{ dbt.dateadd("day", 1, "cast('2016-03-09' as date)") }} as r

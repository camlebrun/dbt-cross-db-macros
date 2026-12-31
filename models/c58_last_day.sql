select {{ dbt.last_day("cast('2028-02-10' as date)", "month") }} as r

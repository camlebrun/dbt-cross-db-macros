select {{ dbt.dateadd("month", 1, "cast('2026-01-31' as date)") }} as r

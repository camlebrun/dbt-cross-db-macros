select {{ dbt.date_trunc("month", "cast('2026-03-18' as date)") }} as r

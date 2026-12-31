select {{ dbt.date_trunc("week", "cast('2026-03-18' as date)") }} as r

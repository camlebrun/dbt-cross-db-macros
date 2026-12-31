select {{ dbt.last_day("cast('2026-02-10' as date)", "year") }} as r

select {{ dbt.last_day("cast('2026-02-10' as date)", "quarter") }} as r

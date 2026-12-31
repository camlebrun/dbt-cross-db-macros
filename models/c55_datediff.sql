select {{ dbt.datediff("cast('2026-01-04' as date)", "cast('2026-01-05' as date)", "week") }} as r

select {{ dbt.datediff("cast('2025-12-31' as date)", "cast('2026-01-01' as date)", "year") }} as r

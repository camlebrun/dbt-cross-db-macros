select {{ dbt.datediff("cast('2026-01-01' as date)", "cast('2026-01-31' as date)", "day") }} as r

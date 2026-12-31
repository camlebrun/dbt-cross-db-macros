select {{ dbt.datediff("cast('2026-01-31' as date)", "cast('2026-02-01' as date)", "month") }} as r

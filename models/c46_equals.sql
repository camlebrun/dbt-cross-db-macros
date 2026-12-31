select case when {{ dbt.equals('cast(null as date)','cast(null as date)') }} then 'vrai' else 'faux' end as r

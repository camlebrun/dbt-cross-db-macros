select case when {{ dbt.equals('1','1') }} then 'vrai' else 'faux' end as r

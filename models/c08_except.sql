select count(*) as r from (select a from (select 1 as a union all select 1) as u {{ dbt.except() }} select 2) as t

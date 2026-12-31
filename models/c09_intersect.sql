select count(*) as r from (select a from (select 1 as a union all select 1) as u {{ dbt.intersect() }} select 1) as t

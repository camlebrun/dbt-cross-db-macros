-- Le test montré dans l'article.
with cases as (
    select cast('2026-03-18' as date) as d
)
select d
from cases
where {{ week_start('d') }} <> cast('2026-03-16' as date)
   or {{ week_start('d') }} is null

with orders as (
    select 1 as order_id, cast('2026-03-18' as date) as ordered_at, cast('2026-03-21' as date) as shipped_at, '3' as quantity
    union all
    select 2, cast('2026-03-30' as date), cast('2026-04-02' as date), '12'
)
select
    order_id,
    {{ dbt.date_trunc('month', 'ordered_at') }} as order_month,
    {{ dbt.datediff('ordered_at', 'shipped_at', 'day') }} as days_to_ship,
    {{ dbt.safe_cast('quantity', dbt.type_int()) }} as quantity
from orders

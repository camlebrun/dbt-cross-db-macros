{{ config(enabled = target.type in ('trino', 'duckdb')) }}
select
    order_id,
    date_trunc('month', ordered_at) as order_month,
    date_diff('day', ordered_at, shipped_at) as days_to_ship,
    try_cast(quantity as integer) as quantity
from {{ ref('stg_orders') }}

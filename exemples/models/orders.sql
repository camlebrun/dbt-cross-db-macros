select
    order_id,
    cast({{ dbt.date_trunc('month', 'ordered_at') }} as date) as order_month,
    {{ dbt.datediff('ordered_at', 'shipped_at', 'day') }} as days_to_ship,
    {{ dbt.safe_cast('quantity', dbt.type_int()) }} as quantity
from {{ ref('stg_orders') }}

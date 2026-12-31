{{ config(enabled = target.type == 'trino') }}
select order_id from {{ ref('stg_orders') }} where regexp_like(quantity, '^1')

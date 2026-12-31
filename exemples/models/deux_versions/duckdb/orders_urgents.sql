{{ config(enabled = target.type == 'duckdb') }}
select order_id from {{ ref('stg_orders') }} where regexp_matches(quantity, '^1')

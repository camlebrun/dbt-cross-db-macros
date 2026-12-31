{# Texte avec décalage ('2026-03-09 12:00:00+02:00') vers un horodatage UTC. #}
{% macro to_utc(expression) %}
  {{ return(adapter.dispatch('to_utc')(expression)) }}
{% endmacro %}

{% macro default__to_utc(expression) %}
  cast({{ expression }} as timestamp with time zone) at time zone 'UTC'
{% endmacro %}

{% macro bigquery__to_utc(expression) %}
  cast({{ expression }} as timestamp)
{% endmacro %}

{% macro trino__to_utc(expression) %}
  cast(cast({{ expression }} as timestamp with time zone) at time zone 'UTC' as timestamp)
{% endmacro %}

{% macro clickhouse__to_utc(expression) %}
  parseDateTimeBestEffort({{ expression }}, 'UTC')
{% endmacro %}

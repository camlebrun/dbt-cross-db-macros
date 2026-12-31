{% macro week_start(date_expression) %}
  {{ return(adapter.dispatch('week_start')(date_expression)) }}
{% endmacro %}

{% macro default__week_start(date_expression) %}
  {{ dbt.date_trunc('week', date_expression) }}
{% endmacro %}

{% macro bigquery__week_start(date_expression) %}
  date_trunc({{ date_expression }}, isoweek)
{% endmacro %}

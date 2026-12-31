{% macro safe_int(expression) %}
  {{ return(adapter.dispatch('safe_int')(expression)) }}
{% endmacro %}

{% macro default__safe_int(expression) %}
  {{ dbt.safe_cast(expression, dbt.type_int()) }}
{% endmacro %}

{% macro postgres__safe_int(expression) %}
  case when pg_input_is_valid({{ expression }}, 'integer') then cast({{ expression }} as integer) end
{% endmacro %}

{% macro clickhouse__safe_int(expression) %}
  toInt32OrNull({{ expression }})
{% endmacro %}

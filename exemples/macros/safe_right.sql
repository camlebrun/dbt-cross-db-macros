{% macro safe_right(expression, length) %}
  case when {{ dbt.length(expression) }} <= {{ length }} then {{ expression }} else {{ dbt.right(expression, length) }} end
{% endmacro %}

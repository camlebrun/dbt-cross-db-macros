{% macro weeks_between(first_date, second_date) %}
  cast({{ dbt.datediff(week_start(first_date), week_start(second_date), 'day') }} / 7 as {{ dbt.type_int() }})
{% endmacro %}

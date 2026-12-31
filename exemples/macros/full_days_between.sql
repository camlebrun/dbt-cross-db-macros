{# Jours complets entre deux horodatages, comme date_diff('day') natif de Trino. Précision : la seconde. #}
{% macro full_days_between(first_ts, second_ts) %}
  cast(floor({{ dbt.datediff(first_ts, second_ts, 'second') }} / 86400) as {{ dbt.type_int() }})
{% endmacro %}

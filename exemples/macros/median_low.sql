{# Médiane basse exacte : une valeur présente dans les données, la plus petite des deux du milieu si leur nombre est pair. #}
{% macro median_low(expression) %}
  {{ return(adapter.dispatch('median_low')(expression)) }}
{% endmacro %}

{% macro default__median_low(expression) %}
  percentile_disc(0.5) within group (order by {{ expression }})
{% endmacro %}

{% macro bigquery__median_low(expression) %}
  array_agg({{ expression }} ignore nulls order by {{ expression }})[safe_offset(div(count({{ expression }}) - 1, 2))]
{% endmacro %}

{% macro trino__median_low(expression) %}
  element_at(array_agg({{ expression }} order by {{ expression }}) filter (where {{ expression }} is not null), cast((count({{ expression }}) + 1) / 2 as integer))
{% endmacro %}

{% macro clickhouse__median_low(expression) %}
  arrayElement(arraySort(groupArray({{ expression }})), intDiv(count({{ expression }}) + 1, 2))
{% endmacro %}

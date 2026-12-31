{% macro bigquery__date_trunc(datepart, date) %}
  timestamp_trunc(cast({{ date }} as timestamp), {{ 'isoweek' if datepart | lower == 'week' else datepart }})
{% endmacro %}

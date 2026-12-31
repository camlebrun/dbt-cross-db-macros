select {{ dbt.cast("'2016-03-09'", api.Column.translate_type("date")) }} as r

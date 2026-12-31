select {{ dbt.cast_bool_to_text("cast(null as boolean)") }} as r

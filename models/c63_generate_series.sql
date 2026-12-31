select concat(cast(count(*) as {{ dbt.type_string() }}), ' ', cast(cast(sum(generated_number) as {{ dbt.type_bigint() }}) as {{ dbt.type_string() }})) as r from ({{ dbt.generate_series(10) }}) as t

select {{ dbt.concat(["'a'", "'-'", "'b'"]) }} as r

# Résultats

38 macros, 65 cas. 19 cas diffèrent entre les 5 moteurs, sur 18 macros.

| | Macro | Cas | DuckDB | BigQuery | Postgres | Trino | ClickHouse |
|---|---|---|---|---|---|---|---|
|  | `type_bigint` | max int64 | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 |
|  | `type_boolean` | 'true' | true | true | true | true | true |
| ≠ | `type_float` | '48.856614' | 48.85661315917969 | 48.856614 | 48.856614 | 48.856614 | 48.85661315917969 |
| ≠ | `type_int` | '3000000000' | ERREUR: Could not convert string '3000000000' to INT32 | 3000000000 | ERREUR: value "3000000000" is out of range for type integer | ERREUR: Cannot cast '3000000000' to INT | -1294967296 |
| ≠ | `type_numeric` | '1.1234567891' | 1.123457 | 1.123456789 | 1.123457 | 1.123457 | 1.123456 |
|  | `type_string` | 'abc' | abc | abc | abc | abc | abc |
| ≠ | `type_timestamp` | '12:00+02:00' | 2026-03-09 12:00:00 | 2026-03-09 10:00:00 | 2026-03-09 12:00:00 | 2026-03-09 12:00:00 | 2026-03-09 10:00:00 |
|  | `current_timestamp` | non nul | true | true | true | true | true |
| ≠ | `except` | {1,1} moins {2} | 1 | 1 | 1 | 1 | 2 |
|  | `intersect` | {1,1} et {1} | 1 | 1 | 1 | 1 | 1 |
|  | `array_append` | [1,2] + 3 | [1, 2, 3] | [1, 2, 3] | [1, 2, 3] | [1, 2, 3] | [1, 2, 3] |
| ≠ | `array_append` | [1,2] + null | [1, 2, NULL] | ERREUR: Array cannot have a null element; error in writing field r; reason: invalidQuery, location: query, m | [1, 2, NULL] | [1, 2, NULL] | [1, 2, NULL] |
|  | `array_concat` | [1] + [2] | [1, 2] | [1, 2] | [1, 2] | [1, 2] | [1, 2] |
|  | `array_construct` | chaînes | [blue, green] | [blue, green] | [blue, green] | [blue, green] | [blue, green] |
| ≠ | `array_construct` | vide | [] | [] | [] | NULL | [] |
|  | `concat` | 'a','-','b' | a-b | a-b | a-b | a-b | a-b |
|  | `concat` | 'a', NULL | NULL | NULL | NULL | NULL | NULL |
|  | `hash` | 'Pennsylvania' | 9ac31dfb3a2f5b994f4009eb0a3c0949 | 9ac31dfb3a2f5b994f4009eb0a3c0949 | 9ac31dfb3a2f5b994f4009eb0a3c0949 | 9ac31dfb3a2f5b994f4009eb0a3c0949 | 9ac31dfb3a2f5b994f4009eb0a3c0949 |
|  | `hash` | NULL | NULL | NULL | NULL | NULL | NULL |
| ≠ | `length` | 'é€a' | 3 | 3 | 3 | 3 | 6 |
| ≠ | `position` | '-' dans 'é-b' | 2 | 2 | 2 | 2 | 3 |
|  | `position` | absent | 0 | 0 | 0 | 0 | 0 |
| ≠ | `replace` | 'a-a', '-' par '_' | a_a | a_a | a_a | a_a | ERREUR: Received ClickHouse exception, code: 62, server response: Code: 62. DB::Exception: Syntax error: fai |
|  | `right` | 'abcde', 3 | cde | cde | cde | cde | cde |
|  | `right` | 'abc', 0 |  |  |  |  |  |
| ≠ | `right` | 'abc', 10 | abc | abc | abc |  | abc |
|  | `split_part` | 1re partie | 1 | 1 | 1 | 1 | 1 |
|  | `split_part` | partie -1 | 3 | 3 | 3 | 3 | 3 |
| ≠ | `split_part` | partie 9 (absente) | NULL | NULL |  | NULL |  |
|  | `escape_single_quotes` | they're | they're | they're | they're | they're | they're |
|  | `string_literal` | Pennsylvania | Pennsylvania | Pennsylvania | Pennsylvania | Pennsylvania | Pennsylvania |
|  | `string_literal` | O'Brien (échappé avant) | O'Brien | O'Brien | O'Brien | O'Brien | O'Brien |
| ≠ | `string_literal` | O'Brien (brut) | ERREUR: unterminated quoted string at or near "' as r" | O'Brien | ERREUR: unterminated quoted string at or near "' as r" | ERREUR: line 1:16: mismatched input '''. Expecting: ',', 'EXCEPT', 'FETCH', 'FROM', 'GROUP', 'HAVING', 'INTE | ERREUR: Received ClickHouse exception, code: 62, server response: Code: 62. DB::Exception: Single quoted str |
|  | `any_value` | une seule valeur | 7 | 7 | 7 | 7 | 7 |
|  | `bool_or` | false, true, NULL | true | true | true | true | true |
|  | `bool_or` | NULL seul | NULL | NULL | NULL | NULL | NULL |
|  | `listagg` | trié | a,b,b | a,b,b | a,b,b | a,b,b | a,b,b |
| ≠ | `listagg` | distinct | a,b | a,b | a,b | a,b | ERREUR: Received ClickHouse exception, code: 190, server response: Code: 190. DB::Exception: The argument 1  |
|  | `listagg` | limit 2 | a,b | a,b | a,b | a,b | a,b |
|  | `cast` | '2016-03-09' en date | 2016-03-09 | 2016-03-09 | 2016-03-09 | 2016-03-09 | 2016-03-09 |
|  | `cast` | 'abc' en entier | ERREUR: Could not convert string 'abc' to INT32 | ERREUR: Bad int64 value: abc; reason: invalidQuery, location: query, message: Bad int64 value: abc | ERREUR: invalid input syntax for type integer: "abc" | ERREUR: Cannot cast 'abc' to INT | ERREUR: Received ClickHouse exception, code: 6, server response: Code: 6. DB::Exception: Cannot parse string |
|  | `cast_bool_to_text` | true | true | true | true | true | true |
|  | `cast_bool_to_text` | null | NULL | NULL | NULL | NULL | NULL |
| ≠ | `safe_cast` | 'abc' en entier | NULL | NULL | ERREUR: invalid input syntax for type integer: "abc" | NULL | ERREUR: Received ClickHouse exception, code: 6, server response: Code: 6. DB::Exception: Cannot parse string |
|  | `safe_cast` | '12' en entier | 12 | 12 | 12 | 12 | 12 |
|  | `equals` | 1 = 1 | vrai | vrai | vrai | vrai | vrai |
|  | `equals` | NULL = NULL | faux | faux | faux | faux | faux |
| ≠ | `date` | 2023, 10, 4 | 2023-10-04 | 2023-10-04 | 2023-10-04 | ERREUR: Failed to tokenize string [Y] at offset [0] | ERREUR: Received ClickHouse exception, code: 46, server response: Code: 46. DB::Exception: Function with nam |
|  | `date` | 2023, 2, 30 | ERREUR: Date out of range: 2023-2-30 | ERREUR: Input calculates to invalid date: 2023-02-30; reason: invalidQuery, location: query, message: Input  | ERREUR: erreur de compilation | ERREUR: erreur de compilation | ERREUR: erreur de compilation |
|  | `dateadd` | 09/03/2016 + 1 jour | 2016-03-10 | 2016-03-10 | 2016-03-10 | 2016-03-10 | 2016-03-10 |
|  | `dateadd` | 31/01 + 1 mois | 2026-02-28 | 2026-02-28 | 2026-02-28 | 2026-02-28 | 2026-02-28 |
|  | `datediff` | jours, 01/01 → 31/01 | 30 | 30 | 30 | 30 | 30 |
|  | `datediff` | mois, 31/01 → 01/02 | 1 | 1 | 1 | 1 | 1 |
|  | `datediff` | années, 31/12 → 01/01 | 1 | 1 | 1 | 1 | 1 |
| ≠ | `datediff` | semaines, sam. 03/01 → dim. 04/01 | 1 | 1 | 1 | 0 | 0 |
| ≠ | `datediff` | semaines, dim. 04/01 → lun. 05/01 | 0 | 0 | 0 | 1 | 1 |
|  | `date_trunc` | mois de 18/03 | 2026-03-01 | 2026-03-01 | 2026-03-01 | 2026-03-01 | 2026-03-01 |
| ≠ | `date_trunc` | semaine du mer. 18/03 | 2026-03-16 | 2026-03-15 | 2026-03-16 | 2026-03-16 | 2026-03-16 |
|  | `last_day` | mois, février 2028 | 2028-02-29 | 2028-02-29 | 2028-02-29 | 2028-02-29 | 2028-02-29 |
|  | `last_day` | trimestre | 2026-03-31 | 2026-03-31 | 2026-03-31 | 2026-03-31 | 2026-03-31 |
|  | `last_day` | année (non supporté selon la doc) | 2026-12-31 | 2026-12-31 | 2026-12-31 | 2026-12-31 | 2026-12-31 |
|  | `date_spine` | janvier 2024, lignes/min/max | 31 2024-01-01 2024-01-31 | 31 2024-01-01 2024-01-31 | 31 2024-01-01 2024-01-31 | 31 2024-01-01 2024-01-31 | 31 2024-01-01 2024-01-31 |
|  | `get_intervals_between` | jours de janvier | 31 | 31 | 31 | 31 | 31 |
|  | `generate_series` | 10 : nombre et somme | 10 55 | 10 55 | 10 55 | 10 55 | 10 55 |
|  | `get_powers_of_two` | 10 | 4 | 4 | 4 | 4 | 4 |

"""Un cas = (macro, description, SQL dbt qui renvoie une colonne r)."""
def v(e): return "select {{ %s }} as r" % e
def c(e, t): return "select cast('%s' as {{ dbt.%s() }}) as r" % (e, t)
def agg(e, rows): return "select {{ %s }} as r from (%s) as t" % (e, rows)
words = "select 'b' as x union all select 'a' union all select 'b'"
bools = "select false as x union all select true union all select cast(null as boolean)"
nulls = "select cast(null as boolean) as x"
def setop(m): return "select count(*) as r from (select a from (select 1 as a union all select 1) as u {{ dbt.%s() }} select %d) as t"
d = lambda s: "cast('%s' as date)" % s
def q(x): return '"%s"' % x
def diff(a,b,p): return v('dbt.datediff(%s, %s, "%s")' % (q(d(a)), q(d(b)), p))
def add(p,n,a): return v('dbt.dateadd("%s", %d, %s)' % (p,n,q(d(a))))
def trunc(p,a): return v('dbt.date_trunc("%s", %s)' % (p,q(d(a))))
def last(p,a): return v('dbt.last_day(%s, "%s")' % (q(d(a)),p))
CASES = [
('type_bigint','max int64',c('9223372036854775807','type_bigint')),
('type_boolean',"'true'",c('true','type_boolean')),
('type_float',"'48.856614'",c('48.856614','type_float')),
('type_int',"'3000000000'",c('3000000000','type_int')),
('type_numeric',"'1.1234567891'",c('1.1234567891','type_numeric')),
('type_string',"'abc'",c('abc','type_string')),
('type_timestamp',"'12:00+02:00'",c('2026-03-09 12:00:00+02:00','type_timestamp')),
('current_timestamp','non nul',"select {{ dbt.current_timestamp() }} is not null as r"),
('except','{1,1} moins {2}',setop('x') % ('except',2)),
('intersect','{1,1} et {1}',setop('x') % ('intersect',1)),
('array_append','[1,2] + 3',v('dbt.array_append(dbt.array_construct([1,2]), 3)')),
('array_append','[1,2] + null',v('dbt.array_append(dbt.array_construct([1,2]), "cast(null as {})".format(dbt.type_int()))')),
('array_concat','[1] + [2]',v('dbt.array_concat(dbt.array_construct([1]), dbt.array_construct([2]))')),
('array_construct','chaînes',v('dbt.array_construct(["\'blue\'", "\'green\'"])')),
('array_construct','vide',v('dbt.array_construct([], dbt.type_int())')),
('concat',"'a','-','b'",v('dbt.concat(["\'a\'", "\'-\'", "\'b\'"])')),
('concat',"'a', NULL",v('dbt.concat(["\'a\'", "cast(null as {})".format(dbt.type_string())])')),
('hash',"'Pennsylvania'",v('dbt.hash("\'Pennsylvania\'")')),
('hash','NULL',v('dbt.hash("cast(null as {})".format(dbt.type_string()))')),
('length',"'é€a'",v('dbt.length("\'é€a\'")')),
('position',"'-' dans 'é-b'",v('dbt.position("\'-\'", "\'é-b\'")')),
('position','absent',v('dbt.position("\'z\'", "\'abc\'")')),
('replace',"'a-a', '-' par '_'",v('dbt.replace("\'a-a\'", "\'-\'", "\'_\'")')),
('right',"'abcde', 3",v('dbt.right("\'abcde\'", "3")')),
('right',"'abc', 0",v('dbt.right("\'abc\'", "0")')),
('right',"'abc', 10",v('dbt.right("\'abc\'", "10")')),
('split_part','1re partie',v('dbt.split_part("\'1|2|3\'", "\'|\'", 1)')),
('split_part','partie -1',v('dbt.split_part("\'1|2|3\'", "\'|\'", -1)')),
('split_part','partie 9 (absente)',v('dbt.split_part("\'1|2|3\'", "\'|\'", 9)')),
('escape_single_quotes',"they're","select '{{ dbt.escape_single_quotes(\"they're\") }}' as r"),
('string_literal','Pennsylvania',v('dbt.string_literal("Pennsylvania")')),
('string_literal',"O'Brien (échappé avant)",v('dbt.string_literal(dbt.escape_single_quotes("O\'Brien"))')),
('string_literal',"O'Brien (brut)",v('dbt.string_literal("O\'Brien")')),
('any_value','une seule valeur',agg('dbt.any_value("x")',"select 7 as x")),
('bool_or','false, true, NULL',agg('dbt.bool_or("x")',bools)),
('bool_or','NULL seul',agg('dbt.bool_or("x")',nulls)),
('listagg','trié',agg('dbt.listagg("x", "\',\'", "order by x")',words)),
('listagg','distinct',agg('dbt.listagg("distinct x", "\',\'", "order by x")',words)),
('listagg','limit 2',agg('dbt.listagg("x", "\',\'", "order by x", 2)',words)),
('cast',"'2016-03-09' en date",v('dbt.cast("\'2016-03-09\'", api.Column.translate_type("date"))')),
('cast',"'abc' en entier",v('dbt.cast("\'abc\'", dbt.type_int())')),
('cast_bool_to_text','true',v('dbt.cast_bool_to_text("true")')),
('cast_bool_to_text','null',v('dbt.cast_bool_to_text("cast(null as boolean)")')),
('safe_cast',"'abc' en entier",v('dbt.safe_cast("\'abc\'", dbt.type_int())')),
('safe_cast',"'12' en entier",v('dbt.safe_cast("\'12\'", dbt.type_int())')),
('equals','1 = 1',"select case when {{ dbt.equals('1','1') }} then 'vrai' else 'faux' end as r"),
('equals','NULL = NULL',"select case when {{ dbt.equals('cast(null as date)','cast(null as date)') }} then 'vrai' else 'faux' end as r"),
('date','2023, 10, 4',v('dbt.date(2023, 10, 4)')),
('date','2023, 2, 30',v('dbt.date(2023, 2, 30)')),
('dateadd','09/03/2016 + 1 jour',add('day',1,'2016-03-09')),
('dateadd','31/01 + 1 mois',add('month',1,'2026-01-31')),
('datediff','jours, 01/01 → 31/01',diff('2026-01-01','2026-01-31','day')),
('datediff','mois, 31/01 → 01/02',diff('2026-01-31','2026-02-01','month')),
('datediff','années, 31/12 → 01/01',diff('2025-12-31','2026-01-01','year')),
('datediff','semaines, sam. 03/01 → dim. 04/01',diff('2026-01-03','2026-01-04','week')),
('datediff','semaines, dim. 04/01 → lun. 05/01',diff('2026-01-04','2026-01-05','week')),
('date_trunc','mois de 18/03',trunc('month','2026-03-18')),
('date_trunc','semaine du mer. 18/03',trunc('week','2026-03-18')),
('last_day','mois, février 2028',last('month','2028-02-10')),
('last_day','trimestre',last('quarter','2026-02-10')),
('last_day','année (non supporté selon la doc)',last('year','2026-02-10')),
('date_spine','janvier 2024, lignes/min/max',"select concat(cast(count(*) as {{ dbt.type_string() }}), ' ', cast(cast(min(date_day) as date) as {{ dbt.type_string() }}), ' ', cast(cast(max(date_day) as date) as {{ dbt.type_string() }})) as r from ({{ dbt.date_spine('day', \"cast('2024-01-01' as date)\", \"cast('2024-02-01' as date)\") }}) as t"),
('get_intervals_between','jours de janvier',"select {{ dbt.get_intervals_between(\"cast('2024-01-01' as date)\", \"cast('2024-02-01' as date)\", 'day') }} as r"),
('generate_series','10 : nombre et somme',"select concat(cast(count(*) as {{ dbt.type_string() }}), ' ', cast(cast(sum(generated_number) as {{ dbt.type_bigint() }}) as {{ dbt.type_string() }})) as r from ({{ dbt.generate_series(10) }}) as t"),
('get_powers_of_two','10',"select {{ dbt.get_powers_of_two(10) }} as r"),
]

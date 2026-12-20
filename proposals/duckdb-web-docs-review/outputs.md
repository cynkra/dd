# Review harness: outputs behind the review's numbers

Part of the [harness](README.md) behind [`../duckdb-web-docs-review.md`](../duckdb-web-docs-review.md).
Each block is the output of one step, recovered on 2026-12-20 from the session transcript and not reproduced since.
The text is unchanged except that the shell's trailing `Shell cwd was reset` line is dropped
and the session's scratch directory reads `/path/to/scratch`.
The headings carry the step numbers and titles of [`steps.md`](steps.md).

## Step 1. Extract v1.5.5 functions.json files to scratchpad

16:28:08.

```text
59
```

## Step 2. Dump duckdb_functions() catalog from 1.5.5 engine

16:28:12.

```text
2948 overload rows
945 distinct names
Counter({'scalar': 1464, 'aggregate': 1177, 'macro': 131, 'table': 127, 'pragma': 45, 'table_macro': 4})
```

## Step 5. Re-dump catalog with schema and internal flags

16:30:32.

```text
Counter({('main', True): 2887, ('pg_catalog', True): 61})
```

## Step 6. Compute catalog functions missing from web function pages

16:30:40.

```text
catalog scalar/agg/macro names: 755; on web pages: 496; missing: 259
  !__postfix ['scalar']
  !~~ ['scalar']
  !~~* ['scalar']
  % ['scalar']
  & ['scalar']
  && ['scalar']
  * ['scalar']
  ** ['scalar']
  + ['scalar']
  - ['scalar']
  ->> ['scalar']
  / ['scalar']
  // ['scalar']
  <-> ['scalar']
  << ['scalar']
  <=> ['scalar']
  <@ ['scalar']
  >> ['scalar']
  @ ['scalar']
  @> ['scalar']
  ^ ['scalar']
  ^@ ['scalar']
  approx_count_distinct ['aggregate']
  approx_quantile ['aggregate']
  approx_top_k ['aggregate']
  arbitrary ['aggregate']
  arg_max_nulls_last ['aggregate']
  arg_min_nulls_last ['aggregate']
  argmax ['aggregate']
  argmin ['aggregate']
  array_agg ['aggregate']
  array_to_json ['scalar']
  cast_to_type ['scalar']
  combine ['scalar']
  cosh ['scalar']
  count_star ['aggregate']
  current_connection_id ['scalar']
  current_query_id ['scalar']
  current_role ['macro']
  current_transaction_id ['scalar']
  current_user ['macro']
  finalize ['scalar']
  from_json ['scalar']
  from_json_strict ['scalar']
  geomean ['macro']
  get_block_size ['macro']
  get_type ['scalar']
  getvariable ['scalar']
  group_concat ['aggregate']
  icu_collate_af ['scalar']
  icu_collate_am ['scalar']
  icu_collate_ar ['scalar']
  icu_collate_ar_sa ['scalar']
  icu_collate_as ['scalar']
  icu_collate_az ['scalar']
  icu_collate_be ['scalar']
  icu_collate_bg ['scalar']
  icu_collate_bn ['scalar']
  icu_collate_bo ['scalar']
  icu_collate_br ['scalar']
  icu_collate_bs ['scalar']
  icu_collate_ca ['scalar']
  icu_collate_ceb ['scalar']
  icu_collate_chr ['scalar']
  icu_collate_cs ['scalar']
  icu_collate_cy ['scalar']
  icu_collate_da ['scalar']
  icu_collate_de ['scalar']
  icu_collate_de_at ['scalar']
  icu_collate_dsb ['scalar']
  icu_collate_dz ['scalar']
  icu_collate_ee ['scalar']
  icu_collate_el ['scalar']
  icu_collate_en ['scalar']
  icu_collate_en_us ['scalar']
  icu_collate_eo ['scalar']
  icu_collate_es ['scalar']
  icu_collate_et ['scalar']
  icu_collate_fa ['scalar']
  icu_collate_fa_af ['scalar']
  icu_collate_ff ['scalar']
  icu_collate_fi ['scalar']
  icu_collate_fil ['scalar']
  icu_collate_fo ['scalar']
  icu_collate_fr ['scalar']
  icu_collate_fr_ca ['scalar']
  icu_collate_fy ['scalar']
  icu_collate_ga ['scalar']
  icu_collate_gl ['scalar']
  icu_collate_gu ['scalar']
  icu_collate_ha ['scalar']
  icu_collate_haw ['scalar']
  icu_collate_he ['scalar']
  icu_collate_he_il ['scalar']
  icu_collate_hi ['scalar']
  icu_collate_hr ['scalar']
  icu_collate_hsb ['scalar']
  icu_collate_hu ['scalar']
  icu_collate_hy ['scalar']
  icu_collate_id ['scalar']
  icu_collate_id_id ['scalar']
  icu_collate_ig ['scalar']
  icu_collate_is ['scalar']
  icu_collate_it ['scalar']
  icu_collate_ja ['scalar']
  icu_collate_ka ['scalar']
  icu_collate_kk ['scalar']
  icu_collate_kl ['scalar']
  icu_collate_km ['scalar']
  icu_collate_kn ['scalar']
  icu_collate_ko ['scalar']
  icu_collate_kok ['scalar']
  icu_collate_ku ['scalar']
  icu_collate_ky ['scalar']
  icu_collate_lb ['scalar']
  icu_collate_lij ['scalar']
  icu_collate_lkt ['scalar']
  icu_collate_ln ['scalar']
  icu_collate_lo ['scalar']
  icu_collate_lt ['scalar']
  icu_collate_lv ['scalar']
  icu_collate_mk ['scalar']
  icu_collate_ml ['scalar']
  icu_collate_mn ['scalar']
  icu_collate_mr ['scalar']
  icu_collate_ms ['scalar']
  icu_collate_mt ['scalar']
  icu_collate_my ['scalar']
  icu_collate_nb ['scalar']
  icu_collate_nb_no ['scalar']
  icu_collate_ne ['scalar']
  icu_collate_nl ['scalar']
  icu_collate_nn ['scalar']
  icu_collate_noaccent ['scalar']
  icu_collate_nso ['scalar']
  icu_collate_om ['scalar']
  icu_collate_or ['scalar']
  icu_collate_pa ['scalar']
  icu_collate_pa_in ['scalar']
  icu_collate_pl ['scalar']
  icu_collate_ps ['scalar']
  icu_collate_pt ['scalar']
  icu_collate_ro ['scalar']
  icu_collate_ru ['scalar']
  icu_collate_sa ['scalar']
  icu_collate_se ['scalar']
  icu_collate_si ['scalar']
  icu_collate_sk ['scalar']
  icu_collate_sl ['scalar']
  icu_collate_smn ['scalar']
  icu_collate_sq ['scalar']
  icu_collate_sr ['scalar']
  icu_collate_sr_ba ['scalar']
  icu_collate_sr_me ['scalar']
  icu_collate_sr_rs ['scalar']
  icu_collate_st ['scalar']
  icu_collate_sv ['scalar']
  icu_collate_sw ['scalar']
  icu_collate_ta ['scalar']
  icu_collate_te ['scalar']
  icu_collate_th ['scalar']
  icu_collate_tk ['scalar']
  icu_collate_tn ['scalar']
  icu_collate_to ['scalar']
  icu_collate_tr ['scalar']
  icu_collate_ug ['scalar']
  icu_collate_uk ['scalar']
  icu_collate_ur ['scalar']
  icu_collate_uz ['scalar']
  icu_collate_vi ['scalar']
  icu_collate_wae ['scalar']
  icu_collate_wo ['scalar']
  icu_collate_xh ['scalar']
  icu_collate_yi ['scalar']
  icu_collate_yo ['scalar']
  icu_collate_yue ['scalar']
  icu_collate_yue_cn ['scalar']
  icu_collate_zh ['scalar']
  icu_collate_zh_cn ['scalar']
  icu_collate_zh_hk ['scalar']
  icu_collate_zh_mo ['scalar']
  icu_collate_zh_sg ['scalar']
  icu_collate_zh_tw ['scalar']
  icu_collate_zu ['scalar']
  in_search_path ['scalar']
  json ['macro']
  json_array ['scalar']
  json_array_length ['scalar']
  json_contains ['scalar']
  json_deserialize_sql ['scalar']
  json_exists ['scalar']
  json_extract ['scalar']
  json_extract_path ['scalar']
  json_extract_path_text ['scalar']
  json_extract_string ['scalar']
  json_group_array ['macro']
  json_group_object ['macro']
  json_group_structure ['macro']
  json_keys ['scalar']
  json_merge_patch ['scalar']
  json_object ['scalar']
  json_pretty ['scalar']
  json_quote ['scalar']
  json_serialize_plan ['scalar']
  json_serialize_sql ['scalar']
  json_structure ['scalar']
  json_transform ['scalar']
  json_transform_strict ['scalar']
  json_type ['scalar']
  json_valid ['scalar']
  json_value ['scalar']
  kahan_sum ['aggregate']
  listagg ['aggregate']
  make_type ['scalar']
  max_by ['aggregate']
  mean ['aggregate']
  min_by ['aggregate']
  mod ['scalar']
  nanosecond ['scalar']
  normalized_interval ['scalar']
  parse_duckdb_log_message ['scalar']
  quantile ['aggregate']
  rank_dense ['aggregate']
  remap_struct ['scalar']
  reservoir_quantile ['aggregate']
  row_to_json ['scalar']
  session_user ['macro']
  sinh ['scalar']
  st_asbinary ['scalar']
  st_astext ['scalar']
  st_aswkb ['scalar']
  st_aswkt ['scalar']
  st_crs ['scalar']
  st_geomfromwkb ['scalar']
  st_intersects_extent ['scalar']
  st_setcrs ['scalar']
  stddev ['aggregate']
  struct_keys ['scalar']
  sum_no_overflow ['aggregate']
  sumkahan ['aggregate']
  switch ['scalar']
  tanh ['scalar']
  to_json ['scalar']
  user ['macro']
  variance ['aggregate']
  variant_bytes_to_variant ['scalar']
  variant_extract ['scalar']
  variant_normalize ['scalar']
  variant_to_parquet_variant ['scalar']
  variant_typeof ['scalar']
  vector_type ['scalar']
  wavg ['macro']
  write_log ['scalar']
  | ['scalar']
  || ['scalar']
  ~ ['scalar']
  ~~ ['scalar']
  ~~* ['scalar']
  ~~~ ['scalar']
```

## Step 9. Fix alias parsing bugs and re-extract

16:32:12.

```text
web detail entries: 594
web summary rows: 830
json meta entries: 436
dd documented names: 745 ; dd fun blocks: 628
```

## Step 10. Coverage, stale entries, and alias verification

16:32:37.

```text
named non-collation scalar/agg/macro missing from sql/functions pages: 75
  arg_max_nulls_last
  arg_min_nulls_last
  array_to_json
  cast_to_type
  combine
  cosh
  count_star
  current_connection_id
  current_query_id
  current_role
  current_transaction_id
  current_user
  finalize
  from_json
  from_json_strict
  get_block_size
  get_type
  getvariable
  in_search_path
  json
  json_array
  json_array_length
  json_contains
  json_deserialize_sql
  json_exists
  json_extract
  json_extract_path
  json_extract_path_text
  json_extract_string
  json_group_array
  json_group_object
  json_group_structure
  json_keys
  json_merge_patch
  json_object
  json_pretty
  json_quote
  json_serialize_plan
  json_serialize_sql
  json_structure
  json_transform
  json_transform_strict
  json_type
  json_valid
  json_value
  make_type
  mod
  nanosecond
  normalized_interval
  parse_duckdb_log_message
  remap_struct
  row_to_json
  session_user
  sinh
  st_asbinary
  st_astext
  st_aswkb
  st_aswkt
  st_crs
  st_geomfromwkb
  st_intersects_extent
  st_setcrs
  struct_keys
  sum_no_overflow
  switch
  tanh
  to_json
  user
  variant_bytes_to_variant
  variant_extract
  variant_normalize
  variant_to_parquet_variant
  variant_typeof
  vector_type
  write_log

web detail entries with base name NOT in 1.5.5 catalog:
  date.md: extract(part from date)
  interval.md: extract(part FROM interval)
  time.md: extract(part FROM time)
  timestamp.md: extract(field FROM timestamp)
  timestamptz.md: extract(field FROM timestamptz)
  utility.md: coalesce(expr, ...)
  utility.md: getenv(var)
  utility.md: if(a, b, c)
  utility.md: ifnull(expr, other)

web 'Alias' claims not found as aliases in catalog/JSON:
  aggregates.md: covar_samp(y, x) -> alias `regr_sxy`
  aggregates.md: geometric_mean(arg) -> alias `geomean`
  aggregates.md: regr_sxy(y, x) -> alias `covar_samp`
  aggregates.md: weighted_avg(arg, weight) -> alias `wavg`
  date.md: today() -> alias `current_date`
  list.md: list_append(list, element) -> alias `array_append`
  list.md: list_append(list, element) -> alias `array_push_back`
  list.md: list_prepend(element, list) -> alias `array_prepend`
  list.md: list_reverse(list) -> alias `array_reverse`
  text.md: format_bytes(integer) -> alias `pg_size_pretty`
  time.md: get_current_time() -> alias `current_time`
  window_functions.md: dense_rank() -> alias `rank_dense`
```

## Step 11. Engine-verify suspicious alias claims

16:33:20.

```text
covar_samp vs regr_sxy: [(2.1666666666666665, 4.333333333333333)]
('array_append', 'macro', None, None)
('array_push_back', 'macro', None, None)
('covar_samp', 'aggregate', None, 'Returns the sample covariance for non-NULL pairs in a group.')
('current_date', 'scalar', None, None)
('dense_rank', 'aggregate', None, None)
('geomean', 'macro', None, None)
('geometric_mean', 'macro', None, None)
('get_current_time', 'scalar', None, None)
('list_append', 'macro', None, None)
('rank_dense', 'aggregate', None, None)
('regr_sxy', 'aggregate', None, 'Returns the population covariance of input values')
('today', 'scalar', None, None)
('wavg', 'macro', None, None)
('weighted_avg', 'macro', None, None)
```

## Step 12. Verify regr_sxx/regr_syy semantics

16:33:38.

```text
var_samp(x), var_pop(x), regr_sxx, regr_syy, var_samp(y), var_pop(y), n: [(2.3333333333333335, 1.5555555555555556, 4.666666666666667, 4.666666666666666, 2.333333333333333, 1.5555555555555554, 3)]
```

## Step 15. Re-run verification with LA timezone and relaxed equality

16:35:40.

```text
Counter({'OK': 387, 'ERROR': 31, 'MISMATCH': 30})
1
[interval.md] to_centuries(integer)
  ex : to_centuries(5)
  doc: INTERVAL 500 YEAR
  got: 500 years
[interval.md] to_days(integer)
  ex : to_days(5)
  doc: INTERVAL 5 DAY
  got: 5 days
[interval.md] to_decades(integer)
  ex : to_decades(5)
  doc: INTERVAL 50 YEAR
  got: 50 years
[interval.md] to_hours(integer)
  ex : to_hours(5)
  doc: INTERVAL 5 HOUR
  got: 05:00:00
[interval.md] to_microseconds(integer)
  ex : to_microseconds(5)
  doc: INTERVAL 5 MICROSECOND
  got: 00:00:00.000005
[interval.md] to_millennia(integer)
  ex : to_millennia(5)
  doc: INTERVAL 5000 YEAR
  got: 5000 years
[interval.md] to_milliseconds(integer)
  ex : to_milliseconds(5)
  doc: INTERVAL 5 MILLISECOND
  got: 00:00:00.005
[interval.md] to_minutes(integer)
  ex : to_minutes(5)
  doc: INTERVAL 5 MINUTE
  got: 00:05:00
[interval.md] to_months(integer)
  ex : to_months(5)
  doc: INTERVAL 5 MONTH
  got: 5 months
[interval.md] to_quarters(integer)
  ex : to_quarters(5)
  doc: INTERVAL 1 YEAR 3 MONTHS
  got: 1 year 3 months
[interval.md] to_seconds(integer)
  ex : to_seconds(5)
  doc: INTERVAL 5 SECOND
  got: 00:00:05
[interval.md] to_weeks(integer)
  ex : to_weeks(5)
  doc: INTERVAL 35 DAY
  got: 35 days
[interval.md] to_years(integer)
  ex : to_years(5)
  doc: INTERVAL 5 YEAR
  got: 5 years
[list.md] list_intersect(list1, list2)
  ex : list_intersect([1, 2, 3], [2, 3, 4])
  doc: [3, 2]
  got: [2, 3]
[regular_expressions.md] regexp_extract(string, pattern, name_list[, options])
  ex : regexp_extract('2023-04-15', '(\d+)-(\d+)-(\d+)', ['y', 'm', 'd'])
  doc: {'y':'2023', 'm':'04', 'd':'15'}
  got: {'y': 2023, 'm': 04, 'd': 15}
[regular_expressions.md] regexp_split_to_array(string, regex[, options])
  ex : regexp_split_to_array('hello world; 42', ';? ')
  doc: ['hello', 'world', '42']
  got: [hello, world, 42]
[timestamp.md] date_part([part, ...], timestamp)
  ex : date_part(['year', 'month', 'day'], TIMESTAMP '1992-09-20 20:38:40')
  doc: {year: 1992, month: 9, day: 20}
  got: {'year': 1992, 'month': 9, 'day': 20}
[timestamptz.md] to_timestamp(double)
  ex : to_timestamp(1284352323.5)
  doc: 2010-09-13 04:32:03.5+00
  got: 2010-09-12 21:32:03.5-07
[timestamptz.md] date_part([part, ...], timestamptz)
  ex : date_part(['year', 'month', 'day'], TIMESTAMPTZ '1992-09-20 20:38:40-07')
  doc: {year: 1992, month: 9, day: 20}
  got: {'year': 1992, 'month': 9, 'day': 20}
[timestamptz.md] date_trunc(part, timestamptz)
  ex : date_trunc('hour', TIMESTAMPTZ '1992-09-20 20:38:40')
  doc: 1992-09-20 20:00:00
  got: 1992-09-20 20:00:00-07
[timestamptz.md] make_timestamptz(microseconds)
  ex : make_timestamptz(1667810584123456)
  doc: 2022-11-07 16:43:04.123456-08
  got: 2022-11-07 00:43:04.123456-08
[timestamptz.md] time_bucket(bucket_width, timestamptz[, timezone])
  ex : time_bucket(INTERVAL '2 days', TIMESTAMPTZ '1992-04-20 15:26:00-07', 'Europe/Berlin')
  doc: `1992-04-19 15:00:00-07` (=`1992-04-20 00:00:00 Europe/Berlin`)
  got: 1992-04-19 15:00:00-07
[timestamptz.md] localtime
  ex : localtime
  doc: 08:47:56.497
  got: 09:35:41.522747
[timestamptz.md] localtimestamp
  ex : localtimestamp
  doc: 2022-12-17 08:47:56.497
  got: 2026-07-28 09:35:41.523362
[union.md] union.tag
  ex : (union_value(k := 'hello')).k
  doc: string
  got: hello
[union.md] union_value(tag := any)
  ex : union_value(k := 'hello')
  doc: 'hello'::UNION(k VARCHAR)
  got: hello
[union.md] union_tag(union)
  ex : union_tag(union_value(k := 'foo'))
  doc: 'k'
  got: k
[utility.md] current_schemas(boolean)
  ex : current_schemas(true)
  doc: ['temp', 'main', 'pg_catalog']
  got: [main, main, main, pg_catalog]
[utility.md] stats(expression)
  ex : stats(5)
  doc: '[Min: 5, Max: 5][Has Null: false]'
  got: [Min: 5, Max: 5][Has Null: false, Has No Null: true][Approx Unique: 1]
[utility.md] txid_current()
  ex : txid_current()
  doc: various
  got: 1682
```

## Step 16. List all erroring web examples

16:35:58.

```text
[blob.md] read_blob(source)
  ex : read_blob('hello.bin')
  err: Binder Error: Function "read_blob" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (similar 
[datepart.md] timezone_hour(date)
  ex : timezone_hour(DATE '1992-02-15')
  err: Not implemented Error: "date" units "timezone_hour" not recognized
[datepart.md] timezone_minute(date)
  ex : timezone_minute(DATE '1992-02-15')
  err: Not implemented Error: "date" units "timezone_minute" not recognized
[datepart.md] timezone(date)
  ex : timezone(DATE '1992-02-15')
  err: Not implemented Error: "date" units "timezone" not recognized
[enum.md] enum_code(enum_value)
  ex : enum_code('happy'::mood)
  err: Catalog Error: Type with name mood does not exist!
[enum.md] enum_first(enum)
  ex : enum_first(NULL::mood)
  err: Catalog Error: Type with name mood does not exist!
[enum.md] enum_last(enum)
  ex : enum_last(NULL::mood)
  err: Catalog Error: Type with name mood does not exist!
[enum.md] enum_range(enum)
  ex : enum_range(NULL::mood)
  err: Catalog Error: Type with name mood does not exist!
[enum.md] enum_range_boundary(enum, enum)
  ex : enum_range_boundary(NULL, 'happy'::mood)
  err: Catalog Error: Type with name mood does not exist!
[map.md] map_extract_value(map, key)
  ex : map_extract_value(map([100, 5], [42, 43]), 100);
  err: Parser Error: syntax error at or near ";"
[struct.md] row(any, ...)
  ex : row(i, i % 4, i / 4)
  err: Binder Error: Referenced column "i" was not found because the FROM clause is missing
[struct.md] struct_extract_at(struct, idx)
  ex : struct_extract_at({'v1': 10, 'v2': 20, 'v3': 3}, 20)
  err: Binder Error: Key index 20 for struct_extract out of range - expected an index between 1 and 3
[text.md] read_text(source)
  ex : read_text('hello.txt')
  err: Binder Error: Function "read_text" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (similar 
[timestamp.md] epoch(timestamp)
  ex : epoch('2022-11-07 08:43:04'::TIMESTAMP);
  err: Parser Error: syntax error at or near ";"
[timestamptz.md] epoch_ns(timestamptz)
  ex : epoch_ns('2022-11-07 08:43:04.123456+00'::TIMESTAMPTZ);
  err: Parser Error: syntax error at or near ";"
[timestamptz.md] epoch_us(timestamptz)
  ex : epoch_us('2022-11-07 08:43:04.123456+00'::TIMESTAMPTZ);
  err: Parser Error: syntax error at or near ";"
[union.md] union_extract(union, 'tag')
  ex : union_extract(s, 'k')
  err: Binder Error: Referenced column "s" was not found because the FROM clause is missing
[utility.md] alias(column)
  ex : alias(column1)
  err: Binder Error: Referenced column "column1" was not found because the FROM clause is missing
[utility.md] checkpoint(database)
  ex : checkpoint(my_db)
  err: Binder Error: Function "checkpoint" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (similar
[utility.md] count_if(x)
  ex : count_if(42)
  err: Binder Error: No function matches the given name and argument types 'count_if(INTEGER)'. You might need to add explicit type casts.
[utility.md] create_sort_key(parameters...)
  ex : create_sort_key('abc', 'ASC NULLS FIRST');
  err: Parser Error: syntax error at or near ";"
[utility.md] currval('sequence_name')
  ex : currval('my_sequence_name')
  err: Catalog Error: Sequence with name my_sequence_name does not exist!
[utility.md] force_checkpoint(database)
  ex : force_checkpoint(my_db)
  err: Binder Error: Function "force_checkpoint" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (s
[utility.md] nextval('sequence_name')
  ex : nextval('my_sequence_name')
  err: Catalog Error: Sequence with name my_sequence_name does not exist!
[utility.md] query(query_string)
  ex : query('SELECT 42 AS x')
  err: Binder Error: Function "query" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (similar to a
[utility.md] query_table(tbl_name)
  ex : query_table('t1')
  err: Binder Error: Function "query_table" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (simila
[utility.md] query_table(tbl_names, [by_name])
  ex : query_table(['t1', 't2'])
  err: Binder Error: Function "query_table" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (simila
[utility.md] read_blob(source)
  ex : read_blob('hello.bin')
  err: Binder Error: Function "read_blob" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (similar 
[utility.md] read_text(source)
  ex : read_text('hello.txt')
  err: Binder Error: Function "read_text" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (similar 
[utility.md] glob(search_path)
  ex : glob('*')
  err: Binder Error: Function "glob" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (similar to a 
[utility.md] repeat_row(varargs, num_rows)
  ex : repeat_row(1, 2, 'foo', num_rows = 3)
  err: Binder Error: Function "repeat_row" is a table function but it was used as a scalar function. This function has to be called in a FROM clause (similar
```

## Step 17. Engine-verify timezone parts and count_if typing

16:36:39.

```text
SELECT timezone_hour(TIMESTAMP '1992-02-15 20:30:00') -> [(0,)]
SELECT timezone_hour(TIMESTAMPTZ '1992-02-15 20:30:00') -> [(0,)]
SELECT count_if(true) -> [(1,)]
SELECT countif(true) -> [(1,)]
SELECT count_if(x) FROM (VALUES (42)) t(x) -> ERR: Binder Error: No function matches the given name and argument types 'count_if(INTEGER)'. You might n
```

## Step 19. Engine-verify contested description claims

16:37:49.

```text
histogram type: [('MAP(BIGINT, UBIGINT)',)]
histogram(arg,boundaries) type: [('MAP(BIGINT, UBIGINT)',)]
histogram_exact type: [('MAP(BIGINT, UBIGINT)',)]
timezone part seconds?: [(-25200,)]
timezone_minute: [(0,)]
date_trunc on DATE typeof: [('TIMESTAMP',)]
date_trunc('hour', DATE) typeof: [('TIMESTAMP',)]
log one arg: [(3.0,)]
log two args: [(3.0,)]
length(BIT): [(4, 4)]
union tag member access: [('hello',)]
make_timestamp_ms: [(datetime.datetime(2022, 11, 7, 8, 43, 4, 123000),)]
epoch(interval): [(5400.0,)]
date_sub trunc: [(1,)]
946:#### `generate_series(start, stop)`
947-
948-```sql
949-SELECT generate_series(2, 5);
950-```
951-
952-```text
```

## Step 21. Full dd coverage gap vs 1.5.5 catalog

16:38:33.

```text
catalog(main) names: 901; documented in dd: 694
missing from dd: 188 (135 icu_collate_*)
non-collation gap: ['->>', 'array_to_json', 'current_date', 'current_localtime', 'current_localtimestamp', 'from_json', 'from_json_strict', 'get_current_time', 'icu_calendar_names', 'icu_sort_key', 'json', 'json_array', 'json_array_length', 'json_contains', 'json_deserialize_sql', 'json_each', 'json_execute_serialized_sql', 'json_exists', 'json_extract', 'json_extract_path', 'json_extract_path_text', 'json_extract_string', 'json_group_array', 'json_group_object', 'json_group_structure', 'json_keys', 'json_merge_patch', 'json_object', 'json_pretty', 'json_quote', 'json_serialize_plan', 'json_serialize_sql', 'json_structure', 'json_transform', 'json_transform_strict', 'json_tree', 'json_type', 'json_valid', 'json_value', 'make_timestamptz', 'pandas_scan', 'pg_timezone_names', 'python_map_function', 'read_json', 'read_json_auto', 'read_json_objects', 'read_json_objects_auto', 'read_ndjson', 'read_ndjson_auto', 'read_ndjson_objects', 'row_to_json', 'to_json', 'today']

dd names not in python catalog: ['col_description', 'dd-package', 'format_pg_type', 'format_type', 'has_any_column_privilege', 'has_column_privilege', 'has_database_privilege', 'has_foreign_data_wrapper_privilege', 'has_function_privilege', 'has_language_privilege', 'has_schema_privilege', 'has_sequence_privilege', 'has_server_privilege', 'has_table_privilege', 'has_tablespace_privilege', 'inet_client_addr', 'inet_client_port', 'inet_server_addr', 'inet_server_port', 'map_to_pg_oid', 'not-~~', 'not-~~*', 'obj_description', 'or-', 'or--or', 'pg_collation_is_visible', 'pg_conf_load_time', 'pg_conversion_is_visible', 'pg_function_is_visible', 'pg_get_constraintdef', 'pg_get_expr', 'pg_get_viewdef', 'pg_has_role', 'pg_is_other_temp_schema', 'pg_my_temp_schema', 'pg_opclass_is_visible', 'pg_operator_is_visible', 'pg_opfamily_is_visible', 'pg_postmaster_start_time', 'pg_size_pretty']
```

## Step 24. Verify map_extract, get_current_time, union.tag entry

16:39:34.

```text
SELECT map_extract(MAP {'k': 5}, 'missing') -> [([],)]
SELECT map_extract(MAP {'k': 5}, 'k') -> [([5],)]
SELECT typeof(get_current_time()) -> [('TIME WITH TIME ZONE',)]
SELECT list_intersect([1,2,3],[2,3,4]) -> [([2, 3],)]
#### `union.tag`

<div class="nostroke_table"></div>

| **Description** | Dot notation serves as an alias for `union_extract`. |
| **Example** | `(union_value(k := 'hello')).k` |
| **Result** | `string` |

#### `union_extract(union, 'tag')`
```

## Step 25. Re-extract dd and build extension attribution map

19:44:28.

```text
web detail entries: 594
web summary rows: 830
json meta entries: 436
dd documented names: 1221 ; dd fun blocks: 1103
[(None, 745), ('spatial', 164), ('icu', 144), ('json', 43), ('ducklake', 22), ('iceberg', 16), ('quack', 12), ('delta', 11), ('postgres_scanner', 10), ('inet', 9), ('mysql_scanner', 5), ('vss', 5), ('ui', 5), ('tpch', 4), ('tpcds', 4), ('autocomplete', 4), ('lance', 3), ('fts', 3), ('excel', 3), ('sqlite_scanner', 3), ('vortex', 2), ('unity_catalog', 2), ('avro', 1), ('aws', 1)]
```

## Step 26. Recompute dd-vs-web coverage both directions

19:44:50.

```text
web sql/functions names still not in dd: ['coalesce', 'extract', 'getenv', 'grouping', 'if', 'ifnull']

dd names with no mention anywhere under docs/current: 257
== icu (135):
   icu_collate_af, icu_collate_am, icu_collate_ar, icu_collate_ar_sa, icu_collate_as, icu_collate_az, icu_collate_be, icu_collate_bg, icu_collate_bn, icu_collate_bo, icu_collate_br, icu_collate_bs, icu_collate_ca, icu_collate_ceb, icu_collate_chr, icu_collate_cs, icu_collate_cy, icu_collate_da, icu_collate_de, icu_collate_de_at, icu_collate_dsb, icu_collate_dz, icu_collate_ee, icu_collate_el, icu_collate_en, icu_collate_en_us, icu_collate_eo, icu_collate_es, icu_collate_et, icu_collate_fa, icu_collate_fa_af, icu_collate_ff, icu_collate_fi, icu_collate_fil, icu_collate_fo, icu_collate_fr, icu_collate_fr_ca, icu_collate_fy, icu_collate_ga, icu_collate_gl, icu_collate_gu, icu_collate_ha, icu_collate_haw, icu_collate_he, icu_collate_he_il, icu_collate_hi, icu_collate_hr, icu_collate_hsb, icu_collate_hu, icu_collate_hy, icu_collate_id, icu_collate_id_id, icu_collate_ig, icu_collate_is, icu_collate_it, icu_collate_ja, icu_collate_ka, icu_collate_kk, icu_collate_kl, icu_collate_km, icu_collate_kn, icu_collate_ko, icu_collate_kok, icu_collate_ku, icu_collate_ky, icu_collate_lb, icu_collate_lij, icu_collate_lkt, icu_collate_ln, icu_collate_lo, icu_collate_lt, icu_collate_lv, icu_collate_mk, icu_collate_ml, icu_collate_mn, icu_collate_mr, icu_collate_ms, icu_collate_mt, icu_collate_my, icu_collate_nb, icu_collate_nb_no, icu_collate_ne, icu_collate_nl, icu_collate_nn, icu_collate_noaccent, icu_collate_nso, icu_collate_om, icu_collate_or, icu_collate_pa, icu_collate_pa_in, icu_collate_pl, icu_collate_ps, icu_collate_pt, icu_collate_ro, icu_collate_ru, icu_collate_sa, icu_collate_se, icu_collate_si, icu_collate_sk, icu_collate_sl, icu_collate_smn, icu_collate_sq, icu_collate_sr, icu_collate_sr_ba, icu_collate_sr_me, icu_collate_sr_rs, icu_collate_st, icu_collate_sv, icu_collate_sw, icu_collate_ta, icu_collate_te, icu_collate_th, icu_collate_tk, icu_collate_tn, icu_collate_to, icu_collate_tr, icu_collate_ug, icu_collate_uk, icu_collate_ur, icu_collate_uz, icu_collate_vi, icu_collate_wae, icu_collate_wo, icu_collate_xh, icu_collate_yi, icu_collate_yo, icu_collate_yue, icu_collate_yue_cn, icu_collate_zh, icu_collate_zh_cn, icu_collate_zh_hk, icu_collate_zh_mo, icu_collate_zh_sg, icu_collate_zh_tw, icu_collate_zu
== built-in (77):
   all_profiling_output, arg_max_nulls_last, arg_min_nulls_last, arrow_scan, arrow_scan_dumb, cosh, current_connection_id, current_query_id, current_role, current_transaction_id, current_user, disable_verify_fetch_row, duckdb_approx_database_count, duckdb_connection_count, duckdb_table_sample, extension_versions, format_type, get_block_size, get_type, has_any_column_privilege, has_column_privilege, has_database_privilege, has_foreign_data_wrapper_privilege, has_function_privilege, has_language_privilege, has_schema_privilege, has_sequence_privilege, has_server_privilege, has_table_privilege, has_tablespace_privilege, in_search_path, inet_client_addr, inet_client_port, inet_server_addr, inet_server_port, make_type, map_to_pg_oid, normalized_interval, obj_description, parse_duckdb_log_message, pg_collation_is_visible, pg_conf_load_time, pg_conversion_is_visible, pg_function_is_visible, pg_get_constraintdef, pg_get_expr, pg_get_viewdef, pg_has_role, pg_is_other_temp_schema, pg_my_temp_schema, pg_opclass_is_visible, pg_operator_is_visible, pg_opfamily_is_visible, pg_postmaster_start_time, pg_sleep, pg_table_is_visible, pg_ts_config_is_visible, pg_ts_dict_is_visible, pg_ts_parser_is_visible, pg_ts_template_is_visible, pg_type_is_visible, pragma_metadata_info, pragma_show, pragma_user_agent, r_dataframe_scan, remap_struct, session_user, shobj_description, sinh, struct_keys, sum_no_overflow, tanh, variant_bytes_to_variant, variant_normalize, variant_to_parquet_variant, vector_type, verify_fetch_row
== ducklake (14):
   ducklake_add_data_files, ducklake_commit, ducklake_current_snapshot, ducklake_delete_orphaned_files, ducklake_flush_inlined_data, ducklake_last_committed_snapshot, ducklake_list_files, ducklake_options, ducklake_rewrite_data_files, ducklake_scan, ducklake_set_commit_message, ducklake_set_option, ducklake_settings, murmur3_32
== spatial (8):
   ST_ClosestPoint, ST_CoverageClean, ST_Expand, ST_InteriorRingN, ST_Snap, ST_SymDifference, pragma_rtree_index_info, shapefile_meta
== delta (7):
   copy_dir, delta_domain_metadata, delta_filter_pushdown_log, delta_filter_pushdown_log_tpcds, get_delta_test_expression, parse_delta_filter_logline, write_blob
== quack (3):
   quack_active_connections, quack_clear_cache, quack_server_list
== autocomplete (2):
   check_peg_parser, disable_peg_parser
== ui (2):
   get_ui_url, ui_is_started
== json (2):
   json_pretty, json_serialize_plan
== mysql_scanner (2):
   mysql_debug_execution_plan, mysql_explain_federated
== iceberg (1):
   iceberg_verify_equality_deletes
== vss (1):
   pragma_hnsw_index_info
== sqlite_scanner (1):
   sqlite_query
== unity_catalog (1):
   unity_catalog_force_checkpoint_table
== vortex (1):
   vortex_scan
```

## Step 27. Verify closure of old gaps and spot-check extension pages

19:46:04.

```text
closed: True
python-catalog(main) names still missing from dd: ['pandas_scan', 'python_map_function']
dd names: 1220; main-catalog coverage: 880/901
autocomplete.md
avro.md
aws.md
azure.md
delta.md
ducklake.md
encodings.md
excel.md
full_text_search.md
httpfs
```

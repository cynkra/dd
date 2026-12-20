# Review harness: the steps as recovered

Part of the [harness](README.md) behind [`../duckdb-web-docs-review.md`](../duckdb-web-docs-review.md).
Each block is a command the session ran, recovered on 2026-12-20 from its transcript and not re-run since.
The text is unchanged except in two ways.
The session's scratch directory reads `/path/to/scratch`.
Steps 9, 14 and 15 show only the second half of their command:
the first half patched a script in place, and that patch is applied in the script in this directory.
The three file writes or edits that created and changed the scripts are not numbered steps; a line marks where each happened.
Times are UTC on 2026-07-28.

## 1. Extract v1.5.5 functions.json files to scratchpad

16:28:08.

```sh
SCRATCH=/path/to/scratch && mkdir -p $SCRATCH/json155 && for f in $(git ls-tree -r --name-only d8cdaa33fda8df955cc76ef58a280f68f4cd43fa | grep "functions\.json$" | grep -v third_party); do mkdir -p $SCRATCH/json155/$(dirname $f); git show d8cdaa33fda8df955cc76ef58a280f68f4cd43fa:$f > $SCRATCH/json155/$f; done && find $SCRATCH/json155 -name "*.json" | wc -l
```

## 2. Dump duckdb_functions() catalog from 1.5.5 engine

16:28:12.

```sh
SCRATCH=/path/to/scratch && python3 - <<'EOF'
import duckdb, json
con = duckdb.connect()
df = con.sql("""
  SELECT function_name, function_type, description, comment, examples, categories,
         parameters, parameter_types, return_type, varargs, internal, alias_of
  FROM duckdb_functions()
  WHERE database_name = 'system'
  ORDER BY function_name, function_type
""").fetchall()
cols = ['function_name','function_type','description','comment','examples','categories','parameters','parameter_types','return_type','varargs','internal','alias_of']
rows = [dict(zip(cols, r)) for r in df]
with open('/path/to/scratch/catalog.json','w') as f:
    json.dump(rows, f, indent=1, default=str)
print(len(rows), "overload rows")
print(len({r['function_name'] for r in rows}), "distinct names")
from collections import Counter
print(Counter(r['function_type'] for r in rows))
EOF
```

## 3. Inspect functions.json schema

16:28:49.

```sh
python3 -c "
import json
d = json.load(open('/path/to/scratch/json155/extension/core_functions/scalar/math/functions.json'))
print(json.dumps(d[:3], indent=1)[:1500])
keys=set()
import glob
for f in glob.glob('/path/to/scratch/json155/**/functions.json', recursive=True):
    for e in json.load(open(f)):
        keys.update(e.keys())
        for v in e.get('variants',[]): keys.update('variant.'+k for k in v.keys())
print(sorted(keys))
"
```

At 16:30:13, between the steps above and below, the session wrote [`extract.py`](extract.py) into the scratch directory.

## 4. Run extraction script

16:30:16.

```sh
cd /path/to/scratch && python3 extract.py
```

## 5. Re-dump catalog with schema and internal flags

16:30:32.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import duckdb, json
con = duckdb.connect()
rows = con.sql("""
  SELECT schema_name, function_name, function_type, description, examples, categories,
         parameters, alias_of, internal
  FROM duckdb_functions()
  ORDER BY function_name
""").fetchall()
cols = ['schema_name','function_name','function_type','description','examples','categories','parameters','alias_of','internal']
data = [dict(zip(cols, r)) for r in rows]
json.dump(data, open('catalog.json','w'), indent=1, default=str)
from collections import Counter
print(Counter((r['schema_name'], r['internal']) for r in data))
EOF
```

## 6. Compute catalog functions missing from web function pages

16:30:40.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import json, re
catalog = json.load(open('catalog.json'))
web = json.load(open('web_entries.json'))
summary = json.load(open('web_summary.json'))
meta = json.load(open('json_meta.json'))
dd_names = set(json.load(open('dd_names.json')))

# catalog name -> types
from collections import defaultdict
cat = defaultdict(set)
for r in catalog:
    if r['schema_name'] != 'main': continue
    cat[r['function_name']].add(r['function_type'])

# names visible on web function pages
web_names = set()
for e in web:
    if e['base']: web_names.add(e['base'])
    web_names.update(a for a in e['aliases'] if re.fullmatch(r'[A-Za-z_][A-Za-z0-9_.]*', a))
for s in summary:
    m = re.match(r'^([A-Za-z_][A-Za-z0-9_.]*)\s*\(', s['sig'])
    if m: web_names.add(m.group(1))

# expected on function pages: scalar, aggregate, macro
expected = {n for n, t in cat.items()
            if t & {'scalar','aggregate','macro'} and not n.startswith('__internal')}
missing = sorted(expected - web_names)
print(f"catalog scalar/agg/macro names: {len(expected)}; on web pages: {len(expected & web_names)}; missing: {len(missing)}")
json.dump(missing, open('missing_from_web.json','w'), indent=1)
for n in missing: print(' ', n, sorted(cat[n]))
EOF
```

## 7. Locate approx aggregates in docs and check catalog names

16:31:11.

```sh
grep -rln "approx_count_distinct" /home/user/duckdb-web/docs/current/ | head; echo ---; python3 -c "
import json
cat=json.load(open('/path/to/scratch/catalog.json'))
names=sorted({r['function_name'] for r in cat})
print([n for n in names if 'arg_ma' in n or 'argm' in n])
print([n for n in names if 'approx' in n])
print([n for n in names if 'quantile' in n or n in ('median','mode','stddev','variance','mean')])
"
```

At 16:31:32, between the steps above and below, the session edited `extract.py`:
the edit marks linked summary rows and adds the unlinked table rows whose first cell is a bare backticked signature.

## 8. Re-extract and classify missing functions by doc location

16:31:46.

```sh
cd /path/to/scratch && python3 extract.py && python3 - <<'EOF'
import json, re, subprocess
catalog = json.load(open('catalog.json'))
web = json.load(open('web_entries.json'))
summary = json.load(open('web_summary.json'))

from collections import defaultdict
cat = defaultdict(set)
for r in catalog:
    if r['schema_name'] != 'main': continue
    cat[r['function_name']].add(r['function_type'])

web_names = set()
op_texts = []
for e in web:
    if e['base']: web_names.add(e['base'])
    web_names.update(a for a in e['aliases'] if re.fullmatch(r'[A-Za-z_][A-Za-z0-9_.]*', a))
    op_texts.append(e['heading'])
for s in summary:
    m = re.match(r'^([A-Za-z_][A-Za-z0-9_.]*)\s*\(', s['sig'])
    if m: web_names.add(m.group(1))
    op_texts.append(s['sig'])
opset = set()
for t in op_texts:
    for tok in re.findall(r'[!@#$%^&*|~<>=/+-]+', t):
        opset.add(tok)

expected = {n for n, t in cat.items()
            if t & {'scalar','aggregate','macro'} and not n.startswith('__internal')}
missing = sorted(expected - web_names)
# operators: covered if symbol appears in any heading or table cell
op_missing = [n for n in missing if not re.match(r'^[A-Za-z_]', n) and n.rstrip('_xfispo') not in opset]
name_missing = [n for n in missing if re.match(r'^[A-Za-z_]', n)]
print("still-missing operators:", [n for n in missing if not re.match(r'^[A-Za-z_]', n) and n not in opset])
print()
print(f"named functions missing from function pages: {len(name_missing)}")
# classify by grep over docs/current
import os
def where(n):
    r = subprocess.run(['grep','-rl','--include=*.md', f'`{n}', '/home/user/duckdb-web/docs/current/'],
                       capture_output=True, text=True)
    files = [f.replace('/home/user/duckdb-web/docs/current/','') for f in r.stdout.split()]
    return files[:3]
groups = defaultdict(list)
for n in name_missing:
    files = where(n)
    key = files[0].split('/')[0]+'/'+files[0].split('/')[1] if files else 'NOWHERE'
    groups[tuple(sorted({f.split('/')[0] for f in files})) if files else ('NOWHERE',)].append((n, files))
for k, v in sorted(groups.items()):
    print('==', k, len(v))
    for n, files in v: print('  ', n, '->', files)
EOF
```

## 9. Fix alias parsing bugs and re-extract

16:32:12.
The first half of this command patched `extract.py` in place; that patch is applied in the file in this directory.
The rest of the command:

```sh
python3 extract.py
```

## 10. Coverage, stale entries, and alias verification

16:32:37.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import json, re
catalog = json.load(open('catalog.json'))
web = json.load(open('web_entries.json'))
summary = json.load(open('web_summary.json'))
meta = json.load(open('json_meta.json'))
dd_names = set(json.load(open('dd_names.json')))

from collections import defaultdict
cat = defaultdict(set)
for r in catalog:
    cat[r['function_name']].add((r['schema_name'], r['function_type']))
cat_main = {n for n in cat if any(s=='main' for s,_ in cat[n])}

web_names = set()
for e in web:
    if e['base']: web_names.add(e['base'])
    web_names.update(a for a in e['aliases'] if re.fullmatch(r'[A-Za-z_][A-Za-z0-9_.]*', a))
for s in summary:
    m = re.match(r'^([A-Za-z_][A-Za-z0-9_.]*)\s*\(', s['sig'])
    if m: web_names.add(m.group(1))

expected = {n for n, t in cat.items()
            if any(s=='main' and ft in ('scalar','aggregate','macro') for s,ft in t)
            and not n.startswith('__internal') and re.match(r'^[A-Za-z_]', n)
            and not n.startswith('icu_collate_')}
missing = sorted(expected - web_names)
print(f"named non-collation scalar/agg/macro missing from sql/functions pages: {len(missing)}")
for n in missing: print(' ', n)

print()
# B: web detail entries not in catalog
json_names = {m['name'] for m in meta} | {a for m in meta for a in m['aliases']}
stale = []
for e in web:
    b = e['base']
    if b and b not in cat and b.lower() not in cat and b not in ('list_slice',):
        stale.append((e['page'], e['heading']))
print("web detail entries with base name NOT in 1.5.5 catalog:")
for p, h in sorted(set(stale)): print(f'  {p}: {h}')

print()
# web alias claims not backed by catalog/JSON
alias_pairs = set()
for m in meta:
    for a in m['aliases']:
        alias_pairs.add((a, m['name'])); alias_pairs.add((m['name'], a))
for r in catalog:
    if r['alias_of']:
        alias_pairs.add((r['function_name'], r['alias_of']))
        alias_pairs.add((r['alias_of'], r['function_name']))
bad_alias = []
for e in web:
    if not e['base']: continue
    for a in e['aliases']:
        if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_.]*', a): continue
        if (a, e['base']) not in alias_pairs and a != e['base']:
            # also accept transitivity through one hop
            hop = any((a, x) in alias_pairs and (x, e['base']) in alias_pairs for x in cat)
            if not hop:
                bad_alias.append((e['page'], e['heading'], a))
print("web 'Alias' claims not found as aliases in catalog/JSON:")
for p,h,a in sorted(set(bad_alias)): print(f'  {p}: {h} -> alias `{a}`')
EOF
```

## 11. Engine-verify suspicious alias claims

16:33:20.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import duckdb
con = duckdb.connect()
print("covar_samp vs regr_sxy:",
      con.sql("SELECT covar_samp(y,x), regr_sxy(y,x) FROM (VALUES (1,2),(2,4),(4,5)) t(y,x)").fetchall())
for q in ["SELECT function_name, function_type, alias_of, description FROM duckdb_functions() WHERE function_name IN ('geomean','geometric_mean','wavg','weighted_avg','current_date','today','get_current_time','current_time','list_append','array_append','array_push_back','rank_dense','dense_rank','regr_sxy','covar_samp') ORDER BY function_name"]:
    for r in con.sql(q).fetchall(): print(r)
EOF
```

## 12. Verify regr_sxx/regr_syy semantics

16:33:38.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import duckdb
con = duckdb.connect()
r = con.sql("""SELECT var_samp(x), var_pop(x), regr_sxx(y,x), regr_syy(y,x), var_samp(y), var_pop(y), count(*)
FROM (VALUES (1,2),(2,4),(4,5)) t(y,x)""").fetchall()
print("var_samp(x), var_pop(x), regr_sxx, regr_syy, var_samp(y), var_pop(y), n:", r)
EOF
```

At 16:34:23, between the steps above and below, the session wrote [`verify_examples.py`](verify_examples.py) into the scratch directory.

## 13. Run example verification against engine

16:34:25.

```sh
cd /path/to/scratch && python3 verify_examples.py 2>&1 | head -150
```

## 14. Use generator-identical rendering and re-verify

16:35:11.
The first half of this command patched `verify_examples.py` in place; that patch is applied in the file in this directory.
The rest of the command:

```sh
python3 verify_examples.py 2>&1 | head -120
```

## 15. Re-run verification with LA timezone and relaxed equality

16:35:40.
The first half of this command patched `verify_examples.py` in place; that patch is applied in the file in this directory.
The rest of the command:

```sh
python3 verify_examples.py > exver.out 2>&1; head -1 exver.out; grep -c MISMATCH exver.out; sed -n '/MISMATCH/,$p' exver.out | head -0; awk '/^\[/{print;getline;print;getline;print;getline;print}' exver.out | head -200
```

## 16. List all erroring web examples

16:35:58.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import json
res = json.load(open('example_check.json'))
for r in res:
    if r['status'] == 'ERROR':
        print(f"[{r['page']}] {r['heading']}\n  ex : {r['example']}\n  err: {r['actual'][:150]}")
EOF
```

## 17. Engine-verify timezone parts and count_if typing

16:36:39.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import duckdb
con = duckdb.connect()
for q in ["SELECT timezone_hour(TIMESTAMP '1992-02-15 20:30:00')",
          "SELECT timezone_hour(TIMESTAMPTZ '1992-02-15 20:30:00')",
          "SELECT count_if(true)", "SELECT countif(true)",
          "SELECT count_if(x) FROM (VALUES (42)) t(x)"]:
    try: print(q, '->', con.sql(q).fetchall())
    except Exception as e: print(q, '-> ERR:', str(e).split('\n')[0][:100])
EOF
```

## 18. Compare web descriptions to JSON/catalog reference

16:37:07.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import json, re, difflib
web = json.load(open('web_entries.json'))
meta = json.load(open('json_meta.json'))
catalog = json.load(open('catalog.json'))

def norm(s):
    if not s: return ''
    s = re.sub(r'\[([^\]]*)\]\((?:\{%[^}]*%\}|[^)]*)\)', r'\1', s)  # links -> text
    s = re.sub(r'\{%[^}]*%\}', '', s)
    s = s.replace('`', '')
    s = re.sub(r'\s+', ' ', s).strip().rstrip('.').lower()
    return s

# reference descriptions by name: from JSON (variant-level, keyed by name+nparams) and catalog
from collections import defaultdict
ref = defaultdict(set)
for m in meta:
    if m['description']:
        ref[m['name']].add(m['description'])
        for a in m['aliases']:
            ref[a].add(m['description'])
for r in catalog:
    if r['description']:
        ref[r['function_name']].add(r['description'])

out = []
for e in web:
    b = e['base']
    if not b or b not in ref: continue
    w = norm(e['description'])
    refs = {norm(x) for x in ref[b]}
    if w in refs: continue
    best = max((difflib.SequenceMatcher(None, w, r).ratio(), r) for r in refs)
    out.append((best[0], e['page'], e['heading'], e['description'], sorted(ref[b], key=len)[-1]))

out.sort()
print(len(out), "web descriptions differing from JSON/catalog reference\n")
for ratio, page, head, wdesc, rdesc in out:
    if ratio < 0.55:
        print(f"--- {page} :: {head}  (sim {ratio:.2f})\n  web : {wdesc[:220]}\n  ref : {rdesc[:220]}")
EOF
```

## 19. Engine-verify contested description claims

16:37:49.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import duckdb
con = duckdb.connect()
con.sql("SET TimeZone='America/Los_Angeles'")
tests = [
 ("histogram type", "SELECT typeof(histogram(x)) FROM range(5) t(x)"),
 ("histogram(arg,boundaries) type", "SELECT typeof(histogram(x, [2,4])) FROM range(5) t(x)"),
 ("histogram_exact type", "SELECT typeof(histogram_exact(x, [2,4])) FROM range(5) t(x)"),
 ("timezone part seconds?", "SELECT timezone(TIMESTAMPTZ '1992-07-15 20:30:00')"),
 ("timezone_minute", "SELECT timezone_minute(TIMESTAMPTZ '1992-07-15 20:30:00')"),
 ("date_trunc on DATE typeof", "SELECT typeof(date_trunc('month', DATE '1992-03-14'))"),
 ("date_trunc('hour', DATE) typeof", "SELECT typeof(date_trunc('hour', DATE '1992-03-14'))"),
 ("log one arg", "SELECT log(1000)"),
 ("log two args", "SELECT log(2, 8)"),
 ("length(BIT)", "SELECT length('0101'::BIT), bit_length('0101'::BIT)"),
 ("union tag member access", "SELECT (union_value(k := 'hello')).k"),
 ("make_timestamp_ms", "SELECT make_timestamp_ms(1667810584123)"),
 ("epoch(interval)", "SELECT epoch(INTERVAL 90 MINUTE)"),
 ("date_sub trunc", "SELECT date_sub('month', DATE '1992-09-15', DATE '1992-11-14')"),
]
for label, q in tests:
    try: print(f"{label}: {con.sql(q).fetchall()}")
    except Exception as e: print(f"{label}: ERR {str(e).splitlines()[0][:120]}")
EOF
grep -n -A6 "#### \`generate_series(start, stop)\`" /home/user/duckdb-web/docs/current/sql/functions/list.md
```

## 20. Check dd gaps vs web and geometry page coverage

16:38:11.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import json, re
web = json.load(open('web_entries.json'))
summary = json.load(open('web_summary.json'))
dd = set(json.load(open('dd_names.json')))
catalog = json.load(open('catalog.json'))
cat_names = {r['function_name'] for r in catalog}

web_names = set()
for e in web:
    if e['base']: web_names.add(e['base'])
for s in summary:
    m = re.match(r'^([A-Za-z_][A-Za-z0-9_.]*)\s*\(', s['sig'])
    if m: web_names.add(m.group(1))

not_in_dd = sorted(web_names - dd)
print("web function-page names not documented in dd:")
for n in not_in_dd:
    print(f"  {n}   (in catalog: {n in cat_names})")

print()
st = sorted(n for n in cat_names if n.startswith('st_'))
geo = open('/home/user/duckdb-web/docs/current/sql/functions/geometry.md').read()
print("catalog st_* functions vs geometry.md:")
for n in st:
    print(f"  {n}: {'documented' if re.search(rf'`{n}', geo) else 'MISSING'}")
EOF
```

## 21. Full dd coverage gap vs 1.5.5 catalog

16:38:33.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import json
dd = set(json.load(open('dd_names.json')))
catalog = json.load(open('catalog.json'))
main = {r['function_name'] for r in catalog if r['schema_name']=='main'}
gap = sorted(n for n in main - dd if not n.startswith('__internal'))
icu = [n for n in gap if n.startswith('icu_collate')]
rest = [n for n in gap if not n.startswith('icu_collate')]
print(f"catalog(main) names: {len(main)}; documented in dd: {len(main & dd)}")
print(f"missing from dd: {len(gap)} ({len(icu)} icu_collate_*)")
print("non-collation gap:", rest)
print()
print("dd names not in python catalog:", sorted(dd - main - {'dd'})[:40])
EOF
```

## 22. Find where today/current_date are defined in sources

16:38:52.

```sh
grep -rn '"today"\|"current_date"\|"get_current_time"\|"make_timestamptz"' /path/to/scratch/json155/ | head; grep -rn "today\|current_date" /home/user/duckdb/extension/icu/icu-current.cpp 2>/dev/null | head -5; ls /home/user/duckdb/extension/icu/ 2>/dev/null | head
```

## 23. Summary-vs-detail drift, dead JSON entries, window typing

16:39:17.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import json, re, difflib
# 1. summary vs detail description drift within pages
web = json.load(open('web_entries.json'))
summary = json.load(open('web_summary.json'))
def norm(s):
    s = re.sub(r'\[([^\]]*)\]\((?:\{%[^}]*%\}|[^)]*)\)', r'\1', s or '')
    s = s.replace('`','')
    return re.sub(r'\s+',' ',s).strip().rstrip('.')
det = {}
for e in web:
    det[(e['page'], re.sub(r'\s+',' ',e['heading']))] = norm(e['description'])
count=0
for s in summary:
    if not s.get('linked'): continue
    key = (s['page'], re.sub(r'\s+',' ',s['sig']))
    if key in det and det[key] and norm(s['desc']) != det[key]:
        r = difflib.SequenceMatcher(None, norm(s['desc']), det[key]).ratio()
        if r < 0.85:
            count+=1
            print(f"[{s['page']}] {s['sig']}\n  table : {s['desc'][:150]}\n  detail: {det[key][:150]}")
print("summary/detail mismatches:", count)

# 2. dead JSON entries (in JSON but not in catalog)
meta = json.load(open('json_meta.json'))
catalog = json.load(open('catalog.json'))
cat = {r['function_name'] for r in catalog}
dead = sorted({m['name'] for m in meta} - cat)
print("\nJSON entries with no catalog function:", dead)
EOF
python3 -c "
import duckdb
print(duckdb.sql(\"SELECT function_name, function_type FROM duckdb_functions() WHERE function_name IN ('lead','lag','ntile','first_value','cume_dist','percent_rank','row_number','nth_value') GROUP BY ALL\").fetchall())"
```

## 24. Verify map_extract, get_current_time, union.tag entry

16:39:34.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import duckdb
con = duckdb.connect()
for q in ["SELECT map_extract(MAP {'k': 5}, 'missing')",
          "SELECT map_extract(MAP {'k': 5}, 'k')",
          "SELECT typeof(get_current_time())",
          "SELECT list_intersect([1,2,3],[2,3,4])"]:
    try: print(q, '->', con.sql(q).fetchall())
    except Exception as e: print(q, 'ERR', str(e).splitlines()[0][:100])
EOF
sed -n '/#### `union.tag`/,/^####/p' /home/user/duckdb-web/docs/current/sql/functions/union.md
```

## 25. Re-extract dd and build extension attribution map

19:44:28.

```sh
cd /path/to/scratch && python3 extract.py && python3 - <<'EOF'
import json, re, glob, os
# name -> extension from man pages ("Provided by" section)
ext_of = {}
for rd in glob.glob('/home/user/dd/man/*.Rd'):
    txt = open(rd).read()
    m = re.search(r'Provided by\}\s*\{?\s*\n+\s*The \\code\{(\w+)\} extension', txt)
    ext = m.group(1) if m else None
    for a in re.findall(r'\\alias\{([^}]+)\}', txt):
        ext_of[a.replace('\\%','%')] = ext
json.dump(ext_of, open('dd_ext.json','w'), indent=1)
from collections import Counter
print(Counter(v for v in ext_of.values()).most_common())
EOF
```

## 26. Recompute dd-vs-web coverage both directions

19:44:50.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import json, re, glob, os
dd = json.load(open('dd_names.json'))
ext_of = json.load(open('dd_ext.json'))
web = json.load(open('web_entries.json'))
summary = json.load(open('web_summary.json'))

# 1. web function-page names still not in dd
web_names = set()
for e in web:
    if e['base']: web_names.add(e['base'])
for s in summary:
    m = re.match(r'^([A-Za-z_][A-Za-z0-9_.]*)\s*\(', s['sig'])
    if m: web_names.add(m.group(1))
not_in_dd = sorted(n for n in web_names - set(dd))
print("web sql/functions names still not in dd:", not_in_dd)

# 2. dd names not mentioned anywhere in docs/current
docs = []
for p in glob.glob('/home/user/duckdb-web/docs/current/**/*.md', recursive=True):
    docs.append(open(p, errors='ignore').read())
blob = '\n'.join(docs).lower()
missing = []
for n in sorted(dd):
    if n in ('dd-package',) or not re.match(r'^[A-Za-z_][A-Za-z0-9_.]*$', n):
        continue
    if re.search(r'(?<![a-z0-9_.])' + re.escape(n.lower()) + r'(?![a-z0-9_])', blob):
        continue
    missing.append(n)
from collections import defaultdict
by_ext = defaultdict(list)
for n in missing:
    by_ext[ext_of.get(n) or 'built-in'].append(n)
print(f"\ndd names with no mention anywhere under docs/current: {len(missing)}")
for ext, names in sorted(by_ext.items(), key=lambda kv: -len(kv[1])):
    print(f"== {ext} ({len(names)}):")
    print('  ', ', '.join(names))
EOF
```

## 27. Verify closure of old gaps and spot-check extension pages

19:46:04.

```sh
cd /path/to/scratch && python3 - <<'EOF'
import json
dd = set(json.load(open('dd_names.json')))
catalog = json.load(open('catalog.json'))
main = {r['function_name'] for r in catalog if r['schema_name']=='main'}
print("closed:", all(n in dd for n in ['today','current_date','make_timestamptz','get_current_time','icu_sort_key','json_pretty','->>','current_localtime','current_localtimestamp']))
gap = sorted(n for n in main - dd if not n.startswith('__internal'))
print("python-catalog(main) names still missing from dd:", gap)
print(f"dd names: {len(dd)-1}; main-catalog coverage: {len(main & dd)}/{len(main)}")
EOF
grep -rn "sqlite_query\|ST_ClosestPoint\|ST_SymDifference" /home/user/duckdb-web/docs/current/core_extensions/ 2>/dev/null | head -3; ls /home/user/duckdb-web/docs/current/core_extensions/ | head
```

#!/usr/bin/env python3
# Recovered on 2026-12-20 from the transcript of the Claude Code session that wrote the review
# (2026-07-28), assembled from the original file and its later patches, and not re-run since.
# See README.md in this directory.
"""Run web doc examples through DuckDB 1.5.5 and compare with documented results."""
import duckdb, json, re, math, datetime, decimal

web = json.load(open('web_entries.json'))

NONDET = re.compile(
    r'\b(random|uuid|gen_random_uuid|uuidv[47]|now|today|current_date|current_time'
    r'|get_current_time|get_current_timestamp|current_timestamp|current_localtime'
    r'|current_localtimestamp|transaction_timestamp|version|pg_postmaster_start_time|age|ago'
    r'|current_schema|current_query|current_catalog|current_database|current_setting'
    r'|getenv|current_user|session_user|user|hash|timezone\(\)|epoch_ns\(now)\b',
    re.I)

def fmt(v):
    if v is None: return 'NULL'
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, float):
        if v == int(v) and abs(v) < 1e15: return f'{v:.1f}'
        return repr(v)
    if isinstance(v, (int, decimal.Decimal)): return str(v)
    if isinstance(v, str): return v
    if isinstance(v, bytes):
        out = []
        for b in v:
            if 32 <= b < 127 and b != 92: out.append(chr(b))
            else: out.append('\\x%02X' % b)
        return ''.join(out)
    if isinstance(v, datetime.datetime):
        s = v.isoformat(sep=' ')
        return s
    if isinstance(v, (datetime.date, datetime.time)): return v.isoformat()
    if isinstance(v, list): return '[' + ', '.join(fmt_nested(x) for x in v) + ']'
    if isinstance(v, dict):
        return '{' + ', '.join(f"'{k}': {fmt_nested(x)}" for k, x in v.items()) + '}'
    return str(v)

def fmt_nested(v):
    if isinstance(v, str): return "'" + v + "'"
    if isinstance(v, datetime.date) and not isinstance(v, datetime.datetime):
        return str(v)
    return fmt(v)

def norm(s):
    s = s.strip()
    if s.startswith('`') and s.endswith('`'): s = s[1:-1]
    s = s.strip()
    return s

def eq(docres, actual):
    d, a = norm(docres), actual
    d = d.replace('`', '').replace('Three rows:', 'Multiple rows:')
    if d == a: return True
    if d.replace(' ', '') == a.replace(' ', ''): return True
    # float tolerance incl. doc rounding
    try:
        df, af = float(d), float(a)
        if df == af: return True
        if af != 0 and abs(df - af) / max(abs(df), abs(af)) < 1e-12: return True
        # docs rounded to n digits
        ds = d.rstrip('0')
        ndig = len(ds.split('.')[1]) if '.' in ds else 0
        if abs(df - round(af, ndig)) < 10 ** -(ndig + 6): return True
    except (ValueError, IndexError):
        pass
    return False

con = duckdb.connect()
con.sql("SET TimeZone='America/Los_Angeles'")
results = []
for e in web:
    exs, ress = e['examples'], e['results']
    if not exs or not ress or len(exs) != len(ress): continue
    for ex, res in zip(exs, ress):
        ex_sql = norm(ex)
        res_doc = norm(res)
        if NONDET.search(ex_sql):
            continue
        status, actual = None, None
        try:
            if re.match(r'^(SELECT|WITH|FROM)\b', ex_sql, re.I):
                out = con.sql(ex_sql).fetchall()
                actual = '; '.join(fmt(v) for row in out for v in row)
            else:
                # replicate generate_sql_function_docs.py rendering
                out = con.sql(f"select ({ex_sql})::VARCHAR").fetchall()
                if len(out) != 1:
                    actual = 'Multiple rows: ' + ', '.join(
                        f"'{r[0]}'" if r[0] else 'NULL' for r in out)
                else:
                    actual = f"{out[0][0]}" if out[0][0] else 'NULL'
            status = 'OK' if eq(res_doc, actual) else 'MISMATCH'
        except Exception as ex2:
            status = 'ERROR'
            actual = str(ex2).split('\n')[0][:200]
        results.append(dict(page=e['page'], heading=e['heading'], example=ex_sql,
                            documented=res_doc, actual=actual, status=status))

json.dump(results, open('example_check.json', 'w'), indent=1)
from collections import Counter
print(Counter(r['status'] for r in results))
for r in results:
    if r['status'] == 'MISMATCH':
        print(f"[{r['page']}] {r['heading']}\n  ex : {r['example']}\n  doc: {r['documented']}\n  got: {r['actual']}")

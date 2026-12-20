#!/usr/bin/env python3
# Recovered on 2026-12-20 from the transcript of the Claude Code session that wrote the review
# (2026-07-28), assembled from the original file and its later patches, and not re-run since.
# See README.md in this directory.
"""Extract structured function docs from duckdb-web, DuckDB source JSON, and dd."""
import json, re, glob, os

SCRATCH = os.path.dirname(os.path.abspath(__file__))
WEB = '/home/user/duckdb-web/docs/current/sql/functions'
DD = '/home/user/dd'

# ---------- 1. Web function pages ----------
def parse_web():
    entries = []          # detail blocks
    summary_rows = []     # summary-table rows: (page, name_cell, desc)
    for path in sorted(glob.glob(f'{WEB}/*.md')):
        page = os.path.basename(path)
        text = open(path).read()
        # detail blocks: "#### `heading`" followed by a nostroke table
        for m in re.finditer(r'^#### `(.+?)`\n(.*?)(?=^#### |^### |^## |\Z)',
                             text, re.M | re.S):
            heading, body = m.group(1), m.group(2)
            fields = {}
            for fm in re.finditer(r'^\| \*\*(.+?)\*\* \|\s*(.*?)\s*\|\s*$', body, re.M):
                fields[fm.group(1)] = fm.group(2)
            desc = fields.get('Description', '')
            examples = [v for k, v in sorted(fields.items())
                        if re.fullmatch(r'Example( \d+)?', k)]
            results = [v for k, v in sorted(fields.items())
                       if re.fullmatch(r'Result( \d+)?', k)]
            aliases_raw = [v for k, v in fields.items()
                           if k in ('Alias', 'Aliases', 'Alias(es)')]
            aliases = []
            for a in aliases_raw:
                found = re.findall(r'`([^`]+)`', a) or re.split(r',\s*', a)
                aliases += [re.sub(r'\(.*\)$', '', x).strip() for x in found]
            entries.append(dict(page=page, heading=heading, description=desc,
                                examples=examples, results=results,
                                aliases=aliases, fields=list(fields)))
        # summary tables: rows whose first cell is a linked backticked signature
        for sm in re.finditer(r'^\| \[`(.+?)`\]\(#[^)]*\)\s*\| (.*?) \|\s*$',
                              text, re.M):
            summary_rows.append(dict(page=page, sig=sm.group(1),
                                     desc=sm.group(2).strip(), linked=True))
        # unlinked table rows: first cell is a bare backticked signature/operator
        for sm in re.finditer(r'^\| *`([^`]+)` *\| *(.*?) *\|', text, re.M):
            summary_rows.append(dict(page=page, sig=sm.group(1),
                                     desc=sm.group(2).strip(), linked=False))
    return entries, summary_rows

def base_name(heading):
    """Function base name from a heading like 'foo(a, b)' or operators."""
    h = heading.strip()
    m = re.match(r'^([A-Za-z_][A-Za-z0-9_.]*)\s*\(', h)
    if m:
        return m.group(1)
    return None  # operator / special syntax

# ---------- 2. DuckDB source JSON ----------
def parse_json_meta():
    out = []
    for path in sorted(glob.glob(f'{SCRATCH}/json155/**/functions.json',
                                 recursive=True)):
        rel = os.path.relpath(path, f'{SCRATCH}/json155')
        for e in json.load(open(path)):
            def norm(entry, parent=None):
                exs = entry.get('examples') or ([entry['example']] if entry.get('example') else [])
                return dict(
                    name=re.sub(r'__(postfix|prefix)$', '', e['name']),
                    raw_name=e['name'],
                    file=rel,
                    parameters=entry.get('parameters', ''),
                    description=entry.get('description', ''),
                    examples=exs,
                    categories=entry.get('categories', []),
                    type=e.get('type', ''),
                    aliases=e.get('aliases', []),
                )
            if 'variants' in e:
                for v in e['variants']:
                    out.append(norm(v))
            else:
                out.append(norm(e))
    return out

# ---------- 3. dd package ----------
def parse_dd():
    # documented names: \alias entries across man pages
    alias_map = {}  # name -> rd file
    for rd in glob.glob(f'{DD}/man/*.Rd'):
        txt = open(rd).read()
        for a in re.findall(r'\\alias\{([^}]+)\}', txt):
            alias_map[a.replace('\\%', '%')] = os.path.basename(rd)
    # descriptions/examples per @name block in duckdb-funs.R
    funs = {}
    txt = open(f'{DD}/R/duckdb-funs.R').read()
    blocks = re.split(r"\n(?=#' DuckDB function )", txt)
    for b in blocks:
        nm = re.search(r"#' @name (\S+)", b)
        if not nm:
            continue
        name = nm.group(1)
        dm = re.search(r"#' @description\n((?:#'.*\n)+?)#'\n", b)
        desc = ''
        if dm:
            desc = ' '.join(l.lstrip("#' ").rstrip()
                            for l in dm.group(1).splitlines()).strip()
        exs = re.findall(r"#' ```\n((?:#'.*\n)+?)#' ```", b)
        examples = []
        for e in exs:
            examples += [l[3:] for l in e.splitlines() if l.startswith("#' ")]
        funs[name] = dict(description=desc, examples=examples)
    return alias_map, funs

if __name__ == '__main__':
    entries, summary = parse_web()
    for e in entries:
        e['base'] = base_name(e['heading'])
    json.dump(entries, open(f'{SCRATCH}/web_entries.json', 'w'), indent=1)
    json.dump(summary, open(f'{SCRATCH}/web_summary.json', 'w'), indent=1)
    meta = parse_json_meta()
    json.dump(meta, open(f'{SCRATCH}/json_meta.json', 'w'), indent=1)
    alias_map, dd_funs = parse_dd()
    json.dump(alias_map, open(f'{SCRATCH}/dd_names.json', 'w'), indent=1)
    json.dump(dd_funs, open(f'{SCRATCH}/dd_funs.json', 'w'), indent=1)
    print('web detail entries:', len(entries))
    print('web summary rows:', len(summary))
    print('json meta entries:', len(meta))
    print('dd documented names:', len(alias_map), '; dd fun blocks:', len(dd_funs))

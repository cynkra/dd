# Review harness for the duckdb.org function-docs review

The scripts, commands and outputs behind [`../duckdb-web-docs-review.md`](../duckdb-web-docs-review.md).

## Status

Everything in this directory is **recovered and not re-run**.
The review was written on 2026-07-28 in a Claude Code session whose working files lived only in that session's container.
On 2026-12-20 the files were recovered from the session transcript and committed here.
Nothing was executed again on that day, beyond checking that the two Python files parse.
Treat the directory as the record of how the review's numbers came about, not as a maintained tool.

## Files

- [`extract.py`](extract.py) parses the function pages of a `duckdb-web` checkout, the `functions.json` files of a DuckDB source tree,
  and the `dd` package into JSON files next to the script.
  It is the file the session wrote, with its two later changes applied in order: one edit and one patch of three replacements.
- [`verify_examples.py`](verify_examples.py) runs every inline example of the parsed pages on a DuckDB engine
  and compares the result with the documented one, rendered the way `scripts/generate_sql_function_docs.py` in `duckdb-web` renders it.
  It is the file the session wrote, with its two later patches applied in order: one replacement, then three.
- [`steps.md`](steps.md) lists the 27 commands the session ran around those two scripts, in order:
  the catalog dump, the coverage and alias comparisons, and the spot checks on the engine.
- [`outputs.md`](outputs.md) holds the outputs of 17 of those steps, the ones the review's numbers rest on.

Applying the changes was mechanical: each one is an exact string replacement, and every replacement matched exactly once.
The only text added to the two scripts is the three-line comment under the first line.

## What the commands expect

The paths are those of the session's container and are kept as recovered:

- `/home/user/duckdb-web`, `/home/user/dd` and `/home/user/duckdb` are checkouts of
  [`duckdb/duckdb-web`](https://github.com/duckdb/duckdb-web), this repository, and [`duckdb/duckdb`](https://github.com/duckdb/duckdb).
- `/path/to/scratch` stands for the session's scratch directory, which held the two scripts and their JSON files.
  This is the one substitution made in `steps.md` and `outputs.md`.
- The engine is the Python package `duckdb` 1.5.5, and the `functions.json` files are those of tag `v1.5.5`, extracted in step 1.

## Which output backs which number

- 59 `functions.json` files at `v1.5.5`: step 1.
- 594 detail blocks, 830 summary-table rows and 436 flattened JSON entries: step 9.
- 901 distinct `main`-schema names: step 21.
- 755 scalar, aggregate and macro names, of which 496 are on the function pages: step 6.
- 387 examples that reproduce, 30 mismatches and 31 errors: step 15, with the errors listed by step 16.
- The engine results quoted in section 1 of the review: steps 11, 12, 17, 19 and 24.
- 1221 documented `dd` names, 880 of 901 catalog names covered, and 257 names with no mention under `docs/current/`: steps 25 to 27.

## Where the record and the review disagree

- The review says 461 examples were executed.
  The three recovered runs of `verify_examples.py` count 455, 455 and 448 examples, and the last one is the run with 387, 30 and 31.
  No recovered output shows 461.
- The 496 names on the function pages come from step 6, which ran before the two parser fixes of steps 8 and 9.
  Step 10, after the fixes, counts 75 named functions missing from the pages under a narrower definition.
  The two counts were never reconciled, so 496 may be too low.

## What is left out

- The outputs of the superseded intermediate runs (steps 4, 8, 13 and 14).
- Two long listings: the 259 page descriptions that differ from the JSON or catalog text (step 18, about 30 kB),
  and the 26 summary rows that differ from their detail block (step 23, about 8 kB).
- The outputs of four small inspection steps (3, 7, 20 and 22).

They can be recovered again from the transcript of the
[originating session](https://claude.ai/code/session_01PpkBXvwJDysHMi77B75em8).

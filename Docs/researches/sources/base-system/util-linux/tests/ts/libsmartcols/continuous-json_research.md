# Research: sources/base-system/util-linux/tests/ts/libsmartcols/continuous-json

Source group: `group-009452-64fe1063fb8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/libsmartcols/continuous-json`

- **Purpose**: Minimal smoke test for a libsmartcols helper that emits “continuous JSON” output at fixed width (`--width 80`).
- **Important symbols/config**:
  - `TS_TOPDIR`, `TS_DESC`, `ts_init`, `ts_finalize` are standard test-harness hooks.
  - `TESTPROG="$TS_HELPER_LIBSMARTCOLS_CONTINUOUS_JSON"` binds the helper binary from environment/harness setup.
- **Dependencies**:
  - `tests/ts/functions.sh` for all `ts_*` helpers.
  - Built helper binary exposed via `TS_HELPER_LIBSMARTCOLS_CONTINUOUS_JSON`.
- **Integration role**: Entry-level regression coverage for JSON-mode formatting path in libsmartcols helpers.
- **Risks**:
  - Very narrow coverage (single invocation, one width).
  - `TS_DESC="title"` appears copy-pasted/misaligned with filename intent.
- **Study notes**:
  - Compare with `title` test: same structure, different helper. Good candidate for shared template refactor.

---

### `sources/base-system/util-linux/tests/ts/libsmartcols/filter`

- **Purpose**: Broad behavioral test matrix for libsmartcols filter-expression parsing/evaluation across numeric, float, boolean, string, and invalid syntax cases.
- **Important symbols/config**:
  - `TESTPROG="$TS_HELPER_LIBSMARTCOLS_FROMFILE"`.
  - Uses Bash associative arrays `declare -A FILTERS` per category.
  - Subtests via `ts_init_subtest "$prefix-$name"`; expression logged to output.
  - Invalid-expression section rewrites parser diagnostics with  
    `sed -i -e 's/syntax error.*/<bison syntax error message removed>/g'`.
- **Dependencies**:
  - Harness (`functions.sh`), helper binary, and many fixture files under `$TS_SELF/files` (`col-*`, `data-*`).
  - Bash feature dependency: associative arrays require Bash 4+.
- **Integration role**: Core regression net for filter grammar/operator semantics and type coercion behavior.
- **Risks**:
  - Iteration over `"${!FILTERS[@]}"` is not ordered; output order may vary by shell/runtime.
  - Most non-broken cases discard stderr (`2> /dev/null`), which can hide warnings/regressions.
  - `sed -i` behavior differs across platforms (GNU vs BSD), though util-linux CI is typically Linux.
- **Study notes**:
  - Good map of supported operators (`&&`, `||`, comparison ops, regex `=~`/`!~`) and accepted boolean literals (`TRUE/true/1`, `FALSE/false/0`).

---

### `sources/base-system/util-linux/tests/ts/libsmartcols/fromfile`

- **Purpose**: Large feature suite for table rendering from file-backed column/data definitions, including tree mode, JSON, width/padding modes, wrapping, raw/export output, and separators.
- **Important symbols/config**:
  - `TESTPROG="$TS_HELPER_LIBSMARTCOLS_FROMFILE"`.
  - Repeated `ts_init_subtest`/`ts_run` blocks define scenario-specific command lines.
  - Tree configs: `--tree-id-column`, `--tree-parent-column` with varying column positions.
  - Width/layout controls: `--width`, `--maxout`, `--minout`, strict/noextremes/hidden/trunc/wrap variants.
  - Debug env toggle: `LIBSMARTCOLS_DEBUG_PADDING=on` for padding-focused subtests.
  - Output modes: `--json`, `--raw`, `--export`, `--colsep`.
- **Dependencies**:
  - Harness and helper plus many fixtures in `$TS_SELF/files`.
  - Correct fixture pairing/order is crucial (`--column ...` matched with corresponding data files).
- **Integration role**: Primary integration-level regression suite for libsmartcols formatting and behavior combinations.
- **Risks**:
  - High coupling to fixture file contents/order; easy to break silently when adding/reordering inputs.
  - Many outputs are width-sensitive; environment differences (locale/terminal assumptions) can affect expectations.
  - Test size/complexity makes failure triage slower without per-feature grouping docs.
- **Study notes**:
  - This file effectively documents supported CLI surface of the helper; useful starting point for understanding feature interactions.

---

### `sources/base-system/util-linux/tests/ts/libsmartcols/termreduce-loop`

- **Purpose**: Single-shot regression test for `TS_HELPER_SCOLS_TERMREDUCE`, likely targeting terminal-width reduction loop behavior.
- **Important symbols/config**:
  - `TESTPROG="$TS_HELPER_SCOLS_TERMREDUCE"`.
  - One `ts_run` call, no subtests.
- **Dependencies**:
  - Harness (`functions.sh`) and helper binary.
- **Integration role**: Focused guard for one historically sensitive code path (name suggests loop/reduction logic).
- **Risks**:
  - No scenario matrix; only one execution path is exercised.
  - Validation details are implicit in harness/expected artifacts, not visible in this script.
- **Study notes**:
  - The inline comment says exact output matching is required; confirm where expected baseline is stored in ts framework metadata.

---

### `sources/base-system/util-linux/tests/ts/libsmartcols/title`

- **Purpose**: Smoke test for title rendering behavior in libsmartcols helper with fixed width.
- **Important symbols/config**:
  - `TESTPROG="$TS_HELPER_LIBSMARTCOLS_TITLE"`.
  - Runs helper once with `--width 80`.
- **Dependencies**:
  - Harness and helper binary (`TS_HELPER_LIBSMARTCOLS_TITLE`).
- **Integration role**: Minimal regression check for title-format output path.
- **Risks**:
  - Single parameter set; weak coverage for edge widths/content combinations.
- **Study notes**:
  - Structurally identical to `continuous-json`; differences are entirely helper target and semantics.


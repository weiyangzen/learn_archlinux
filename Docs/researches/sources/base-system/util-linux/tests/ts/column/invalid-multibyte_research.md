# Research: sources/base-system/util-linux/tests/ts/column/invalid-multibyte

Source group: `group-009410-61697f7389d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/column/ansiescape`
- **Purpose:** Validates `column` handling of ANSI escape/control sequences in both plain column mode and table mode.
- **Important symbols/config:**
  - `TS_TOPDIR`, `TS_DESC="ansiescape"`, `ts_init`, `ts_finalize`.
  - Subtests: `sgr`, `scs`.
  - `sgr`: reads `$TS_SELF/files/ansiescape`, pipes through `column --columns 32`, then `cat -v` to make control chars visible in golden output.
  - `scs`: explicitly tests SCS reset sequence (`\033(B`) interaction with color codes in table parsing.
- **Dependencies:** test harness (`functions.sh`), `$TS_CMD_COLUMN`, fixture file `files/ansiescape`, shell `printf` escape expansion.
- **Integration role:** Regression coverage for terminal-sequence-aware width/parsing logic in `column`/libsmartcols.
- **Risks:** Output can vary if terminal/control-sequence interpretation or locale behavior changes; `printf '%b' "$(cat ...)"` is sensitive to file content escaping.
- **Study notes:** Cross-check expected output files for whether escapes are preserved, stripped, or width-neutralized.

### `sources/base-system/util-linux/tests/ts/column/columnate`
- **Purpose:** Exercises classic columnation behavior across output widths and fill strategies.
- **Important symbols/config:**
  - `TS_DESC="columnate"`.
  - Subtests for `-c` widths `80`, `50`, `250`.
  - Compares default fill order vs `--fillrows`.
  - Input fixture: `$TS_SELF/files/onecolumn`.
- **Dependencies:** harness (`functions.sh`), `$TS_CMD_COLUMN`, fixture file.
- **Integration role:** Baseline layout regression tests for non-table mode packing algorithm.
- **Risks:** Width-sensitive expectations may be brittle across locale/display-width changes.
- **Study notes:** Helpful to map each subtest to internal packing mode (column-major vs row-major) when debugging layout regressions.

### `sources/base-system/util-linux/tests/ts/column/invalid-multibyte`
- **Purpose:** Checks robustness when input contains invalid UTF-8 bytes.
- **Important symbols/config:**
  - `TS_DESC="invalid multibyte"`.
  - Sends `\x94\x7e\n` under `LC_ALL=C.UTF-8` into `column`.
- **Dependencies:** harness, `$TS_CMD_COLUMN`, locale availability for `C.UTF-8`.
- **Integration role:** Defensive regression test for multibyte decoding/error handling paths.
- **Risks:** Locale portability (`C.UTF-8` may differ/missing on some systems), behavior may vary by libc.
- **Study notes:** Confirm whether expected behavior is “no crash”, specific substitution, or specific stderr diagnostics.

### `sources/base-system/util-linux/tests/ts/column/multi-file`
- **Purpose:** Verifies `column` behavior when multiple input files are provided in one invocation.
- **Important symbols/config:**
  - `TS_DESC="multiple files"`.
  - Command: `column -x -c 50` with the same `fivecols` file passed three times.
  - `-x` tests fill-by-columns behavior in multi-file stream.
- **Dependencies:** harness, `$TS_CMD_COLUMN`, fixture `files/fivecols`.
- **Integration role:** Ensures argument/file concatenation and layout remain stable across multi-file input.
- **Risks:** Failures can be hard to localize (file concatenation vs formatter logic).
- **Study notes:** Useful to compare with single-file equivalent output to isolate multi-input effects.

### `sources/base-system/util-linux/tests/ts/column/table`
- **Purpose:** Comprehensive coverage for `column --table` features, formatting controls, selectors, and output modes.
- **Important symbols/config:**
  - Harness setup includes `ts_check_wcsspn` (wide-char related prerequisite).
  - Extensive subtests cover separators (`--input-separator`, `--output-separator`, `--separator`), empty-line handling, column hiding/ordering/limiting, truncation/wrapping/right alignment, tree rendering (`--tree*`), JSON output (`--json`, `LIBSMARTCOLS_JSON=lines|compact`), spacing (`--use-spaces`), header-derived columns (`-K`), negative/range selectors (`--table-right -1,-2,2-3`), and explicit column specs (`-C`, `strictwidth`, `trunc`).
  - Uses multiple fixtures (`table`, `table-sep*`, `mountinfo`, `table-empty-lines`) and inline `echo/printf` cases.
- **Dependencies:** harness API (`ts_init_subtest`, logging), `$TS_CMD_COLUMN`, libsmartcols JSON env behavior, fixture files.
- **Integration role:** Primary end-to-end regression suite for table-mode parsing/formatting semantics; likely high-signal for CLI compatibility.
- **Risks:**
  - Very broad surface means failures may cascade from a shared parser/width routine.
  - Width- and locale-sensitive behavior can cause platform-specific diffs.
  - Env-driven JSON mode (`LIBSMARTCOLS_JSON`) can introduce hidden coupling in CI environments.
- **Study notes:**
  - Group subtests by capability area (parse, selection, layout, serialization) when triaging.
  - `mountinfo`-based cases appear to stress realistic long-field behavior and are likely key for truncation/wrap regressions.


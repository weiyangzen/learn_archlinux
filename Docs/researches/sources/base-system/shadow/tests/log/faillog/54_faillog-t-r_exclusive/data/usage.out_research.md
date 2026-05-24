# Research: sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/data/usage.out

Source group: `group-006503-4f879863fe0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/data/usage.out`

**Purpose**
- Golden output fixture for `faillog --help`/usage text in the Shadow test suite.
- Supports a negative/validation scenario under `54_faillog-t-r_exclusive` (likely tied to incompatible `-t` and `-r` behavior), by providing canonical usage guidance text.

**Important symbols / configuration surfaced**
- Command form: `Usage: faillog [options]`.
- Options explicitly documented:
  - `-a/--all`
  - `-h/--help`
  - `-l/--lock-secs SEC`
  - `-m/--maximum MAX`
  - `-r/--reset`
  - `-R/--root CHROOT_DIR`
  - `-t/--time DAYS`
  - `-u/--user LOGIN/RANGE`
- Semantics encoded in text:
  - `-u` can scope display/maintenance operations.
  - `-r`, `-m`, `-l` are mutating/maintenance flags.
  - `-t` is a recency filter for display.

**Dependencies**
- Depends on `faillog` CLI help strings staying byte-for-byte compatible with this fixture (or test normalization rules, if any).
- Indirect dependency on Shadow’s option parser and i18n/locale behavior (help text language/format must match expected output).

**Integration role**
- Acts as assertion data for test comparison in the `faillog` test tree.
- Helps detect regressions in CLI contract/documentation when options or wording change.

**Risks**
- Brittle to harmless text edits (spacing, wrapping, punctuation, wording).
- Could fail under localization changes if tests assume English output.
- If option set evolves but fixture is not updated, tests may fail even when runtime behavior is correct.

**Study notes**
- This file documents the expected public CLI surface at test time; treat it as contract evidence for `faillog` options.
- When changing option names/descriptions in source, update this fixture and adjacent exclusivity tests together.
- Path naming suggests a specific exclusivity check (`t` vs `r`); confirm by reading the corresponding test driver script in the same case directory.


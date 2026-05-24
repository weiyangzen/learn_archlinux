# Research: sources/base-system/util-linux/tests/ts/hexdump/format-strings

Source group: `group-009437-7ef020fc858c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/hexdump/format-strings`

**Purpose**
- Regression test script for `hexdump` format-string behavior, including empty-format edge cases and built-in output modes (`1-byte`, `2-byte`, canonical).
- Verifies output stability across endian variants by selecting expected-output suffixes.

**Important Symbols / Configuration**
- `TS_TOPDIR`, `TS_DESC`, `FILES`: test harness root, test name, fixture directory.
- `TS_CMD_HEXDUMP`, `TS_HELPER_SYSINFO`: required commands validated via `ts_check_test_command`.
- `BYTE_ORDER`, `BE_EXT`: detects `BE` and appends `.BE` to `TS_EXPECTED` for endian-specific golden files.
- Subtests:
  - `empty-format`: exercises `--format`/`-e` with empty segments (`'2 "" "%x"'`, `'4 "%x"' -e '2 ""'`).
  - `1b_*`, `canon`, `2b_*`: standard format families on `ascii.in`.

**Dependencies**
- Shared test harness: `functions.sh` (`ts_init`, `ts_init_subtest`, `ts_finalize_subtest`, `ts_finalize`).
- Input fixture: `ts/hexdump/files/ascii.in`.
- Runtime binaries/helpers exposed by harness env.

**Integration Role**
- Part of util-linux test suite for `hexdump`; validates parser/formatter behavior and prevents regressions in option aliases and record layouts.
- Endianness branch ensures CI portability across architectures.

**Risks**
- High coupling to exact textual output (golden files), so benign formatting changes can fail tests.
- Endian split only checks `BE` vs implicit little-endian; any additional platform-specific variation could still break.
- Here-string input (`<<<`) and shell behavior assume bash-compatible execution (already enforced by shebang).

**Study Notes**
- Good entry point for understanding legacy `-e`/`--format` grammar acceptance.
- `empty-format` subtest suggests historical bug coverage (`#885314`), likely tied to parser robustness around blank format units.

---

### `sources/base-system/util-linux/tests/ts/hexdump/highlighting`

**Purpose**
- Comprehensive coverage of `hexdump` highlighting extension (`_L[...]`) with color rules by:
  - literal char/value matching,
  - offset/range matching,
  - combined value+offset predicates,
  - negation (`!`),
  - unit-size interactions (`1/2/4-byte print units`),
  - error cases (wrong byte count, invalid range).

**Important Symbols / Configuration**
- `OPTS="--color=always"` forces ANSI-color output for deterministic highlight checks.
- `ADDRFMT='-e "%07.7_Ax\n"'` standardizes address-line format used across many subtests.
- `BE_EXT` handling is reused for endian-sensitive expected files.
- `_L[...]` rule syntax exercised in many forms:
  - by value: `red:A`, `red:0x41`, `red:0101`
  - by offset/range: `red@130`, `red@193-194`
  - by value at offset: `red:0x61@194`
  - negation: `!green:c@196`, `!red:B @130-131`
- Canonical-layout tests (`canon-*`) validate color behavior across address, hex-byte columns, and printable text columns.
- Multi-byte unit semantics tested via `8/2` and `8/4` format units to confirm highlight boundaries do/don’t span print units.

**Dependencies**
- Same harness and command dependencies as above (`functions.sh`, `TS_CMD_HEXDUMP`, `TS_HELPER_SYSINFO`).
- Fixture `ascii.in`; some tests inject stdin (`<<< "@@@@"`) for controlled 4-byte cases.

**Integration Role**
- Acts as functional spec-by-example for highlight grammar and matching semantics.
- Validates not only positive coloring but also parser/runtime error behavior, which is critical for CLI UX and backward compatibility.

**Risks**
- Extremely output-sensitive due to ANSI escape sequences; terminal/color behavior changes can cause churn.
- Complex rule grammar means small parser changes may break many subtests; this is good for coverage but raises maintenance cost.
- Some comments/labels appear slightly inconsistent (`gray` vs `red` mention, typo-like comments), which can confuse future maintainers if expected files are not consulted.

**Study Notes**
- This file is the best compact reference for `_L[...]` grammar and semantics.
- The `2b_dec-*` and `4b_dec-*` blocks are key for understanding how highlight predicates map onto print-unit boundaries rather than raw byte stream alone.
- Error-oriented subtests (`2b_dec-6/7`, `4b_dec-5`) indicate intended validation constraints (string length vs range width, range direction).


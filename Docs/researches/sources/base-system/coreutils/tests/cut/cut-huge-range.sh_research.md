# Research: sources/base-system/coreutils/tests/cut/cut-huge-range.sh

Source group: `group-001181-53b2e32b4bdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/cut/bounded-memory.sh`

- **Purpose**: Verifies `cut` stays within bounded memory for option sets that should be streamable (`-c1`, `-b1`, `-s -f2`, `-f1`) when reading unbounded input (`/dev/zero`).
- **Important symbols/configuration**:
  - `get_min_ulimit_v_ timeout 10 cut -b1 /dev/null` computes a baseline virtual-memory limit.
  - Per-case run uses `ulimit -v $(($vm+6000))` and `timeout 0.5`.
  - Expects exit `124` (timeout), not OOM/crash; otherwise flags failure and logs `err`.
  - Explicitly excludes `-s -f1` (documented as inherently unbounded).
- **Dependencies**:
  - `tests/init.sh` helpers: `path_prepend_`, `print_ver_`, `get_min_ulimit_v_`, `skip_`, `Exit`.
  - Runtime tools: `timeout`, shell `ulimit`, `cut`, `/dev/zero`.
- **Integration role**: Regression/performance-safety test in the `cut` suite to catch memory-growth behavior changes.
- **Risks**:
  - Timing- and environment-sensitive (`timeout 0.5`, VM accounting differences).
  - Hardcoded `+6000` margin may be brittle across sanitizers/platforms.
- **Study notes**:
  - This test distinguishes “can process forever” from “allocates too much before timeout.”
  - Good companion to huge-range tests that stress parser/allocation paths differently.

---

## `sources/base-system/coreutils/tests/cut/cut-huge-range.sh`

- **Purpose**: Ensures very large range specs do not trigger large upfront allocations and validates upper-bound parsing behavior.
- **Important symbols/configuration**:
  - `getlimits_` provides `UINTMAX_MAX`/`UINTMAX_OFLOW`.
  - `CUT_MAX=$(expr $UINTMAX_MAX - 1)` is sentinel max accepted range endpoint.
  - VM limit derived from `get_min_ulimit_v_ ...` then adjusted by `+1000` (documented workaround reference).
  - Checks:
    - `cut -b$CUT_MAX- /dev/null`
    - `cut -b1-$CUT_MAX /dev/null`
    - rejection (`returns_ 1`) for `-b$UINTMAX_MAX` and overflow token.
  - `compare /dev/null err` asserts no unexpected stderr output.
- **Dependencies**:
  - `tests/init.sh` helpers: `getlimits_`, `returns_`, `get_min_ulimit_v_`, `skip_`, `compare`, `Exit`.
  - Shell `ulimit`, `expr`, `cut`.
- **Integration role**: Regression test for historical large-range allocation bugs (noted in comments by version).
- **Risks**:
  - Depends on VM-limit behavior and shell support for `ulimit`.
  - Skips under some setups (e.g., ASAN/shell limitations), reducing coverage in those runs.
- **Study notes**:
  - Separates “legal maximal value” from “must-fail boundary/overflow.”
  - Focuses on parser/allocation policy, not output correctness.

---

## `sources/base-system/coreutils/tests/cut/cut.pl`

- **Purpose**: Main exhaustive behavioral test matrix for `cut`, covering bytes/chars/fields, delimiters, complements, newline and NUL-terminated modes, whitespace-delimited modes, diagnostics, historical regressions, and multibyte locale behavior.
- **Important symbols/configuration**:
  - Locale normalization: `LANGUAGE/LANG/LC_ALL='C'`; optional multibyte locale via `LOCALE_FR_UTF8`.
  - Expected diagnostic strings centralized (`$from_field1`, `$inval_pos`, `$single_char`, etc.) to assert exact errors.
  - `$limits->{IO_BUFSIZE}` drives boundary-length tests.
  - `@Tests` contains named vectors (`[name, args..., {IN=>...}, {OUT=>...}, {ERR=>...}, {EXIT=>...}]`).
  - Multibyte expansion:
    - Duplicates baseline tests with `-mb` suffix and locale ENV override.
    - Adds targeted MB-only cases (`-c`, `-b -n`, MB delimiters, `-w`, `-z`, `--complement`, `-F`).
  - Final execution: `@Tests = triple_test \@Tests;` then `run_tests(...)`.
- **Dependencies**:
  - Perl test harness functions assumed from coreutils test framework: `getlimits`, `triple_test`, `run_tests`.
  - Environment-provided locale vars (`LOCALE_FR_UTF8`, `LOCALE_FR`), `locale charmap`.
- **Integration role**: Canonical functional regression suite for `cut`; acts as compatibility contract across historical bug fixes.
- **Risks**:
  - Large matrix can be sensitive to locale availability and exact diagnostic wording.
  - Some cases encode behavior differences vs external patches (`coreutils-i18n` notes), so portability assumptions must be explicit.
- **Study notes**:
  - Useful map of feature semantics and edge cases; test names/comments capture bug history.
  - For code changes, this file is the primary place to locate expected behavior before editing implementation.

---

## `sources/base-system/coreutils/tests/cut/mb-non-utf8.sh`

- **Purpose**: Validates `cut` correctness in a **non-UTF-8 multibyte locale** (`zh_CN.gb18030`), including valid multibyte delimiters and invalid single-byte delimiter handling.
- **Important symbols/configuration**:
  - Forces `LC_ALL=zh_CN.gb18030`; verifies active charmap equals `GB18030` or skips.
  - Constructs delimiters:
    - `delim_gb18030` = valid 2-byte GB18030 char (`\xa2\xe3`).
    - `delim_ff` = `\xff` (invalid GB18030 byte but intentionally tested as single-byte delimiter).
  - Exercises:
    - `-d/-f` with output delimiter replacement.
    - `-c` and `-b -n` behavior on multibyte character boundaries.
    - `--complement`, missing trailing newline behavior, `-z`, empty fields with `--output-delimiter`.
- **Dependencies**:
  - `tests/init.sh` helpers: `skip_`, `compare`, `framework_failure_`, `Exit`.
  - External locale support (`zh_CN.gb18030`), `locale`, `sed`, `printf`, `cut`.
- **Integration role**: Adds locale-encoding coverage not fully represented by UTF-8-focused tests in `cut.pl`.
- **Risks**:
  - Locale availability/configuration is platform-dependent; likely to skip in minimal CI images.
  - Encoded-byte test literals can be fragile if shell/locale handling differs.
- **Study notes**:
  - Confirms policy: all single-byte delimiters are supported even if byte is invalid in locale encoding.
  - Good reference for GB18030-specific boundary semantics for `-c` vs `-b -n`.


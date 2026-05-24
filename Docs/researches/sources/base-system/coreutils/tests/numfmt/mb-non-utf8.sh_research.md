# Research: sources/base-system/coreutils/tests/numfmt/mb-non-utf8.sh

Source group: `group-001207-91ad9d21e76d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/coreutils/tests/numfmt/mb-non-utf8.sh`

**Purpose**
- Regression test for `numfmt` behavior under a non-UTF-8 multibyte locale (`zh_CN.gb18030`).
- Verifies delimiter handling when delimiter bytes include both valid multibyte chars and invalid single-byte values for that charset.

**Important symbols / configuration**
- `. "${srcdir=.}/tests/init.sh"; path_prepend_ ./src`: pulls in coreutils test harness and ensures local `numfmt` is tested.
- `export LC_ALL=zh_CN.gb18030`: forces locale for the test process.
- `locale charmap | sed 's/gb/GB/'` check: skips unless GB18030 charset is actually available.
- Delimiter loop tests:
  - `,`
  - `:`
  - `"\xa2\xe3"` (multibyte sequence)
  - `"\xff"` (invalid GB18030 byte, but expected to work as single-byte delimiter)
- Assertion: `numfmt --from=si --field=2 -d "$delim" "1${delim}2K"` must produce `1${delim}2000`.

**Dependencies**
- Shell test framework functions from `tests/init.sh` (`print_ver_`, `skip_`, `Exit`).
- External commands: `locale`, `sed`, `env`, `printf`.
- Runtime locale data for `zh_CN.gb18030`.

**Integration role**
- Specialized edge-case coverage complementing generic `numfmt` tests, specifically multibyte/charset-sensitive delimiter scanning (`strchr/mbschr/mbsstr` behavior mentioned inline).

**Risks**
- Locale availability/platform differences can cause frequent skip.
- Assumes exact charset naming behavior adjusted only by `sed 's/gb/GB/'`; unusual locale tool output could break detection.

**Study notes**
- Good reference for how coreutils tests gate locale-sensitive cases safely (`skip_` vs fail).
- Demonstrates intended contract: delimiter parsing accepts arbitrary single-byte delimiter values even if invalid in locale encoding.

---

### FILE: `sources/base-system/coreutils/tests/numfmt/numfmt.pl`

**Purpose**
- Main comprehensive test suite for `numfmt`, covering parsing, scaling, rounding, formatting, locale behavior, field/delimiter logic, error paths, and large-number limits.
- Encodes many historical regressions and corner-case contracts.

**Important symbols / configuration**
- `$prog = 'numfmt'`, `$try = "Try '$prog --help'..."`: centralized expected error text fragments.
- `@ENV{qw(LANGUAGE LANG LC_ALL)} = ('C') x 3`: default deterministic locale.
- `$locale = $ENV{LOCALE_FR_UTF8}` with fallback to `C`: opt-in locale/grouping tests.
- `getlimits()`: provides architecture/runtime-dependent constants (`UINTMAX_MAX`, overflow sentinels).
- Test collections:
  - `@Tests`: core behavior and most option interactions.
  - `@NullDelim_Tests`: `-z` null-terminated input/output behavior.
  - `@Limit_Tests`: very large numeric values, overflow, precision-loss diagnostics.
  - `@Locale_Tests`: grouping/decimal-point/multibyte separator behavior in non-C locale.
- Conditional inclusion:
  - `@Limit_Tests` only when `---debug` reports `MAX_UNSCALED_DIGITS: 18`.
  - `@Locale_Tests` only when locale/grouping behavior matches external `printf`.
- Auto-generated suffix matrix:
  - Iterates `A..Z`, `a..z` validating accepted SI/IEC suffixes and expected failures.
- Output normalization pass:
  - Appends trailing newline to expected `OUT` unless nonzero `EXIT` is expected.
- Runner:
  - `run_tests($program_name, $prog, \@Tests, $save_temps, $verbose)`.

**Dependencies**
- Coreutils Perl test framework (via imported `run_tests`, `getlimits` from test harness environment).
- External shell utilities invoked from Perl: `grep`, `printf`, `tr`, `env`.
- Locale configuration via environment (`LOCALE_FR_UTF8`).

**Integration role**
- Primary behavioral contract for `numfmt`; changes in parser/formatter semantics should be validated against this file first.
- Serves as cross-feature interaction spec (e.g., precedence of delimiter vs unit-separator, grouping vs `--to`, `--format` constraints).

**Risks**
- High brittleness of exact stderr text matching across implementations/translations (mitigated by forcing `C` locale and some substitutions).
- Conditional tests depend on host libc/locale/long-double behavior, which can reduce coverage on some systems.
- Very large monolithic test list: maintenance risk and harder root-cause isolation when refactoring.

**Study notes**
- Key precedence/documentation encoded by tests:
  - Field/delimiter parsing happens before suffix/unit parsing.
  - `--invalid` modes (`abort/warn/ignore/fail`) materially change output+exit semantics.
  - Locale-sensitive behavior is explicitly sanity-checked against system `printf` before assertion.
- Useful map for implementation areas: suffix parser, human-readable conversion, format-string validator, field-range parser, and overflow handling paths.


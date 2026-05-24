# Research: sources/base-system/coreutils/tests/fmt/goal-option.sh

Source group: `group-001190-ce242fe9b4fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/tests/fmt/base.pl`

- **Purpose**: Perl-driven baseline regression suite for `fmt`, covering option parsing, width validation, prefix behavior, file-open failures, and historical edge cases.
- **Important symbols/configuration**:
  - `@Tests`: table of test vectors (`args`, `IN/OUT/ERR/EXIT` expectations).
  - `getlimits()`: supplies platform-specific error text (used for ERANGE checks on very large widths).
  - `run_tests(...)`: executes all cases against `fmt`.
  - Uses `DEBUG` and `VERBOSE` env vars to control temp retention/logging.
- **Dependencies**:
  - Coreutils Perl test harness functions (`getlimits`, `run_tests`), plus `fmt` binary.
  - Locale/encoding-relevant behavior (8-bit prefix case with `ç`).
- **Integration role**: Acts as a broad “contract” test for CLI semantics and regression history; complements narrower shell tests.
- **Risks**:
  - Error-message string matching is strict and can be brittle across diagnostic wording changes.
  - Depends on platform `ERANGE` text from harness; mismatch can fail tests even if behavior is correct.
- **Study notes**:
  - `pfx-of-pfx` explicitly protects against an old bug where strict-prefix lines could become empty.
  - `obs-1` confirms legacy `-WIDTH` parsing constraints and expected guidance toward `-w N`.

## FILE: `sources/base-system/coreutils/tests/fmt/goal-option.sh`

- **Purpose**: Verifies `fmt -g` (“goal width”) interaction with `-w` by checking paragraph line-break quality/placement.
- **Important symbols/configuration**:
  - Input fixture `base` (long Texinfo-like paragraph).
  - Command under test: `fmt -g 60 -w 72 base > out`.
  - Golden output `exp`; `compare exp out`.
- **Dependencies**:
  - `tests/init.sh` helpers: `path_prepend_`, `print_ver_`, `compare`, `framework_failure_`, `Exit`.
  - `fmt` binary.
- **Integration role**: Ensures paragraph optimization behavior remains stable when both preferred and max widths are set.
- **Risks**:
  - Highly sensitive to algorithmic tie-break changes in line breaking.
  - Golden text includes punctuation/quotes that may expose locale- or tokenizer-related shifts.
- **Study notes**:
  - Encodes expected sentence-aware balancing rather than just hard wrapping.

## FILE: `sources/base-system/coreutils/tests/fmt/long-line.sh`

- **Purpose**: Regression test that `fmt -s` handles extremely long single-line input without failure or malformed wrapping.
- **Important symbols/configuration**:
  - Generates long `in` line via `printf '%2030s\n' ' ' | sed 's/../ y/g'`.
  - Compares output of `fmt -s in` to a large fixed `exp`.
- **Dependencies**:
  - Shell utilities: `printf`, `sed`.
  - Harness helpers from `tests/init.sh`.
  - `fmt` binary.
- **Integration role**: Stress/robustness check for split-only mode on oversized lines.
- **Risks**:
  - Large literal expected block is hard to maintain/read.
  - Any intentional formatting-policy change for `-s` could require large fixture updates.
- **Study notes**:
  - Validates not just success, but exact wrapping pattern over a long repetitive token stream.

## FILE: `sources/base-system/coreutils/tests/fmt/non-space.sh`

- **Purpose**: Validates that specific bytes/code points are *not* treated as breakable spaces by `fmt` under multiple locales/encodings.
- **Important symbols/configuration**:
  - `check_non_space()`: pipes `=char=` through `fmt -s -w1`, asserts output remains one line (`wc -l == 1`).
  - Locale blocks for `en_US.iso8859-1`, `en_US.UTF-8`, `ru_RU.KOI8-R`, each gated by `locale charmap`.
  - Tests NBSP-like and tricky chars (`\u00A0`, `\u2007`, `\u202F`, `\u2060`, `\u0445`, `\xA0`, `\x9A`).
- **Dependencies**:
  - `env printf`, `locale`, `sed`, `wc`.
  - Harness helpers from `tests/init.sh`.
  - `fmt` binary; system locale availability.
- **Integration role**: Cross-platform correctness guard for character classification regressions (notably past macOS behavior).
- **Risks**:
  - Locale availability differs by host; guarded checks reduce false failures but can reduce coverage.
  - Comment notes unresolved expectation (`\u2007` TODO), indicating policy may evolve.
- **Study notes**:
  - This is primarily a portability test around libc/locale `isspace` interpretation.

## FILE: `sources/base-system/coreutils/tests/fmt/width.sh`

- **Purpose**: Exercises `fmt -w` width semantics to ensure width is interpreted as max display width (excluding newline).
- **Important symbols/configuration**:
  - Two checks on identical input with `-w 8` and `-w 7`.
  - Comment documents historical bug fixed after pre-`v9.10` behavior (`\n` incorrectly counted).
  - Uses golden `exp` files and `compare`.
- **Dependencies**:
  - Harness helpers from `tests/init.sh`.
  - `fmt` binary, `printf`, here-docs.
- **Integration role**: Targeted regression coverage for width accounting logic.
- **Risks**:
  - Exact expected wraps can shift if token-width/display-width logic changes (e.g., future Unicode display policy changes), though this case uses ASCII.
- **Study notes**:
  - Compact, high-signal test for off-by-one width handling in line-break decisions.


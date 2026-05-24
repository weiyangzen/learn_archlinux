# Research: sources/base-system/coreutils/tests/nl/multiple-files.sh

Source group: `group-001205-cab75b04650e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/tests/nl/multibyte.sh`

- **Purpose**: Verifies `nl` behavior for multibyte `--section-delimiter` values, including POSIX single-character implied `:` behavior and GNU extensions for delimiters longer than 2 chars.
- **Important symbols/config**
  - `LOCALE_FR_UTF8` gate: skips test if no UTF-8 locale is available.
  - `LC_ALL="$LOCALE_FR_UTF8"`: forces multibyte-aware locale semantics.
  - `test_nl_multibyte(delim_arg, input_marker)` helper:
    - Builds input with `printf` and marker lines.
    - Runs `nl -p -ha -fa -d $(printf "$1")`.
    - Compares to expected numbering reset behavior.
  - Cases covered:
    - Single-char delimiter (`'\xc3'`, `'\uB250'`) implying trailing `:`.
    - Two-char delimiter.
    - `>2` chars (GNU extension).
    - `bad_unicode` input path.
- **Dependencies**
  - `tests/init.sh` test harness (`skip_`, `framework_failure_`, `compare`, `bad_unicode`, `Exit`).
  - `nl`, `printf`, locale availability.
- **Integration role**: Locale/multibyte regression coverage for delimiter parsing/state transitions in `nl`.
- **Risks**
  - Locale availability can reduce coverage on minimal CI images.
  - Behavior with malformed Unicode depends on locale/runtime handling, can be platform-sensitive.
- **Study notes**
  - Focus on `nl -d` parsing rules: POSIX implied `:`, GNU long delimiter extension, and interaction with `-p` (no renumbering reset suppression).

---

## FILE: `sources/base-system/coreutils/tests/nl/multiple-files.sh`

- **Purpose**: Ensures `nl` continues processing later valid files after encountering a missing file argument, while exiting non-zero.
- **Important symbols/config**
  - `returns_ 1 nl file1 missing file2 > out 2> err`: expects failure status `1`.
  - Expected stdout includes numbered lines from both existing files (`a`, `b`), proving continued processing.
  - Expected stderr uses `nl: missing: $ENOENT` for portable errno text matching.
- **Dependencies**
  - `tests/init.sh` (`returns_`, `compare`, `getlimits_`, `ENOENT`).
  - `nl` executable from `./src`.
- **Integration role**: Guards CLI argument-processing semantics and error handling continuity across multi-file input lists.
- **Risks**
  - If diagnostics format changes, stderr assertion may break (though `$ENOENT` improves portability versus hardcoded English text).
- **Study notes**
  - This is a focused regression test and overlaps with a similar block in `nl.sh`; useful for isolating failures quickly.

---

## FILE: `sources/base-system/coreutils/tests/nl/nl.sh`

- **Purpose**: Broad functional regression suite for `nl`, covering formatting modes, delimiters, overflow/underflow boundaries, GNU extensions, and multi-file processing.
- **Important symbols/config**
  - Formatting checks:
    - `-s%n` (separator), `-n ln/rn/rz` (left/right/right-zero numbering styles).
    - `cat -A` used to validate tabs/blank-line rendering.
  - Delimiter/reset behavior:
    - `-ha -fa` and optional `-p` to test reset semantics.
    - `-d ''` disables section matching (GNU extension).
    - `-d 'foo'` tests >2-char delimiter (GNU extension).
    - `-d 'x'` tests POSIX single-char-implies-`:` behavior.
  - Integer boundary checks via `getlimits_` exports:
    - `INTMAX_OFLOW`, `INTMAX_MAX`, `INTMAX_UFLOW`, `INTMAX_MIN`.
    - Verifies when overflow is reported vs deferred until output is required.
    - Negative increment behavior and failure transition point.
  - Multi-file behavior repeated here (similar to `multiple-files.sh`).
- **Dependencies**
  - `tests/init.sh` harness (`returns_`, `compare`, `framework_failure_`, limit vars, `Exit`).
  - Core tools: `nl`, `sed`, `cat`, shell redirection.
- **Integration role**: Primary end-to-end `nl` behavior contract test; catches regressions in parsing, numbering state machine, and integer arithmetic edge handling.
- **Risks**
  - Some stderr expectation is hardcoded English (`No such file or directory`) here, less locale-portable than `$ENOENT`.
  - Dense multi-topic script can make failure triage slower than split tests.
- **Study notes**
  - Read alongside `src/nl.c` option parsing and numbering logic.
  - Historical comments (`coreutils <= v8.xx`) identify prior regressions and intended compatibility guarantees.


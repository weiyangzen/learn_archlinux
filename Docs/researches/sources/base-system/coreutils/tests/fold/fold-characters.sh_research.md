# Research: sources/base-system/coreutils/tests/fold/fold-characters.sh

Source group: `group-001191-2d08d05c7b7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/fold/fold-characters.sh`
- **Purpose:** Verifies `fold --characters` counts Unicode code points (not display columns), and remains correct at buffer boundaries, with invalid Unicode/NUL input.
- **Important symbols/configuration:**
  - `LOCALE_FR_UTF8` gate; skips when UTF-8 locale unavailable.
  - `getlimits_` and `IO_BUFSIZE` for boundary test (`IO_BUFSIZE - 1` case).
  - Width-sensitive test chars: `U+B250` (2-column), `U+FF1A` (2-column).
  - `bad_unicode_with_nul`, `bad_unicode`, EOF invalid byte `\xC3`.
- **Dependencies:** `tests/init.sh` helpers (`skip_`, `compare`, `framework_failure_`, `print_ver_`, `getlimits_`), `fold`, `printf`, `wc`, `yes`, `head`, `tr`, `tail`, `seq`.
- **Integration role:** High-value regression coverage for multibyte width-vs-character semantics and stream-buffer edge handling in `fold`.
- **Risks:** Locale/display-width differences can cause skips or mismatches; relies on exact `IO_BUFSIZE` assumptions staying in sync with implementation comment.
- **Study notes:** Track how expected outputs differ between `-w` column mode and `--characters`; boundary test is key for multibyte char split/read logic.

### `sources/base-system/coreutils/tests/fold/fold-nbsp.sh`
- **Purpose:** Confirms `fold --spaces` does **not** break at Unicode non-breaking spaces.
- **Important symbols/configuration:**
  - Uses `U+2007` (FIGURE SPACE) and `U+00A0` (NO-BREAK SPACE).
  - `--spaces --width 10` with fixed expected line breaks that avoid splitting at NBSP positions.
- **Dependencies:** `tests/init.sh`, `fold`, `printf`, locale `LOCALE_FR_UTF8`.
- **Integration role:** Protects Unicode whitespace classification behavior for non-breaking classes under `--spaces`.
- **Risks:** Platform libc/locale behavior differences may alter treatment of Unicode spacing characters.
- **Study notes:** Compare against `fold-spaces.sh` to understand “breaking” vs “non-breaking” whitespace policy under same option.

### `sources/base-system/coreutils/tests/fold/fold-spaces.sh`
- **Purpose:** Tests `fold --spaces` with Unicode **breaking** spaces, but only on systems that classify them as blank.
- **Important symbols/configuration:**
  - `isblank()` probe via `uniq -f1` behavior to detect blank classification.
  - Conditional tests for `U+2002` (EN SPACE) and `U+2003` (EM SPACE).
- **Dependencies:** `tests/init.sh`, `fold`, `printf`, `uniq`, `wc`, locale `LOCALE_FR_UTF8`.
- **Integration role:** Makes test suite portable while still validating Unicode break-on-space semantics where supported.
- **Risks:** Test coverage becomes conditional; systems with narrow `isblank` definitions may skip these checks entirely.
- **Study notes:** The pre-check is a portability guard; failures here may indicate locale/libc classification differences, not necessarily `fold` logic bugs.

### `sources/base-system/coreutils/tests/fold/fold-zero-width.sh`
- **Purpose:** Validates behavior with zero-width bytes/chars and checks bounded-memory/error behavior when output device is full.
- **Important symbols/configuration:**
  - `IO_BUFSIZE_TIMES2` stress length.
  - Column mode expectation: NUL (`/dev/zero`) yields zero lines.
  - `--characters` expectation: wraps every 80 chars even when width is zero (`wc -l == bytes/80`).
  - UTF-8 zero-width char `U+200B` check (`wc -L == 0`).
  - ENOSPC diagnostic path using `/dev/full`, `ulimit -v`, `timeout`, `get_min_ulimit_v_`, and inputs `\n`, `\0`, `\303`.
- **Dependencies:** `tests/init.sh` (`getlimits_`, `get_min_ulimit_v_`, `ENOSPC`), system devices `/dev/zero` `/dev/full`, `fold`, `head`, `tr`, `yes`, `timeout`, `grep`.
- **Integration role:** Covers robustness/performance constraints plus correctness for zero-width handling in both byte/column and character modes.
- **Risks:** Device/filesystem differences (`/dev/full` missing), timeout variability, locale-sensitive behavior.
- **Study notes:** This is both a functional and resilience test; ENOSPC assertion ensures failures are diagnosed, not silently mishandled.

### `sources/base-system/coreutils/tests/fold/fold.pl`
- **Purpose:** Main Perl-driven regression matrix for `fold`, including spacing behavior, error exit semantics, byte mode, and multibyte cases.
- **Important symbols/configuration:**
  - Forces `LANGUAGE/LANG/LC_ALL='C'` for stable diagnostics; optional multibyte locale from `LOCALE_FR_UTF8`.
  - `@Tests` includes:
    - `-s` wrapping behavior (`s1`..`s4`),
    - missing file exit behavior (`enoent` expects `EXIT => 1`),
    - byte mode newline handling regressions (`bw1`, `bw2`).
  - `@mbTests` for NFC/NFD/fullwidth chars: `\xC3\xA9`, `\x65\xCC\x81`, `\xEF\xBD\x85`.
  - Duplicates tests with `LC_ALL=$mb_locale` when available; uses `triple_test`, `run_tests`.
  - Excludes `output-is-input.p` due to known pipe race.
- **Dependencies:** Coreutils Perl test harness functions (`triple_test`, `run_tests`), `fold`, locale env.
- **Integration role:** Central compatibility/regression harness combining historical bug guards and multibyte path coverage.
- **Risks:** Harness-level race noted in comments; locale availability determines multibyte coverage breadth.
- **Study notes:** Comments encode historical downstream patch regressions (I18N-related); these are intentional non-regression anchors.

### `sources/base-system/coreutils/tests/fold/multiple-files.sh`
- **Purpose:** Ensures `fold` continues processing later files after a missing-file error and returns failure status.
- **Important symbols/configuration:**
  - `returns_ 1 fold file1 missing file2` asserts non-zero exit.
  - Verifies both `stdout` (`a`, `b`) and `stderr` (`missing: No such file or directory`).
- **Dependencies:** `tests/init.sh` (`returns_`, `compare`), `fold`, shell redirection.
- **Integration role:** Confirms CLI behavior for multi-input error handling (process-all + report error).
- **Risks:** Error text matching can be locale-sensitive; test relies on harness/environment normalization.
- **Study notes:** Good reference for expected partial-success semantics: output from valid files is preserved even when one file fails.


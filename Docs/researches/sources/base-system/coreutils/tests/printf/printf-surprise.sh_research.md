# Research: sources/base-system/coreutils/tests/printf/printf-surprise.sh

Source group: `group-001212-f88e703b9c86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/printf/printf-cov.pl`
- **Purpose:** Table-driven Perl coverage test for `src/printf`, focused on conversion/escape edge cases and historical bug paths.
- **Important symbols/configuration:**  
  - `@ENV{LANGUAGE, LANG, LC_ALL} = 'C'` forces stable diagnostics.  
  - `$pow_2_31 = 2**31` drives width/precision overflow checks.  
  - `@Tests` entries use keys like `OUT`, `ERR`, `EXIT`, `*_SUBST` for normalization.
- **Dependencies:** Coreutils Perl test harness (`run_tests(...)`), plus the `printf` binary under test.
- **Integration role:** Broad functional coverage layer complementing smaller shell tests; central place for many specifier and escape behaviors.
- **Risks:** Locale/`strtol`/libc variance handled via substitution rules; message text changes can still break assertions.
- **Study notes:** Good map of intended behavior for `%d/%X/%G/%s/%c/%q`-adjacent parsing, indexed width/precision handling, Unicode escapes, and invalid-spec diagnostics.

### `sources/base-system/coreutils/tests/printf/printf-hex.sh`
- **Purpose:** Verifies `\xHHH` consumes only two hex digits (`\x7e3` => `~3`), not all following hex-like chars.
- **Important symbols/configuration:** Uses `env printf '\x7e3\n'`; compares `out` to fixed `exp`.
- **Dependencies:** `tests/init.sh` helpers (`path_prepend_`, `print_ver_`, `compare`, `Exit`).
- **Integration role:** Narrow regression guard for hex-escape tokenizer behavior.
- **Risks:** Very strict expected output; any escape-policy change will surface immediately.
- **Study notes:** Minimal, high-signal test for parser boundary semantics.

### `sources/base-system/coreutils/tests/printf/printf-indexed.sh`
- **Purpose:** Exercises `%i$` indexed argument processing, including mixing indexed and sequential argument consumption.
- **Important symbols/configuration:**  
  - `printf_check` / `printf_check_err` wrappers for stdout/stderr assertions.  
  - `getlimits_` provides `INT_MAX`, `INT_OFLOW`, `INTMAX_*`.  
  - Uses `prog='env printf'`.
- **Dependencies:** Shell harness helpers (`returns_`, `compare`, `framework_failure_`) and limit variables.
- **Integration role:** Main conformance/regression suite for positional arguments, indexed width/precision, and parsing validity.
- **Risks:** Exact diagnostic strings are asserted; parser refactors can break tests even with equivalent behavior.
- **Study notes:** Especially useful for understanding how `$` indexing interacts with flags and `*` width/precision extraction order.

### `sources/base-system/coreutils/tests/printf/printf-mb.sh`
- **Purpose:** Tests multibyte character constant handling (`'%04x'` with quoted character forms) under UTF-8 vs `C` locale.
- **Important symbols/configuration:**  
  - Guarded by `LOCALE_FR_UTF8 != none`.  
  - Mixes valid/invalid multibyte inputs and trailing-character warnings.  
  - Normalizes warning text via `sed` into `C_WARNING`.
- **Dependencies:** Locale fixture from test harness, `printf`, and standard helpers.
- **Integration role:** Locale-sensitive correctness/diagnostic coverage for character constant parsing.
- **Risks:** Locale availability and platform-specific LC behavior (explicit macOS note) can affect portability.
- **Study notes:** Demonstrates strategy for making locale-variant warnings testable by normalization.

### `sources/base-system/coreutils/tests/printf/printf-quote.sh`
- **Purpose:** Validates `%q` shell-quoting output, including empty/special/control-byte/multibyte cases.
- **Important symbols/configuration:**  
  - Baseline compares `%q` output against expected shell-escaped forms.  
  - Locale block checks UTF-8 printable vs non-printable behavior and `LC_ALL=C` byte-escaping fallback.
- **Dependencies:** `tests/init.sh`, locale fixture `LOCALE_FR_UTF8`, `env printf`.
- **Integration role:** Primary regression test for `%q` escaping contract and locale-dependent printability logic.
- **Risks:** Exact escaping format is intentionally strict; quoting policy changes are breaking by design.
- **Study notes:** Good reference for expected `%q` rendering patterns with embedded control bytes and multibyte strings.

### `sources/base-system/coreutils/tests/printf/printf-surprise.sh`
- **Purpose:** Detects low-memory `printf(3)` failure modes where libc may fail without standard stream error signaling.
- **Important symbols/configuration:**  
  - `get_min_ulimit_v_`, `ulimit -v`, FIFO (`mkfifo_or_skip_`) and background `head` consumer.  
  - Forces `MALLOC_PERTURB_=0` to avoid known allocator-related instability.  
  - Accepts multiple valid `(output bytes, diagnostic presence, exit)` tuples across libc implementations.
- **Dependencies:** Advanced harness helpers (`skip_`, `trap_sigpipe_or_skip_`), shell `ulimit`, FIFO behavior, libc specifics.
- **Integration role:** Robustness/regression test for historical ENOMEM/snprintf corner cases in formatted floating output.
- **Risks:** Environment-sensitive (ASAN, shell `ulimit`, libc quirks); can be flaky on unusual platforms.
- **Study notes:** Encodes compatibility matrix rather than a single expected path; useful for portability reasoning.

### `sources/base-system/coreutils/tests/printf/printf.sh`
- **Purpose:** Broad “basic” `printf` regression script covering escapes, options, width/precision parsing, invalid specs, and numeric/char-constant conversions.
- **Important symbols/configuration:**  
  - `getlimits_` for overflow/underflow width and precision tests.  
  - Uses `returns_ 1` for expected failures.  
  - Normalizes platform-specific numeric parse errors via `sed`.
- **Dependencies:** Core shell harness (`compare`, `returns_`, `Exit`) and `env printf`.
- **Integration role:** Foundational end-to-end behavior test with many historical bug guards (segfaults, incorrect success paths, old parsing bugs).
- **Risks:** Mixed reliance on stdout and stderr text can be sensitive to wording differences across libc/platforms.
- **Study notes:** High-value entry point for understanding legacy behavior guarantees and compatibility expectations in `printf`.


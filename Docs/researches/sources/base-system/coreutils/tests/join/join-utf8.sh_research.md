# Research: sources/base-system/coreutils/tests/join/join-utf8.sh

Source group: `group-001197-923d9c0d3736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/join/join-utf8.sh`
- **Purpose:** Locale-sensitive regression test for `join` using UTF-8 field separators, including non-ASCII and non-BMP characters, plus embedded NUL data handling.
- **Important symbols/configuration:**  
  - `LOCALE_FR_UTF8` gate: skips if French UTF-8 locale unavailable.  
  - `LC_ALL=$LOCALE_FR_UTF8`: forces multibyte collation/parsing path.  
  - Separators tested: space, `|`, `×`, `–`, `𐏐`.  
  - `tflag` logic: first iteration exercises default blank-separated mode (space case), later iterations use explicit `-t<sep>`.  
  - `join $tflag$s -a1 -a2 -eouch -o0,1.2,2.2`: validates unpaired-line output and replacement text (`ouch`).
- **Dependencies:** `tests/init.sh` harness (`skip_`, `framework_failure_`, `compare`, `Exit`), `./src/join`, locale setup from test environment.
- **Integration role:** Focused UTF-8 delimiter smoke/regression test complementing broader `join.pl`; catches parsing/output regressions in multibyte delimiter handling.
- **Risks:** Locale availability makes coverage environment-dependent; exact byte-level expectations (including `\0`) can expose platform/tool differences; shell word-splitting behavior around the space delimiter is intentional but subtle.
- **Study notes:** Good minimal template for testing delimiter-path variants by iterating separators while keeping input/output shape constant.

## `sources/base-system/coreutils/tests/join/join.pl`
- **Purpose:** Main Perl-driven regression matrix for GNU `join`, covering option semantics, formatting, ordering rules, headers, zero-termination, multibyte paths, and historical bug fixes.
- **Important symbols/configuration:**  
  - Global locale neutralization: `LANGUAGE/LANG/LC_ALL='C'` for stable diagnostics.  
  - Optional multibyte pass via `LOCALE_FR_UTF8` (`$mb_locale`), with duplicated `-mb` test cases and per-test `LC_ALL` override.  
  - `@tv`: legacy compact test vectors (name, flags, input(s), expected output, exit, optional stderr).  
  - `t_subst` + `$delim=chr 0247`: rewrites `:` for 8-bit delimiter scenarios.  
  - Conversion to `@Tests` + `triple_test(...)` adapts vectors to harness format.  
  - Known exclusion: `invalid-j-mb` explicitly filtered due expected-format mismatch.
- **Dependencies:** External Perl harness helpers (`getlimits`, `triple_test`, `run_tests`) and coreutils test framework conventions; relies on `join` binary and consistent stderr text.
- **Integration role:** Canonical behavioral contract for `join`; broad coverage of GNU extensions (`--nocheck-order`, `--header`, `-o auto`, `-z`) and regression history.
- **Risks:** Diagnostic-string assertions are brittle across wording changes; locale-sensitive sorting semantics can vary by platform; skipped `invalid-j-mb` indicates a known blind spot in MB diagnostic validation.
- **Study notes:**  
  - High-value edge groups: `chkodr-*` (sortedness policy), `header-*`, `z*` (NUL-delimited mode), and `10*` (`-o auto` field-shape behavior).  
  - If adding tests, follow existing pattern: append to `@tv`, let conversion/multibyte duplication happen automatically.


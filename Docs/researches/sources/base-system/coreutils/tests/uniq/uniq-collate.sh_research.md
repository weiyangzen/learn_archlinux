# Research: sources/base-system/coreutils/tests/uniq/uniq-collate.sh

Source group: `group-001236-2fdcbc0d1ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/uniq/uniq-collate.sh`
- **Purpose:** Shell regression test ensuring `uniq` compares raw line content correctly and does not collapse distinct lines due to locale `strcoll()` behavior (historical issue noted as fixed after coreutils 8.32 work).
- **Important symbols/config:**
  - `gen_input()` writes UTF-8 test cases under `LC_ALL=$LOCALE_FR_UTF8`.
  - Locale-specific checks run `uniq` with `LC_ALL` set to `fr`, `ko_KR.utf8`, `zh_CN.utf8`, and `en_US.utf8`.
  - Assertions use `wc -l` equality checks (`= 2`) to verify lines remain distinct.
  - Harness helpers: `. tests/init.sh`, `path_prepend_ ./src`, `print_ver_`, `Exit $fail`.
- **Dependencies:** POSIX shell, `uniq`, `printf`, `wc`, locale availability, and coreutils test harness (`tests/init.sh` variables/functions).
- **Integration role:** Focused i18n/collation regression layer for `uniq`, complementing generic option tests by validating Unicode/collation edge cases across libc/platform differences.
- **Risks:** Locale-dependent behavior can be environment-sensitive; missing locales may cause skips/failures depending on harness policy; assumptions about collation normalization differ by platform.
- **Study notes:** Useful to trace how `uniq` avoids locale-collation false-equality; especially relevant for composed/decomposed Unicode and CJK/Hangul behavior under “wrong” locale settings.

### `sources/base-system/coreutils/tests/uniq/uniq-perf.sh`
- **Purpose:** Performance regression guard for pathological `-f` values (`uniq -f 10000000000`) that historically caused extreme runtime (pre-8.10 note).
- **Important symbols/config:**
  - Generates bounded input via `seq 100 > in`.
  - Enforces runtime bound with `timeout 10 uniq -f 10000000000 in`.
  - Uses standard harness setup and `Exit $fail`.
- **Dependencies:** `seq`, `timeout`, `uniq`, shell, and `tests/init.sh`.
- **Integration role:** Non-functional safety test to prevent algorithmic blowups from large field-skip arguments.
- **Risks:** Time-based tests can be noisy on overloaded/slow CI or non-GNU `timeout` variants.
- **Study notes:** Confirms defensive complexity handling rather than output semantics.

### `sources/base-system/coreutils/tests/uniq/uniq.pl`
- **Purpose:** Main Perl functional test suite for `uniq`, covering baseline behavior, option interactions, error handling, locale/multibyte paths, and generated variant expansion.
- **Important symbols/config:**
  - `@Tests`: large declarative matrix for options (`-u/-d/-c/-D/-f/-s/-w/-i/-z`, `--group`, `--all-repeated`, obsolete syntaxes).
  - `add_z_variants($tests)`: auto-creates `-z` analogs where safe (skips tests already containing NUL or `-z`).
  - Locale controls: `LOCALE_FR`, `LOCALE_FR_UTF8`; global `LANGUAGE/LANG/LC_ALL` forced to `C` for stable messages.
  - Multibyte duplication block appends `-mb` variants with `LC_ALL=$mb_locale`.
  - Compatibility tweak: `_POSIX2_VERSION=199209` for `obs-plus*`.
  - Harness calls: `getlimits`, `triple_test`, `run_tests` (externally provided), plus `ERR_SUBST` normalization in test 145.
- **Dependencies:** Perl runtime, external coreutils Perl test harness (for helper subs), environment-provided locale vars, and `uniq` binary under test.
- **Integration role:** Central behavior contract for `uniq`; this is the broad regression net that most semantic changes must satisfy.
- **Risks:** High sensitivity to exact stderr text and quoting; locale-dependent branches can vary by platform/libc; generated test multiplication increases maintenance/debug complexity.
- **Study notes:** Read in phases: base cases, option families, invalid-usage diagnostics, locale/multibyte augmentation, then variant generators (`add_z_variants` + `triple_test`) to understand final test volume and coverage.


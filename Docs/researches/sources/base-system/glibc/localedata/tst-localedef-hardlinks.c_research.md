# Research: sources/base-system/glibc/localedata/tst-localedef-hardlinks.c

Source group: `group-002371-15d956601ed9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/tst-locale-loadlocale.c`
- **Purpose:** Regression test for Bug 14247: repeated `newlocale` failures must still set `errno`.
- **Important symbols/config:** `xsetlocale (LC_ALL, "en_US.UTF-8")`; repeated `newlocale` calls for `"invalidlocale.utf8"` and `"en_US.utf99"`; `TEST_VERIFY`.
- **Dependencies:** glibc locale APIs plus test support (`support/check.h`, `support/support.h`, `support/test-driver.c`).
- **Integration role:** Guards locale-loading error paths and fallback normalization behavior.
- **Risks/study notes:** Assumes test host lacks `invalidlocale` and has `en_US.UTF-8`; relies on specific fallback behavior for codeset mismatch.

### `sources/base-system/glibc/localedata/tst-locale.sh`
- **Purpose:** Builds several test locales with `localedef` and validates non-fatal exit behavior.
- **Important symbols/config:** `test_locale` helper; treats `localedef` return `0/1` as acceptable, `>1` as failure; `I18NPATH=.`.
- **Dependencies:** Shell harness env wrappers (`localedef_before_env`, `run_program_env`, `localedef_after_env`) and localedata test files.
- **Integration role:** Prepares locale artifacts used by other localedata tests.
- **Risks/study notes:** Intentionally tolerates warnings from incomplete test locales; assumes specific localedef exit-code semantics.

### `sources/base-system/glibc/localedata/tst-localedef-hardlinks.c`
- **Purpose:** Verifies `localedef --no-hard-links` disables hardlink dedup in installed locale categories.
- **Important symbols/config:** `struct test_data step[4]`; `run_localedef` via `execv`; `check_link` checks `st_nlink` on `LC_CTYPE`.
- **Dependencies:** glibc support subprocess/container facilities, filesystem link semantics, writable default locale install dir.
- **Integration role:** Confirms optimization path (hardlink reuse) and opt-out behavior across repeated installs.
- **Risks/study notes:** Test is container-oriented and privilege-sensitive; one step passes `TEST1DIR` while checking `TEST2DIR` output, worth extra scrutiny.

### `sources/base-system/glibc/localedata/tst-mbswcs1.c`
- **Purpose:** Tests restart/state behavior of `mbrtowc` across partial UTF-8 input.
- **Important symbols/config:** `show` macro checks return value and produced `wchar_t`; byte buffer encodes `%`, `€`, `λ`; locale `de_DE.UTF-8`.
- **Dependencies:** `setlocale`, `mbrtowc`, `mbstate_t`, `test-skeleton`.
- **Integration role:** Validates incremental decoding semantics (`-2` incomplete, `-1` invalid, successful continuation).
- **Risks/study notes:** Locale availability required; assumes specific `wchar_t` codepoint values.

### `sources/base-system/glibc/localedata/tst-mbswcs2.c`
- **Purpose:** Restart behavior test for `mbsnrtowcs`.
- **Important symbols/config:** Tracks `src` pointer advancement, count-limited conversion, and partial multibyte completion.
- **Dependencies:** `mbsnrtowcs`, locale setup, `mbstate_t`.
- **Integration role:** Covers bounded-source conversion with resumable state.
- **Risks/study notes:** Single-character destination exercises edge semantics; locale dependency same as other UTF-8 tests.

### `sources/base-system/glibc/localedata/tst-mbswcs3.c`
- **Purpose:** Restart behavior test for `wcsrtombs`.
- **Important symbols/config:** Converts wide sequence `%`, `€`, `λ` into UTF-8 in chunks; verifies `src`/`dst` movement and final byte buffer.
- **Dependencies:** `wcsrtombs`, `memcmp`, UTF-8 locale.
- **Integration role:** Validates incremental wide-to-multibyte encoding.
- **Risks/study notes:** Sensitive to exact conversion byte sequence and buffer accounting.

### `sources/base-system/glibc/localedata/tst-mbswcs4.c`
- **Purpose:** Restart behavior test for `mbsrtowcs`.
- **Important symbols/config:** Sequential one-wide-char conversions from UTF-8 buffer; pointer progression checks via `show`.
- **Dependencies:** `mbsrtowcs`, locale/mbstate APIs.
- **Integration role:** Basic resumable multibyte-to-wide conversion coverage.
- **Risks/study notes:** Assumes deterministic Unicode decoding and available locale.

### `sources/base-system/glibc/localedata/tst-mbswcs5.c`
- **Purpose:** Restart behavior test for `wcrtomb`.
- **Important symbols/config:** Converts wide chars one by one (including terminal `L'\0'`), checks produced byte stream and pointer increments.
- **Dependencies:** `wcrtomb`, `mbstate_t`, `memcmp`.
- **Integration role:** Ensures per-character encoding and state handling are stable.
- **Risks/study notes:** Exact output bytes and NUL emission are strict expectations.

### `sources/base-system/glibc/localedata/tst-mbswcs6.c`
- **Purpose:** Verifies `wcrtomb` rejects invalid wide input with `EILSEQ`.
- **Important symbols/config:** `do_test(loc)` sets locale, calls `wcrtomb(buf, (wchar_t)-15l, ...)`, expects `n == (size_t)-1` and `errno == EILSEQ`.
- **Dependencies:** Multiple locale availability (`C`, `de_DE`, `ja_JP`, etc.), `errno`.
- **Integration role:** Negative-path validation across several encodings.
- **Risks/study notes:** Locale installation differences can cause setup failures; one locale test is commented out, indicating historical instability.

### `sources/base-system/glibc/localedata/tst-numeric.c`
- **Purpose:** Command-line test for `LC_NUMERIC` behavior in `snprintf`.
- **Important symbols/config:** Parses numeric input before `setlocale` (`strtod` is locale-sensitive), then formats and compares expected string.
- **Dependencies:** `setlocale`, `snprintf`, `strcmp`, shell driver arguments.
- **Integration role:** Core executable used by numeric data-driven script.
- **Risks/study notes:** No explicit `argc` validation; depends on exact formatting rules.

### `sources/base-system/glibc/localedata/tst-numeric.data`
- **Purpose:** Data table for numeric-format tests.
- **Important symbols/config:** TAB-separated fields: locale, format, value, expected output; includes C locale and `nn_NO.ISO-8859-1` decimal-comma cases.
- **Dependencies:** Consumed by `tst-numeric.sh`/`tst-numeric`.
- **Integration role:** Defines expected observable behavior separate from code.
- **Risks/study notes:** Locale availability and whitespace-sensitive expected fields matter.

### `sources/base-system/glibc/localedata/tst-numeric.sh`
- **Purpose:** Runs `tst-numeric` against each line in data file.
- **Important symbols/config:** `IFS` set to TAB; ignores comment lines; propagates failing exit code.
- **Dependencies:** test binary path via `common_objpfx`, `test_program_prefix`, and input data file.
- **Integration role:** Batch executor for LC_NUMERIC regression matrix.
- **Risks/study notes:** Shell parsing is format-sensitive; failures can come from missing locales, not just libc behavior.

### `sources/base-system/glibc/localedata/tst-rpmatch.c`
- **Purpose:** Minimal checker for `rpmatch` return values under a locale.
- **Important symbols/config:** `setlocale(LC_ALL, argv[1])`; compares `rpmatch(argv[2])` to expected `atol(argv[3])`.
- **Dependencies:** `rpmatch`, locale database, shell driver.
- **Integration role:** Worker binary for scripted yes/no parsing tests.
- **Risks/study notes:** Lacks argument and `setlocale` error handling; calls `rpmatch` twice on failure path.

### `sources/base-system/glibc/localedata/tst-rpmatch.sh`
- **Purpose:** Executes a table of `rpmatch` cases across C and German locales.
- **Important symbols/config:** Inline here-doc with `&`-separated fields; expects `1/0/-1` for yes/no/invalid.
- **Dependencies:** `tst-rpmatch` binary and locale data.
- **Integration role:** Regression coverage for locale-driven yes/no expressions.
- **Risks/study notes:** Exits on first failing case; strongly dependent on locale phrase definitions.

### `sources/base-system/glibc/localedata/tst-scanf-width-digit.c`
- **Purpose:** Regression for `scanf` width handling when a locale digit is multibyte.
- **Important symbols/config:** Locale `fa_IR.UTF-8`; `%I3lf%n` on input `P1 P2`; verifies parsed `1.0`, consumed bytes `2`, and leftover bytes of second digit.
- **Dependencies:** `xfmemopen`, `fscanf`, glibc `%I` numeric extension, support macros.
- **Integration role:** Guards parser boundary behavior around incomplete multibyte digits.
- **Risks/study notes:** Locale-specific byte sequences are hard-coded.

### `sources/base-system/glibc/localedata/tst-scanf-width-point.c`
- **Purpose:** Regression for `scanf` width handling when decimal point is multibyte.
- **Important symbols/config:** Locale `ps_AF.UTF-8`; `%2lf%n` on `"1" + PD`; expects only `'1'` consumed.
- **Dependencies:** `xfmemopen`, locale decimal-point data.
- **Integration role:** Ensures scanner does not over-consume partial multibyte decimal separator.
- **Risks/study notes:** Depends on exact encoding of locale decimal point.

### `sources/base-system/glibc/localedata/tst-setlocale.c`
- **Purpose:** Checks `setlocale(..., NULL)` returned string remains valid after caller-side buffer reuse.
- **Important symbols/config:** Sets `LC_NUMERIC` to `de_DE.UTF-8`, stores returned pointer, overwrites local buffer, rechecks value.
- **Dependencies:** `setlocale`, `strcmp`.
- **Integration role:** Small regression around locale name storage/aliasing behavior.
- **Risks/study notes:** Assumes returned pointer representation remains stable and comparable.

### `sources/base-system/glibc/localedata/tst-setlocale2.c`
- **Purpose:** Validates locale-sensitive uppercase mapping (`towupper` and `toupper`) for German and Turkish.
- **Important symbols/config:** German `ä->Ä`, ASCII `i->I`; Turkish `towupper('i')->U+0130`, `toupper('i')->0xDD` in ISO-8859-9.
- **Dependencies:** `setlocale`, `towupper`, `toupper`.
- **Integration role:** Confirms both wide and single-byte case mappings follow locale rules.
- **Risks/study notes:** `toupper` expectations are encoding-specific; locale availability required.

### `sources/base-system/glibc/localedata/tst-setlocale3.c`
- **Purpose:** Regression for invalid environment locale strings and non-mutating failure behavior.
- **Important symbols/config:** Helpers `setlocale_copy`, `setlocale_fail`, `setlocale_success`, `setlocale_ignore`; tests path-like injections, huge strings, and `LC_ALL` ignore behavior.
- **Dependencies:** environment APIs (`setenv`, `unsetenv`), `setlocale`, dynamic allocation.
- **Integration role:** Hardens locale resolution/security semantics and state consistency.
- **Risks/study notes:** Uses large allocations (up to 64 MiB) and requires multiple real locales (`de_DE`, `fr_FR`, `en_US`).

### `sources/base-system/glibc/localedata/tst-sscanf.c`
- **Purpose:** Tests `sscanf` parsing of Persian digits, separators, sign, and exponent.
- **Important symbols/config:** Locale `fa_IR.UTF-8`; `%If`, `%I'f`, `%Ie` formats with hard-coded UTF-8 digit bytes.
- **Dependencies:** glibc `%I` scanf extension and locale numeric symbols.
- **Integration role:** Confirms localized numeric input parsing.
- **Risks/study notes:** Uses exact float equality comparisons; usually okay for chosen literals but still precision-sensitive.

### `sources/base-system/glibc/localedata/tst-strfmon1.c`
- **Purpose:** Validates `strfmon` output format for several locales.
- **Important symbols/config:** Test vector table with expected strings; format `"|%n|%!n|"` on `-12.34`.
- **Dependencies:** `setlocale`, `strfmon`, locale monetary definitions.
- **Integration role:** Regression for currency symbol placement, spacing, and decimal separators.
- **Risks/study notes:** Exact-string assertions are sensitive to locale-data updates.

### `sources/base-system/glibc/localedata/tst-trans.c`
- **Purpose:** Tests user-defined transliteration/transform class and localized output digits.
- **Important symbols/config:** `wctrans("test")`, `towctrans` mappings (`A->B`, `B->C`), `%Id` output expected as `"bcdefghija"` in wide and narrow formatting.
- **Dependencies:** custom locale data loaded externally, `wctrans`/`towctrans`, `swprintf`/`snprintf`.
- **Integration role:** End-to-end check of locale-provided transform tables and alternate digit output.
- **Risks/study notes:** Fails early if test locale data not installed/generated.

### `sources/base-system/glibc/localedata/tst-trans.sh`
- **Purpose:** Generates custom locale `tt_TT` then runs `tst-trans`.
- **Important symbols/config:** `localedef --quiet -i tests/trans.def -f charmaps/ISO-8859-1`; runs test under `LC_ALL=tt_TT`; writes output file.
- **Dependencies:** localedef binary, test env wrappers, local test input files.
- **Integration role:** Setup/driver glue for transform test.
- **Risks/study notes:** Environment wrapper arguments must be correct; relies on generated locale pathing.

### `sources/base-system/glibc/localedata/tst-wctype.c`
- **Purpose:** Tests custom Japanese `wctype` classes (`jhira`, `jkata`, `jdigit`, `jspace`, `jkanji`) using stdin lines.
- **Important symbols/config:** Repeated `wctype` lookup + `iswctype` loop; expects bytes `<0xff` to be non-members and `>0xff` to be members for each prepared line.
- **Dependencies:** wide I/O (`fgetws`, `wprintf`), locale-specific class definitions.
- **Integration role:** Verifies custom character class tables from locale data.
- **Risks/study notes:** Logic is tightly coupled to curated input encoding/content, not a generic classifier test.

### `sources/base-system/glibc/localedata/tst-wctype.input`
- **Purpose:** Input corpus consumed by `tst-wctype` (one line per tested class).
- **Important symbols/config:** Contains multibyte non-ASCII sequences plus ASCII letters/digits/space samples.
- **Dependencies:** Must be interpreted in matching locale/encoding for meaningful results.
- **Integration role:** Data fixture driving expected `iswctype` outcomes.
- **Risks/study notes:** If file encoding or locale mismatches, test can fail deceptively.

### `sources/base-system/glibc/localedata/tst-xlocale1.c`
- **Purpose:** Exercises `strcasecmp_l` with an explicit locale object independent of global locale changes.
- **Important symbols/config:** `locale_t loc = newlocale (1 << LC_ALL, "C", NULL)`; table-driven expectations across several process locales.
- **Dependencies:** xlocale APIs (`newlocale`, `strcasecmp_l`), locale availability.
- **Integration role:** Confirms `_l` APIs honor the passed locale rather than current global locale.
- **Risks/study notes:** Uses bitmask form for category selection; portable within glibc tests, less so elsewhere.

### `sources/base-system/glibc/localedata/tst-xlocale2.c`
- **Purpose:** Tests `_l` ctype predicates and locale duplication lifecycle.
- **Important symbols/config:** `newlocale` -> `do_test` -> `duplocale` -> `freelocale`; compares `isdigit_l/isalpha_l/isxdigit_l` against expected bitstrings.
- **Dependencies:** xlocale and ctype-locale APIs.
- **Integration role:** Validates consistent behavior across original and duplicated locale objects.
- **Risks/study notes:** Expected tables are byte-sequence-specific to `de_DE.ISO-8859-1`.

### `sources/base-system/glibc/localedata/tt_RU.UTF-8.in`
- **Purpose:** Locale collation test data for Tatar (`tt_RU`) UTF-8.
- **Important symbols/config:** Ordered tokens covering Latin, Cyrillic, digraph-like sequences, case variants, and punctuation.
- **Dependencies:** Typically consumed by collation test tooling (e.g., `xfrm-test` pipeline).
- **Integration role:** Serves as expected-order corpus for locale collation/transformation validation.
- **Risks/study notes:** Sensitive to exact collation rule definitions and normalization handling.

### `sources/base-system/glibc/localedata/tt_RU.UTF-8@iqtelif.in`
- **Purpose:** Collation corpus for Tatar `@iqtelif` variant.
- **Important symbols/config:** Latinized forms with digraph sequences (`cz`, `gz`, `ız`, etc.) and case variants.
- **Dependencies:** Locale variant collation implementation.
- **Integration role:** Distinguishes variant-specific sort behavior from base `tt_RU.UTF-8`.
- **Risks/study notes:** Ambiguous transliteration spellings can expose normalization/aliasing issues.

### `sources/base-system/glibc/localedata/ug_CN.UTF-8.in`
- **Purpose:** Uyghur (`ug_CN`) UTF-8 ordered character list for collation tests.
- **Important symbols/config:** Arabic-script letters in expected sequence.
- **Dependencies:** Uyghur locale collation tables.
- **Integration role:** Minimal corpus for verifying locale-specific ordering.
- **Risks/study notes:** Small dataset gives limited edge-case coverage.

### `sources/base-system/glibc/localedata/uk_UA.UTF-8.in`
- **Purpose:** Ukrainian collation input corpus.
- **Important symbols/config:** Mix of case pairs, apostrophe variants (`'`, `’`, `ʼ`), hyphenated words, historical/extended letters, and Latin token.
- **Dependencies:** `uk_UA.UTF-8` collation definitions.
- **Integration role:** Broad lexical-order regression surface for Ukrainian rules.
- **Risks/study notes:** Apostrophe normalization and special-letter ordering are common failure points.

### `sources/base-system/glibc/localedata/uz_UZ.UTF-8.in`
- **Purpose:** Uzbek (`uz_UZ`) collation corpus emphasizing digraphs and apostrophe forms.
- **Important symbols/config:** `oʻ/o''`, `gʻ/g''`, `sh/ch` mixed-case variants.
- **Dependencies:** Uzbek locale collation and apostrophe equivalence rules.
- **Integration role:** Verifies multi-character letter ordering treatment.
- **Risks/study notes:** Input-method differences in apostrophe characters can cause mismatches.

### `sources/base-system/glibc/localedata/vi_VN.UTF-8.in`
- **Purpose:** Vietnamese collation corpus including tone/diacritic characters.
- **Important symbols/config:** Standalone combining marks, precomposed vowels, dotted `đ`, and z-suffixed probes.
- **Dependencies:** Vietnamese locale collation/normalization behavior.
- **Integration role:** Tests ordering across accented letters and combining forms.
- **Risks/study notes:** NFC/NFD normalization differences are a key risk.

### `sources/base-system/glibc/localedata/xfrm-test.c`
- **Purpose:** Generic collation verifier using `strxfrm` keys and sort-by-transformed-string.
- **Important symbols/config:** `struct lines {xfrm,line}`; optional `-nocache`; `SMALL_STR_SIZE` workaround to exercise non-small-string path; delimiter trim at `:(;`.
- **Dependencies:** locale collation (`setlocale`, `strxfrm`), dynamic arrays, `qsort`, RNG (`random/srandom`).
- **Integration role:** Core engine likely reused with locale `.in` corpora to validate transformation-based ordering.
- **Risks/study notes:** Prints “collate wrong” during shuffle sanity check but does not fail exit status on that condition; memory use scales with input size.

### `sources/base-system/glibc/localedata/yi_US.UTF-8.in`
- **Purpose:** Yiddish (`yi_US`) collation corpus.
- **Important symbols/config:** Hebrew punctuation (`׳`, `״`), ASCII quote variants, ligature-like sequences, final-form letters.
- **Dependencies:** Yiddish locale collation tables.
- **Integration role:** Data fixture for script-specific sorting behavior.
- **Risks/study notes:** Visually similar quote marks can hide encoding-level differences.

### `sources/base-system/glibc/localedata/yo_NG.UTF-8.in`
- **Purpose:** Yoruba (`yo_NG`) collation corpus.
- **Important symbols/config:** Dotted letters in composed/decomposed forms and digraph `gb` with case variants.
- **Dependencies:** Yoruba locale collation and normalization handling.
- **Integration role:** Verifies ordering equivalence and digraph placement.
- **Risks/study notes:** Composed vs decomposed diacritic handling is the primary fragility.


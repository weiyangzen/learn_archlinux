# Research: sources/base-system/glibc/localedata/tests-mbwc/dat_mbsrtowcs.c

Source group: `group-002398-788db9ff6555`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_isw-funcs.h`
- Purpose/role: Shared macro/data scaffold for all `isw*` classification test tables.
- Key symbols/config/deps: `TST_ISW_LOC`, `TST_ISW_REC`, `ret_flg` convention (`0` means “expect non-zero true”); depends on `<wctype.h>`, `tst_types.h`, `tgn_locdef.h`.
- Risks/study notes: Easy to misread `ret_flg`; true cases are sign-checked, not equality-checked.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswalnum.c`
- Purpose/role: Locale-specific test vectors for `iswalnum`.
- Key symbols/config/deps: Defines `tst_iswalnum_loc` via `TST_ISW_LOC`; covers `de`, `de_UTF8`, `enUS`, `eucJP`, sentinel `end`.
- Risks/study notes: Boundary-heavy tables; behavior differs by locale/encoding and includes non-JIS/extended points.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswalpha.c`
- Purpose/role: Test data for `iswalpha`.
- Key symbols/config/deps: `de`, `enUS`, `eucJP` records with expected true/false via `ret_flg`.
- Risks/study notes: Similar to `iswalnum` but no `de_UTF8` table here; compare intended alpha semantics per locale.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswcntrl.c`
- Purpose/role: Test data for `iswcntrl`.
- Key symbols/config/deps: Validates control ranges in Latin-1, ASCII, EUC-JP.
- Risks/study notes: Includes `0x0080` expectations in `enUS` (ASCII assumptions), potential libc/version variation.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswctype.c`
- Purpose/role: Cross-class test matrix for `iswctype(wc, class)`.
- Key symbols/config/deps: Large `TST_ISWCTYPE` table over classes (`alnum`, `alpha`, `jspace`, `jkata`, etc.) and locales.
- Risks/study notes: Contains invalid-class checks (`xxxxxx`), non-JIS annotations, and special Japanese classes; high regression sensitivity.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswdigit.c`
- Purpose/role: Test vectors for `iswdigit`.
- Key symbols/config/deps: Locale tables for `de`, `enUS`, `eucJP`.
- Risks/study notes: EUC-JP table intentionally marks many code points non-digit; watch for libc classification changes.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswgraph.c`
- Purpose/role: Test vectors for `iswgraph`.
- Key symbols/config/deps: Verifies printable-non-space semantics across locales.
- Risks/study notes: Non-JIS comments and wide-range coverage make this useful for locale data drift checks.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswlower.c`
- Purpose/role: Test vectors for `iswlower`.
- Key symbols/config/deps: Latin and Japanese full/half-width cases.
- Risks/study notes: EUC-JP lower/upper semantics are intentionally narrow; may differ from modern Unicode expectations.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswprint.c`
- Purpose/role: Test vectors for `iswprint`.
- Key symbols/config/deps: Includes `NO_WAIVER` conditional test path.
- Risks/study notes: Waiver-gated cases indicate known uncertainty/portability gaps.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswpunct.c`
- Purpose/role: Test vectors for `iswpunct`.
- Key symbols/config/deps: Locale tables with punctuation/letter boundaries.
- Risks/study notes: EUC-JP punct classification includes CJK punctuation and excludes kana/kanji.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswspace.c`
- Purpose/role: Test vectors for `iswspace`.
- Key symbols/config/deps: ASCII whitespace boundaries and ideographic space in EUC-JP.
- Risks/study notes: `NBSP` behavior (`0x00A0`) is locale-sensitive and historically inconsistent across libc revisions.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswupper.c`
- Purpose/role: Test vectors for `iswupper`.
- Key symbols/config/deps: Uppercase checks in Latin and full-width forms.
- Risks/study notes: EUC-JP table only validates selected full-width Latin points.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_iswxdigit.c`
- Purpose/role: Test vectors for `iswxdigit`.
- Key symbols/config/deps: ASCII hex boundaries plus locale-specific non-hex checks.
- Risks/study notes: EUC-JP expectations are strict ASCII-like for hex class.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_mblen.c`
- Purpose/role: Data for `mblen` behavior, including null-pointer state checks.
- Key symbols/config/deps: Uses `s_flg`, `USE_MBCURMAX`, errno expectations (`EILSEQ` in EUC-JP).
- Risks/study notes: State-dependency logic is custom and easy to misuse if `ret_flg` is set wrong.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_mbrlen.c`
- Purpose/role: Sequence-based `mbrlen` tests with state object control.
- Key symbols/config/deps: Per-record multi-step sequences (`s_flg`, `t_flg`, `t_init`).
- Risks/study notes: Exercises incomplete sequence (`-2`) and state carry-over; subtle ISO C semantics noted inline.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_mbrtowc.c`
- Purpose/role: Sequence tests for `mbrtowc`.
- Key symbols/config/deps: Uses per-step flags for output pointer/string/state and expected decoded `wc`.
- Risks/study notes: `#if 0` disables enUS/eucJP blocks with explicit “don’t make sense” comment.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_mbsrtowcs.c`
- Purpose/role: Data for restartable multibyte-to-wide-string conversion.
- Key symbols/config/deps: Multi-sequence records with expected output buffers.
- Risks/study notes: Tests partial conversion lengths and null-source behavior; state init flags matter.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_mbstowcs.c`
- Purpose/role: Data for `mbstowcs`.
- Key symbols/config/deps: `w_flg`/`s_flg` control null destination/source cases.
- Risks/study notes: EUC-JP includes truncation and conversion count edge cases.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_mbtowc.c`
- Purpose/role: Data for legacy `mbtowc`.
- Key symbols/config/deps: Includes explicit state-dependency test pattern with null `s`.
- Risks/study notes: Legacy API semantics and internal state reset behavior are platform-fragile.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_strcoll.c`
- Purpose/role: Locale collation comparisons for `strcoll`.
- Key symbols/config/deps: `ret_flg=0` for sign-only checks; assumptions about `en_US` collation called out.
- Risks/study notes: Waiver blocks and comments highlight uncertainty for out-of-range bytes.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_strfmon.c`
- Purpose/role: Rich format matrix for monetary formatting (`strfmon`).
- Key symbols/config/deps: Tests width, fill, grouping, sign, precision, buffer overflow (`E2BIG`) per locale.
- Risks/study notes: Highly locale-definition-dependent; brittle if locale monetary metadata changes.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_strxfrm.c`
- Purpose/role: Input cases for `strxfrm`, tied to collation consistency.
- Key symbols/config/deps: Buffers `n1/n2` represent storage sizes including null.
- Risks/study notes: Explicit dependency on `strcoll` correctness; result interpretation is indirect.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_swscanf.c`
- Purpose/role: Wide scanf parsing scenarios (`swscanf`), including `%ls/%lc` and positional args.
- Key symbols/config/deps: Encoded wide-input arrays, expected parsed scalars/strings.
- Risks/study notes: Locale decimal separators and legacy `%C/%S` usage can vary by implementation.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_tow-funcs.h`
- Purpose/role: Shared macro scaffold for `tow*` transform test data.
- Key symbols/config/deps: `TST_TOW_LOC`, `TST_TOW_REC`; includes `tst_types.h`, `tgn_locdef.h`.
- Risks/study notes: Minimal guardrails; comment notes insufficient data coverage.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_towctrans.c`
- Purpose/role: Test vectors for `towctrans`.
- Key symbols/config/deps: Valid/invalid transform names (`tolower`, `toupper`, custom Japanese transforms).
- Risks/study notes: Invalid class handling deliberately bypasses normal `wctrans()` path in harness logic.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_towlower.c`
- Purpose/role: Data for `towlower`.
- Key symbols/config/deps: Uses shared `TST_TOW_*` macros; includes `WEOF` behavior.
- Risks/study notes: EUC-JP focuses on full-width Latin mapping only.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_towupper.c`
- Purpose/role: Data for `towupper`.
- Key symbols/config/deps: Mirrors `towlower` structure.
- Risks/study notes: Locale-dependent mapping scope is intentionally narrow.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcrtomb.c`
- Purpose/role: Data for `wcrtomb`.
- Key symbols/config/deps: Checks normal conversion, illegal wide chars (`EILSEQ`), and `s==NULL` state reset-like paths.
- Risks/study notes: Prototype comment has typo, but table semantics are clear.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcscat.c`
- Purpose/role: Data for `wcscat`.
- Key symbols/config/deps: Locale-duplicated test cases with mixed character ranges.
- Risks/study notes: Function is locale-insensitive; duplication mostly regression broadening, not semantic coverage.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcschr.c`
- Purpose/role: Data for `wcschr`.
- Key symbols/config/deps: Checks found/not-found and search for terminating null.
- Risks/study notes: Locale duplication not strictly needed; pointer-result checks rely on harness convention.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcscmp.c`
- Purpose/role: Data for `wcscmp`.
- Key symbols/config/deps: Equality/order/prefix cases.
- Risks/study notes: Locale-insensitive, repeated for consistency only.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcscoll.c`
- Purpose/role: Locale-sensitive collation data for `wcscoll`.
- Key symbols/config/deps: Uses `cmp_flg` for sign checking when exact value unknown.
- Risks/study notes: Header documents historical crash concerns for old glibc + ja_JP.EUC; includes out-of-range caution.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcscpy.c`
- Purpose/role: Data for `wcscpy`.
- Key symbols/config/deps: Simple copy and early-null source cases.
- Risks/study notes: Locale repetition; no overlap/UB stress tests.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcscspn.c`
- Purpose/role: Data for `wcscspn`.
- Key symbols/config/deps: Reject-set position checks, null handling.
- Risks/study notes: Good boundary coverage; locale duplication again mostly redundant.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcslen.c`
- Purpose/role: Data for `wcslen`.
- Key symbols/config/deps: Minimal non-empty/empty cases.
- Risks/study notes: Very shallow; doesn’t test large strings or invalid memory scenarios.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcsncat.c`
- Purpose/role: Data for `wcsncat`.
- Key symbols/config/deps: Tests `n` truncation, zero-length append, empty source/destination.
- Risks/study notes: No overlap/overflow checks; assumes destination capacity.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcsncmp.c`
- Purpose/role: Data for `wcsncmp`.
- Key symbols/config/deps: Tests equality under prefix length, zero-length compare, differing tails.
- Risks/study notes: Solid comparison-edge coverage; locale-insensitive duplication.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcsncpy.c`
- Purpose/role: Data for `wcsncpy`.
- Key symbols/config/deps: Verifies padding/truncation against sentinel-initialized destination (`0x9999`).
- Risks/study notes: Depends on harness’s fixed destination prefill contract.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcspbrk.c`
- Purpose/role: Data for `wcspbrk`.
- Key symbols/config/deps: First-match and null/no-match cases.
- Risks/study notes: Locale-insensitive; expected matched code point carried in extra field.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcsrtombs.c`
- Purpose/role: Restartable wide-to-multibyte conversion data.
- Key symbols/config/deps: Tests bounded output, null destination, invalid sequence, explicit state usage.
- Risks/study notes: Includes `size_t -1` error expectations; high sensitivity to encoding tables.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcsspn.c`
- Purpose/role: Data for `wcsspn`.
- Key symbols/config/deps: Prefix-accept set coverage with mixed set orders.
- Risks/study notes: Locale duplication; good null and full-match cases.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcsstr.c`
- Purpose/role: Data for `wcsstr`.
- Key symbols/config/deps: Substring hit/miss and empty-needle behavior.
- Risks/study notes: Repeated across locales though locale-insensitive.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcstod.c`
- Purpose/role: Data for `wcstod`.
- Key symbols/config/deps: Locale decimal separator differences (`de` comma vs `enUS` dot), end-pointer char checks.
- Risks/study notes: Sparse coverage; no overflow/underflow/NaN/INF paths.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcstok.c`
- Purpose/role: Data for `wcstok` tokenization across successive calls.
- Key symbols/config/deps: Multi-sequence records with initial/non-initial `ws` flag.
- Risks/study notes: Locale-insensitive; limited delimiter complexity.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcstombs.c`
- Purpose/role: Data for `wcstombs`.
- Key symbols/config/deps: Mirrors `wcsrtombs` style for truncation, null destination, invalid chars.
- Risks/study notes: ASCII locale includes explicit invalid wide char checks; behavior can vary with locale definitions.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcswidth.c`
- Purpose/role: Data for string display width (`wcswidth`).
- Key symbols/config/deps: Tests control chars, ASCII, locale-specific wide chars, `NO_WAIVER` branch.
- Risks/study notes: Width semantics are locale/implementation dependent; includes known disputed cases.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcsxfrm.c`
- Purpose/role: Data for `wcsxfrm`.
- Key symbols/config/deps: Short comparisons tied to `wcscoll`; optional waiver cases.
- Risks/study notes: Very limited dataset; comments explicitly request more data.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wctob.c`
- Purpose/role: Data for `wctob`.
- Key symbols/config/deps: Checks representable single-byte mappings and `EOF` fallback.
- Risks/study notes: `enUS` assumes strict ASCII validity; comments note potentially invalid assumptions.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wctomb.c`
- Purpose/role: Data for legacy `wctomb`.
- Key symbols/config/deps: Includes normal/error and state-dependency (`s_flg=0`) cases.
- Risks/study notes: Legacy stateful API semantics; EUC-JP `jisx0212` expectation is particularly implementation-sensitive.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wctrans.c`
- Purpose/role: Data for `wctrans` descriptor lookup.
- Key symbols/config/deps: Valid/invalid transform names per locale, incl. `tojhira`/`tojkata` in EUC-JP.
- Risks/study notes: `ret_flg` usage is critical since non-zero descriptors are opaque handles.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wctype.c`
- Purpose/role: Data for `wctype` descriptor lookup.
- Key symbols/config/deps: Standard classes plus Japanese-specific classes (`jspace`, `jhira`, `jkata`, `jkanji`, `jdigit`).
- Risks/study notes: Some class names are intentionally invalid to assert failure behavior.

### `sources/base-system/glibc/localedata/tests-mbwc/dat_wcwidth.c`
- Purpose/role: Data for single-char display width (`wcwidth`).
- Key symbols/config/deps: Tests null, control, ASCII, non-ASCII, and EUC-JP width-2 behavior.
- Risks/study notes: Uses `EOF` as expected value for an `int` width path in one case; interpretation is harness-specific.

### `sources/base-system/glibc/localedata/tests-mbwc/tgn_funcdef.h`
- Purpose/role: Central registry mapping test IDs, string names, and function prototypes.
- Key symbols/config/deps: `T*` numeric IDs, `S_*` names, `extern tst_*` declarations.
- Risks/study notes: Any mismatch between IDs/names/prototypes and actual files breaks dispatch/reporting consistency.

### `sources/base-system/glibc/localedata/tests-mbwc/tgn_locdef.h`
- Purpose/role: Locale constants used across all tables and harness loops.
- Key symbols/config/deps: `TST_LOC_C`, `TST_LOC_de`, `TST_LOC_enUS`, `TST_LOC_eucJP`, `TST_LOC_de_UTF8`, `TST_LOC_end`.
- Risks/study notes: Test run requires these locales installed; missing locale produces skip path.

### `sources/base-system/glibc/localedata/tests-mbwc/tsp_common.c`
- Purpose/role: Shared test main/driver and result line formatter.
- Key symbols/config/deps: `TST_FUNCTION_CALL` macro dispatch, `main(argc)` debug flag, `result()` output schema.
- Integration: Included directly by each `tst_*.c` to create per-function executables.
- Risks/study notes: Include-based composition (not linked object reuse) can hide compile-time coupling issues.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_funcs.h`
- Purpose/role: Core harness macro library and generic loops/check patterns.
- Key symbols/config/deps: `TST_DECL_VARS`, `TST_DO_TEST/REC/SEQ`, `TST_IF_RETURN`, `TST_FUNC_ISW`, `TST_FUNC_TOW`.
- Integration: Shared by many concrete `tst_*` implementations to reduce boilerplate.
- Risks/study notes: Heavy macro abstraction complicates debugging; semantics like `ret_flg`/sign-check are encoded here.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswalnum.c`
- Purpose/role: Concrete `iswalnum` test binary entry.
- Key symbols/config/deps: `#define TST_FUNCTION iswalnum`, includes `tsp_common.c`, `dat_iswalnum.c`, expands `TST_FUNC_ISW`.
- Risks/study notes: Behavior mostly defined by shared macro + data file; wrapper is thin.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswalpha.c`
- Purpose/role: Concrete `iswalpha` harness wrapper.
- Key symbols/config/deps: Same include/macro pattern as other `isw*` wrappers.
- Risks/study notes: Minimal file-level logic; failures usually data or shared macro issues.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswcntrl.c`
- Purpose/role: Concrete `iswcntrl` wrapper.
- Key symbols/config/deps: Uses generic `TST_FUNC_ISW`.
- Risks/study notes: Same macro-driven constraints.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswctype.c`
- Purpose/role: Custom runner for `iswctype` (not generic macro-generated).
- Key symbols/config/deps: Converts class string with `wctype(ts)` then calls `iswctype`.
- Risks/study notes: Invalid class cases rely on `wctype` returning 0 descriptor; distinction from direct class-name APIs is important.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswdigit.c`
- Purpose/role: Concrete `iswdigit` wrapper.
- Key symbols/config/deps: Standard `TST_FUNCTION` + shared data/macros.
- Risks/study notes: Thin wrapper.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswgraph.c`
- Purpose/role: Concrete `iswgraph` wrapper.
- Key symbols/config/deps: Macro-generated via `TST_FUNC_ISW`.
- Risks/study notes: Thin wrapper.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswlower.c`
- Purpose/role: Concrete `iswlower` wrapper.
- Key symbols/config/deps: Shared test framework.
- Risks/study notes: Thin wrapper.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswprint.c`
- Purpose/role: Concrete `iswprint` wrapper.
- Key symbols/config/deps: Shared test framework.
- Risks/study notes: Thin wrapper.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswpunct.c`
- Purpose/role: Concrete `iswpunct` wrapper.
- Key symbols/config/deps: Shared test framework.
- Risks/study notes: Thin wrapper.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswspace.c`
- Purpose/role: Concrete `iswspace` wrapper.
- Key symbols/config/deps: Shared test framework.
- Risks/study notes: Thin wrapper.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswupper.c`
- Purpose/role: Concrete `iswupper` wrapper.
- Key symbols/config/deps: Shared test framework.
- Risks/study notes: Thin wrapper.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_iswxdigit.c`
- Purpose/role: Concrete `iswxdigit` wrapper.
- Key symbols/config/deps: Shared test framework.
- Risks/study notes: Thin wrapper.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_mblen.c`
- Purpose/role: Runner for `mblen` with explicit state-dependency assertions.
- Key symbols/config/deps: Interprets `s_flg`, `USE_MBCURMAX`, custom branch for null-source checks.
- Risks/study notes: Uses non-standard “`ret_exp=+1` means state-dependent” convention; easy to misread.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_mbrlen.c`
- Purpose/role: Runner for sequence/state `mbrlen` tests.
- Key symbols/config/deps: Reinitializes `mbstate_t`, supports internal vs external state pointer.
- Risks/study notes: Correctness depends on strict sequence ordering and state reset logic.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_mbrtowc.c`
- Purpose/role: Runner for sequence/state `mbrtowc` tests.
- Key symbols/config/deps: Handles nullable `pwc`/`s`, `USE_MBCURMAX`, validates output wide char.
- Risks/study notes: Skips value checks on `-1/-2`; relies on data for coverage of partial/invalid sequences.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_mbsrtowcs.c`
- Purpose/role: Runner for `mbsrtowcs`.
- Key symbols/config/deps: Per-sequence state init, destination-null handling, buffer content verification.
- Risks/study notes: Uses fixed output arrays; truncation vs null-termination checks are subtle.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_mbstowcs.c`
- Purpose/role: Runner for `mbstowcs`.
- Key symbols/config/deps: Handles null source/destination and compares converted wide output.
- Risks/study notes: Error handling skips content validation; conversion count-driven loops need accurate data.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_mbtowc.c`
- Purpose/role: Runner for legacy `mbtowc`.
- Key symbols/config/deps: Explicit internal-state clear call (`mbtowc(NULL,NULL,0)`), checks decoded `wc`.
- Risks/study notes: Legacy API/state rules and comments around `EILSEQ` portability matter.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_strcoll.c`
- Purpose/role: Runner for `strcoll` sign/equality behavior.
- Key symbols/config/deps: Uses `ret_flg` plus sign checks for `+1/-1` expectations.
- Risks/study notes: Emits `C_INVALID` if table conventions are wrong; locale collation assumptions are fragile.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_strfmon.c`
- Purpose/role: Runner for `strfmon`.
- Key symbols/config/deps: Uses `MONSIZE` buffer, compares full formatted output.
- Risks/study notes: Output string comparison is strict; locale data differences will cause failures quickly.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_strxfrm.c`
- Purpose/role: Runner for `strxfrm`; validates transformed-string ordering against `strcoll`.
- Key symbols/config/deps: Two-phase transform (`org1`, `org2`) then `strcmp`/`strcoll` consistency check.
- Risks/study notes: “depends on strcoll” acknowledged; not an isolated oracle.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_swscanf.c`
- Purpose/role: Runner for `swscanf` parsing and assignment checks.
- Key symbols/config/deps: Branches on `wch` mode to test `%lc/%ls` vs mixed scalar parsing.
- Risks/study notes: Float equality uses direct comparison; may be sensitive to formatting/parsing variation.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_towctrans.c`
- Purpose/role: Runner for `towctrans`.
- Key symbols/config/deps: Resolves transform descriptor via `wctrans(ts)` and applies transform.
- Risks/study notes: Invalid descriptor behavior is part of test intent; sign/equality logic still driven by `ret_flg`.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_towlower.c`
- Purpose/role: Concrete `towlower` wrapper.
- Key symbols/config/deps: Uses `TST_FUNC_TOW` generic macro with `dat_towlower.c`.
- Risks/study notes: Thin macro wrapper.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_towupper.c`
- Purpose/role: Concrete `towupper` wrapper.
- Key symbols/config/deps: Uses `TST_FUNC_TOW` generic macro with `dat_towupper.c`.
- Risks/study notes: Thin macro wrapper.


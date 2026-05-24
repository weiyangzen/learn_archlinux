# Research: sources/base-system/glibc/localedata/tests-mbwc/tst_wcsrtombs.c

Source group: `group-002399-12b258697c04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_types.h`
- Purpose: Central type/schema header for the mb/wc test suite; defines per-function input (`TIN_*`) and expected output (`TEX_*`) record layouts.
- Important symbols/configuration: `MBSSIZE`, `WCSSIZE`, `MONFMTSIZE`, `MONSIZE`, `TST_DBL_EPS`, `*_SEQNUM`, `MAX_LOC_TEST`; extensive macro-driven type generation (`TST_ISW_STRUCT`, `TST_TOW_STRUCT`, `TEX_ERRET_REC`, `TMD_RECHEAD`).
- Dependencies: `<stdio.h>`, `<wchar.h>`, `<wctype.h>`, plus suite-local `tst_funcs.h` and `tgn_funcdef.h`.
- Integration role: Shared contract between `dat_*.c` datasets and `tst_*.c` executors; keeps all test-case memory shapes and expected-result encodings consistent.
- Risks: Fixed-size buffers can silently clip complex locale data; many aliases reuse structs across functions, so a change can have wide ripple effects.
- Study notes: Understand `TMD_RECHEAD`/`TST_*` macro expansion first; most runner logic is thin wrappers around these record definitions.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcrtomb.c`
- Purpose: Executes locale-aware tests for `wcrtomb`.
- Important symbols/configuration: `MBSSIZE`, static `mbstate_t t`, per-record flags `s_flg`, `t_flg`, `t_init`; output byte comparison against expected `s`.
- Dependencies: `tsp_common.c` harness macros and `dat_wcrtomb.c` data records.
- Integration role: Verifies both return/error behavior and produced multibyte output/state handling.
- Risks: `TMD_ERRET` is declared as `wchar_t` in header for `TEX_WCRTOMB_REC`, but runtime uses `size_t` semantics; potential type-contract mismatch.
- Study notes: Stateful conversion path (`pt` optional, explicit reset) is the key behavior under test.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcscat.c`
- Purpose: Tests `wcscat` return pointer and concatenated buffer content.
- Important symbols/configuration: `WCSSIZE` bounded comparison, CASE_3 for return pointer, CASE_4 for resulting string.
- Dependencies: Harness in `tsp_common.c`, vector data from `dat_wcscat.c`.
- Integration role: Validates in-place wide-string concatenation behavior expected by other wide-string APIs.
- Risks: No explicit overflow guard in runner; safety relies entirely on dataset constraints.
- Study notes: Good reference for typical “return pointer + transformed buffer” test style in this suite.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcschr.c`
- Purpose: Tests `wcschr` pointer lookup behavior.
- Important symbols/configuration: checks `*ret == wc` when return is expected non-null; special invalid-result path when data does not request NULL checking.
- Dependencies: `tsp_common.c`, `dat_wcschr.c`.
- Integration role: Covers character search semantics in wide strings.
- Risks: Behavioral correctness depends on `ret_flg` metadata in test data; misconfigured data can mark outcomes as invalid instead of failing.
- Study notes: This file shows how the suite encodes “expected NULL” vs “expected non-NULL” via harness metadata rather than hardcoded logic.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcscmp.c`
- Purpose: Tests `wcscmp`.
- Important symbols/configuration: return normalization to `{-1,0,1}` before framework comparison.
- Dependencies: `tsp_common.c`, `dat_wcscmp.c`.
- Integration role: Confirms ordering/equality semantics independent of exact implementation-specific magnitude.
- Risks: Normalization hides magnitude differences by design.
- Study notes: Minimal runner; all expected-value logic is pushed into common macros/data.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcscoll.c`
- Purpose: Tests locale-collation comparison via `wcscoll`.
- Important symbols/configuration: expected sign flag `cmp_flg` in dataset, explicit errno capture, detailed mismatch diagnostics.
- Dependencies: `tsp_common.c`, `dat_wcscoll.c`.
- Integration role: Validates locale-sensitive ordering (stronger than code-point compare).
- Risks: Only sign is validated when `cmp_flg != 0`; neutral/zero expectations are less explicitly exercised.
- Study notes: Good example of semantic assertions for collation where exact numeric return is non-portable.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcscpy.c`
- Purpose: Tests `wcscpy` for return pointer, copied content, and null termination.
- Important symbols/configuration: local destination `ws1[WCSSIZE]`; CASE_3/4/5 split checks.
- Dependencies: `tsp_common.c`, `dat_wcscpy.c`.
- Integration role: Baseline copy primitive validation for wide-string operations.
- Risks: Destination size is fixed; overflow behavior is not stress-tested here.
- Study notes: Includes explicit terminator assertion, unlike several other string tests.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcscspn.c`
- Purpose: Tests `wcscspn` return value against dataset expectations.
- Important symbols/configuration: direct call/compare flow, optional debug print.
- Dependencies: `tsp_common.c`, `dat_wcscspn.c`.
- Integration role: Exercises span-length behavior for reject-set scans.
- Risks: No explicit extra invariants beyond framework return check.
- Study notes: Represents a “pure scalar return” test pattern in this suite.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcslen.c`
- Purpose: Tests `wcslen`.
- Important symbols/configuration: simplest scalar-return harness path.
- Dependencies: `tsp_common.c`, `dat_wcslen.c`.
- Integration role: Verifies wide-string length handling across locales/data cases.
- Risks: No explicit debug/errno checks; depends on harness defaults.
- Study notes: Useful minimal template for adding new scalar wide-char API tests.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcsncat.c`
- Purpose: Tests `wcsncat` pointer return and bounded concatenation result.
- Important symbols/configuration: uses input `n`; compares built string to expected `ws`.
- Dependencies: `tsp_common.c`, `dat_wcsncat.c`.
- Integration role: Validates partial append semantics.
- Risks: Runner does not independently validate truncation/termination edge rules beyond expected snapshot.
- Study notes: Compare loop halts at `WCSSIZE`, so test vectors must encode boundary scenarios carefully.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcsncmp.c`
- Purpose: Tests `wcsncmp`.
- Important symbols/configuration: uses input `n`, normalizes return sign to `-1/0/1`.
- Dependencies: `tsp_common.c`, `dat_wcsncmp.c`.
- Integration role: Confirms bounded comparison semantics.
- Risks: Magnitude discarded; subtle implementation differences in return value size are intentionally ignored.
- Study notes: Mirrors `tst_wcscmp.c` pattern but with explicit length limit.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcsncpy.c`
- Purpose: Tests `wcsncpy` behavior including partial copy/padding patterns.
- Important symbols/configuration: sentinel prefill (`0x9999`), `WCSNUM_NCPY 7`, looped reset before each case, compares against expected buffer image.
- Dependencies: `tsp_common.c`, `dat_wcsncpy.c`.
- Integration role: Checks nuanced semantics where null termination is conditional.
- Risks: Only first `WCSNUM_NCPY` cells are validated, not full `WCSSIZE`; may miss tail corruption.
- Study notes: One of the better edge-focused runners in this batch.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcspbrk.c`
- Purpose: Tests `wcspbrk` for returned pointer target correctness.
- Important symbols/configuration: special branch for empty accept-set (`ws2[0]==0`) expecting `ret==ws1`; otherwise validates `*ret` against expected wchar.
- Dependencies: `tsp_common.c`, `dat_wcspbrk.c`.
- Integration role: Covers first-match behavior for wide-char set search.
- Risks: Empty-needle expectation appears non-standard for `wcspbrk` semantics; potential data/spec mismatch.
- Study notes: Re-check dataset assumptions against POSIX/C standard behavior.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcsrtombs.c`
- Purpose: Tests restartable conversion `wcsrtombs` with optional state object.
- Important symbols/configuration: `MARK_VAL` sentinel fill, flags `s_flg/t_flg/t_init`, checks null-termination behavior vs `ret` and `n`.
- Dependencies: `tsp_common.c`, `dat_wcsrtombs.c`, static `mbstate_t`.
- Integration role: Exercises stateful conversion and output buffer semantics.
- Risks: local `n` typed as `char` (not `size_t`) can truncate larger test sizes.
- Study notes: Parallel structure to `tst_wcstombs.c` but includes restart state pointer handling.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcsspn.c`
- Purpose: Tests `wcsspn` scalar return behavior.
- Important symbols/configuration: direct call then harness return check.
- Dependencies: `tsp_common.c`, `dat_wcsspn.c`.
- Integration role: Complements `wcscspn` for accept-set span semantics.
- Risks: No extra invariants beyond return comparison.
- Study notes: Straightforward; mostly useful through dataset quality.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcsstr.c`
- Purpose: Tests substring search via `wcsstr`.
- Important symbols/configuration: special case for empty `ws2` expects `ret==ws1`; otherwise compares returned substring bytes to `ws2`.
- Dependencies: `tsp_common.c`, `dat_wcsstr.c`.
- Integration role: Validates pointer placement and matching content.
- Risks: Non-NULL assumption after `TST_IF_RETURN`; unexpected NULL could crash in later dereference.
- Study notes: Content comparison is prefix-based and bounded by `WCSSIZE`.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcstod.c`
- Purpose: Tests `wcstod` numeric conversion and end-pointer position.
- Important symbols/configuration: errno capture, epsilon check with `TST_DBL_EPS`, expected final wchar `fwc` at `*endp`.
- Dependencies: `tsp_common.c`, `dat_wcstod.c`.
- Integration role: Numeric parsing validation across locale-sensitive formats.
- Risks: Uses fixed absolute epsilon; may be brittle for large-magnitude values.
- Study notes: End-pointer assertion is critical and often catches parser boundary bugs.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcstok.c`
- Purpose: Tests tokenization across multi-step `wcstok` sequences.
- Important symbols/configuration: `WCSTOK_SEQNUM` sequence loop, `w_flg` controls first vs subsequent call (`ws` vs NULL), shared `pt` context pointer.
- Dependencies: `tsp_common.c`, `dat_wcstok.c`.
- Integration role: Verifies reentrant tokenizer continuation behavior.
- Risks: Debug print dereferences `*ret` without NULL guard; comment already marks checks as “insufficient conditions”.
- Study notes: Sequence-aware test structure is important for any stateful API additions.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcstombs.c`
- Purpose: Tests `wcstombs` conversion, output bytes, and termination policy.
- Important symbols/configuration: sentinel-filled output buffer, `s_flg` nullable destination handling, `n`-dependent null-termination checks.
- Dependencies: `tsp_common.c`, `dat_wcstombs.c`.
- Integration role: Core non-restartable wide->multibyte conversion coverage.
- Risks: local `n` is `char`, risking truncation; behavior on `ret == (size_t)-1` intentionally skips output validation.
- Study notes: Nearly identical validation logic to `tst_wcsrtombs.c` minus explicit `mbstate_t`.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcswidth.c`
- Purpose: Tests `wcswidth`.
- Important symbols/configuration: inputs `ws` and integer `n`; scalar return check.
- Dependencies: `tsp_common.c`, `dat_wcswidth.c`.
- Integration role: Validates display-width computation for wide strings in locale context.
- Risks: `n` typed `int` here while API expects `size_t`; negative or large values may be misrepresented.
- Study notes: Width APIs are locale-dependent; dataset breadth matters more than runner complexity.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcsxfrm.c`
- Purpose: Tests `wcsxfrm` by comparing transformed-string order to `wcscoll` order.
- Important symbols/configuration: dual transforms into `frm1`/`frm2`, size guards on `n1/n2`, follow-up `wcscmp` and `wcscoll` consistency check.
- Dependencies: `tsp_common.c`, `dat_wcsxfrm.c`, plus runtime `wcscoll`/`wcscmp`.
- Integration role: Cross-validates transform correctness against collation semantics.
- Risks: `n1 < 0` check is dead for `size_t`; strong dependency on `wcscoll` correctness can mask coupled bugs.
- Study notes: Best viewed as relational/invariant test rather than absolute oracle test.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wctob.c`
- Purpose: Tests `wctob` scalar conversion result.
- Important symbols/configuration: minimal call + optional debug output.
- Dependencies: `tsp_common.c`, `dat_wctob.c`.
- Integration role: Exercises single-byte representability of wide chars.
- Risks: No explicit errno path checks in runner.
- Study notes: Primarily dataset-driven; runner logic is intentionally thin.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wctomb.c`
- Purpose: Tests legacy `wctomb`, including state-dependence probe (`s==NULL`) and output bytes.
- Important symbols/configuration: `s_flg` controls NULL/non-NULL destination, CASE_3 handles state dependence expectations, CASE_4 compares produced bytes.
- Dependencies: `tsp_common.c`, `dat_wctomb.c`.
- Integration role: Complements `wcrtomb` coverage for legacy API behavior.
- Risks: Uses global conversion state API; test ordering/state reset assumptions can affect reproducibility.
- Study notes: Valuable for understanding historical stateful encoding semantics in C library APIs.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wctrans.c`
- Purpose: Tests `wctrans` descriptor lookup.
- Important symbols/configuration: errno capture, expects non-zero descriptor for valid class names.
- Dependencies: `tsp_common.c`, `dat_wctrans.c`.
- Integration role: Supports downstream `towctrans` functionality by validating descriptor acquisition.
- Risks: Result reporting uses `S_WCTYPE` tag in this file, likely copy/paste inconsistency that can mislabel output.
- Study notes: Check dataset for invalid-class cases and expected zero descriptors.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wctype.c`
- Purpose: Tests `wctype` class descriptor lookup.
- Important symbols/configuration: expects non-zero return for valid class strings.
- Dependencies: `tsp_common.c`, `dat_wctype.c`.
- Integration role: Prerequisite validation for `iswctype`-style classification flows.
- Risks: No explicit errno handling; only non-zero/zero outcome is checked.
- Study notes: Keep in mind that class-name portability can vary by locale/implementation extensions.

### `sources/base-system/glibc/localedata/tests-mbwc/tst_wcwidth.c`
- Purpose: Tests `wcwidth` scalar display-width return.
- Important symbols/configuration: per-record `wc` input, simple return comparison through harness.
- Dependencies: `tsp_common.c`, `dat_wcwidth.c`.
- Integration role: Character-level counterpart to `wcswidth`.
- Risks: No additional invariants (for example control-char or nonprintable special handling) in runner itself.
- Study notes: Interpretation of ambiguous-width characters is locale-sensitive; dataset design is the core signal.


# Research: sources/base-system/glibc/wcsmbs/tst-wcsmbs-clone-overflow.c

Source group: `group-003279-4964e5873aa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/wcsmbs/Depend`
- **Purpose**: Declares subdir-level build dependency.
- **Key config/symbols**: `localedata`.
- **Dependencies/integration**: Ensures locale data generation is available before `wcsmbs` pieces/tests that need locale conversions.
- **Risks/study notes**: Locale-coupled tests can fail if this dependency chain is bypassed.

## `sources/base-system/glibc/wcsmbs/Makefile`
- **Purpose**: Build/test manifest for `wcsmbs` (wide-char + multibyte subsystem).
- **Key config/symbols**: `headers`, `routines`, `routines_no_fortify`, `tests`, `xtests`, `tests-internal`, locale list (`LOCALES`), CFLAGS for scanf/wcstol/wcstod families, C23/C11 fallback flags.
- **Dependencies/integration**: Pulls `../Makeconfig`, `../Rules`, `../gen-locales.mk`; links some tests to `$(libm)`; binds locale-generated prerequisites for many tests.
- **Risks/study notes**: Behavior coverage depends heavily on generated locales and compiler standard support; subtle ABI/test behavior can vary with `_FORTIFY_SOURCE`, `-std=*`, and locale availability.

## `sources/base-system/glibc/wcsmbs/Versions`
- **Purpose**: Symbol version script for exported `wcsmbs` APIs.
- **Key config/symbols**: Version blocks `GLIBC_2.0`..`GLIBC_2.38`, `%ifdef FLOAT128_VERSION`, symbol introductions for `c8rtomb/mbrtoc8`, `__isoc23_*`, `wcslcat/wcslcpy`.
- **Dependencies/integration**: Governs ABI compatibility and symbol resolution across old/new binaries.
- **Risks/study notes**: Incorrect symbol placement/version bumps cause ABI breakage; note dual old/new scanner/strtol symbol families.

## `sources/base-system/glibc/wcsmbs/btowc.c`
- **Purpose**: Implements `__btowc`/`btowc`.
- **Key config/symbols**: ASCII fast path; converter lookup via `get_gconv_fcts`; demangled function pointers (`PTR_DEMANGLE`, `DL_CALL_FCT`); fallback generic gconv step.
- **Dependencies/integration**: Uses LC_CTYPE converter state (`wcsmbsload`, gconv internals).
- **Risks/study notes**: Relies on converter shortcut correctness and pointer-mangling handling; locale-dependent non-ASCII behavior.

## `sources/base-system/glibc/wcsmbs/c16rtomb.c`
- **Purpose**: `char16_t` to multibyte conversion with surrogate handling.
- **Key config/symbols**: static fallback `mbstate_t state`; uses `ps->__count` high bit + `ps->__value.__wch` to track pending high surrogate.
- **Dependencies/integration**: Delegates final emission to `wcrtomb`.
- **Risks/study notes**: State-bit contract is delicate; unmatched/misordered surrogates intentionally route to `EILSEQ` via `wcrtomb`.

## `sources/base-system/glibc/wcsmbs/c32rtomb.c`
- **Purpose**: Thin `char32_t` to multibyte adapter.
- **Key config/symbols**: static local state if `ps==NULL`.
- **Dependencies/integration**: Directly calls `wcrtomb`.
- **Risks/study notes**: Correctness fully depends on `wcrtomb`/locale converter.

## `sources/base-system/glibc/wcsmbs/c8rtomb.c`
- **Purpose**: UTF-8 code-unit stream (`char8_t`) to locale multibyte sequence.
- **Key config/symbols**: Internal UTF-8 validator/state machine using `ps->__count` top bit and `ps->__value.__wchb[]`.
- **Dependencies/integration**: Accumulates Unicode scalar then emits through `wcrtomb`.
- **Risks/study notes**: Assumes underlying converter does not use the same state bits/union fields; malformed sequences must preserve `EILSEQ` semantics.

## `sources/base-system/glibc/wcsmbs/isoc23_fwscanf.c`
- **Purpose**: C23-wide `fwscanf` entrypoint.
- **Key config/symbols**: `__isoc23_fwscanf`, flags `SCANF_ISOC99_A | SCANF_ISOC23_BIN_CST`.
- **Dependencies/integration**: Forwards to `__vfwscanf_internal`.
- **Risks/study notes**: Behavior split vs C99 wrappers is flag-driven.

## `sources/base-system/glibc/wcsmbs/isoc23_swscanf.c`
- **Purpose**: C23-wide `swscanf` wrapper over string-backed FILE.
- **Key config/symbols**: `_IO_strfile_readw`, `_IO_wstrfile_fclose_stack`.
- **Dependencies/integration**: Feeds wide string through `__vfwscanf_internal` with C23 flags.
- **Risks/study notes**: Stack FILE lifetime and gconv reference accounting are critical (see clone-overflow test).

## `sources/base-system/glibc/wcsmbs/isoc23_vfwscanf.c`
- **Purpose**: `va_list` C23 stream scanner wrapper.
- **Key config/symbols**: `__isoc23_vfwscanf`, `libc_hidden_def`.
- **Dependencies/integration**: Internal scanf core.
- **Risks/study notes**: Hidden symbol used by libc internals; ABI/export managed via version script.

## `sources/base-system/glibc/wcsmbs/isoc23_vswscanf.c`
- **Purpose**: `va_list` C23 wide-string scanner.
- **Key config/symbols**: stack `_IO_strfile`, C23 scan flags.
- **Dependencies/integration**: Same internal parse path as fwscanf family.
- **Risks/study notes**: Must close stack file to avoid converter ref leaks.

## `sources/base-system/glibc/wcsmbs/isoc23_vwscanf.c`
- **Purpose**: `va_list` C23 stdin scanner.
- **Key config/symbols**: calls `__vfwscanf_internal(stdin, ...)`.
- **Dependencies/integration**: stdin front-end for shared parser.
- **Risks/study notes**: Semantics differ from legacy entrypoints only by flags.

## `sources/base-system/glibc/wcsmbs/isoc23_wscanf.c`
- **Purpose**: variadic C23 stdin scanner wrapper.
- **Key config/symbols**: `__isoc23_wscanf`.
- **Dependencies/integration**: Bridges API to internal scanner core.
- **Risks/study notes**: Keep parity with C23 binary literal behavior.

## `sources/base-system/glibc/wcsmbs/isoc99_fwscanf.c`
- **Purpose**: C99 stream scanner wrapper.
- **Key config/symbols**: `SCANF_ISOC99_A` only.
- **Dependencies/integration**: Legacy/compat scanner path.
- **Risks/study notes**: Needs stable separation from C23 behavior.

## `sources/base-system/glibc/wcsmbs/isoc99_swscanf.c`
- **Purpose**: C99 `swscanf` via string-backed FILE.
- **Key config/symbols**: `_IO_strfile_readw`, `_IO_wstrfile_fclose_stack`.
- **Dependencies/integration**: Shared internal parser.
- **Risks/study notes**: Same resource-lifetime concerns as C23 sibling.

## `sources/base-system/glibc/wcsmbs/isoc99_vfwscanf.c`
- **Purpose**: C99 `vfwscanf` wrapper.
- **Key config/symbols**: `libc_hidden_def`.
- **Dependencies/integration**: internal parser with C99 flags.
- **Risks/study notes**: Internal hidden use plus exported symbol versioning.

## `sources/base-system/glibc/wcsmbs/isoc99_vswscanf.c`
- **Purpose**: C99 `vswscanf` wrapper.
- **Key config/symbols**: string FILE wrapper lifecycle.
- **Dependencies/integration**: forwards to core parser.
- **Risks/study notes**: Contains historical LGPL exception text; functional risk is same lifetime/refcount correctness.

## `sources/base-system/glibc/wcsmbs/isoc99_vwscanf.c`
- **Purpose**: C99 `vwscanf` stdin wrapper.
- **Key config/symbols**: `SCANF_ISOC99_A`.
- **Dependencies/integration**: thin pass-through to parser core.
- **Risks/study notes**: Must remain aligned with header redirection logic in `wchar.h`.

## `sources/base-system/glibc/wcsmbs/isoc99_wscanf.c`
- **Purpose**: variadic C99 `wscanf`.
- **Key config/symbols**: wraps `__vfwscanf_internal`.
- **Dependencies/integration**: external API entrypoint in pre-C23 mode.
- **Risks/study notes**: legacy semantics lock-in.

## `sources/base-system/glibc/wcsmbs/mbrlen.c`
- **Purpose**: Implements `__mbrlen`/`mbrlen` using `mbrtowc`.
- **Key config/symbols**: internal static shift state.
- **Dependencies/integration**: direct alias logic to `__mbrtowc`.
- **Risks/study notes**: `ps==NULL` state isolation is important for API guarantees.

## `sources/base-system/glibc/wcsmbs/mbrtoc16.c`
- **Purpose**: multibyte → `char16_t`, including surrogate split output.
- **Key config/symbols**: returns `-3` for deferred low surrogate; uses top bit in `ps->__count`.
- **Dependencies/integration**: converter from locale gconv `towc` path.
- **Risks/study notes**: Complex state/error semantics (`-1/-2/-3`) and overflow-safe pointer arithmetic path.

## `sources/base-system/glibc/wcsmbs/mbrtoc32.c`
- **Purpose**: multibyte → `char32_t` adapter.
- **Key config/symbols**: static fallback state.
- **Dependencies/integration**: casts through `mbrtowc`.
- **Risks/study notes**: Depends on `wchar_t` width/model compatibility with `char32_t` mapping here.

## `sources/base-system/glibc/wcsmbs/mbrtoc8.c`
- **Purpose**: multibyte → UTF-8 code units (`char8_t`) with streaming/deferred units.
- **Key config/symbols**: `-3` return for trailing UTF-8 bytes; uses `ps->__value.__wchb` queue.
- **Dependencies/integration**: first decodes via `mbrtowc`, then encodes scalar into UTF-8 units.
- **Risks/study notes**: Shares state fields with other conversion flows; contract assumes converter does not consume those fields.

## `sources/base-system/glibc/wcsmbs/mbrtowc.c`
- **Purpose**: core multibyte → `wchar_t` conversion.
- **Key config/symbols**: gconv call, status assertions, `EILSEQ` mapping, `ps ?: &state`.
- **Dependencies/integration**: central primitive reused by `mbrlen`, `mbrtoc32`, indirectly by `mbrtoc8`.
- **Risks/study notes**: Locale converter/plugin interaction and state reset semantics (`s==NULL`) are high-impact.

## `sources/base-system/glibc/wcsmbs/mbsinit.c`
- **Purpose**: checks whether conversion state is initial.
- **Key config/symbols**: `__mbsinit` returns true if `ps==NULL` or `ps->__count==0`.
- **Dependencies/integration**: used across conversion routines/tests.
- **Risks/study notes**: Encodes glibc-specific state model assumptions.

## `sources/base-system/glibc/wcsmbs/mbsnrtowcs.c`
- **Purpose**: bounded byte-count conversion (`nmc`) to wide chars for possibly unterminated buffers.
- **Key config/symbols**: `__mbsnrtowcs`, `dst==NULL` sizing mode, `__strnlen` bounded source end.
- **Dependencies/integration**: non-standard but important for stdio internals.
- **Risks/study notes**: Edge cases around NUL handling, incomplete input, and status triage.

## `sources/base-system/glibc/wcsmbs/mbsrtowcs.c`
- **Purpose**: locale-current wrapper for `__mbsrtowcs_l`.
- **Key config/symbols**: static state fallback.
- **Dependencies/integration**: delegates conversion to locale-aware implementation.
- **Risks/study notes**: correctness anchored in `_l` variant.

## `sources/base-system/glibc/wcsmbs/mbsrtowcs_l.c`
- **Purpose**: locale-parameterized multibyte→wide string conversion.
- **Key config/symbols**: `__mbsrtowcs_l`, iterative conversion with pessimistic `__strnlen` windows.
- **Dependencies/integration**: uses locale-specific gconv functions (`l->__locales[LC_CTYPE]`).
- **Risks/study notes**: subtle loop termination and `*src` update rules; crucial for correct partial conversions.

## `sources/base-system/glibc/wcsmbs/test-c8rtomb.c`
- **Purpose**: exhaustive `c8rtomb` correctness/robustness tests.
- **Key config/symbols**: invalid/truncated/overlong/surrogate/out-of-range UTF-8 cases, null-output behavior, locale-specific mappings (`de_DE.UTF-8`, `zh_HK.BIG5-HKSCS`).
- **Dependencies/integration**: validates state machine and `EILSEQ` behavior.
- **Risks/study notes**: good oracle for edge-case regression in UTF-8 parser/state bits.

## `sources/base-system/glibc/wcsmbs/test-char-types.c`
- **Purpose**: compile-time sanity for `char16_t`/`char32_t`.
- **Key config/symbols**: literal assignments `u""`, `U""`.
- **Dependencies/integration**: ensures `<uchar.h>` type definitions align with compiler mode.
- **Risks/study notes**: catches ABI/type mismatches early at compile time.

## `sources/base-system/glibc/wcsmbs/test-mbrtoc8.c`
- **Purpose**: broad behavior test for `mbrtoc8`.
- **Key config/symbols**: checks `-2` incomplete, `-3` trailing units, UTF-8 ranges, one-byte feed mode, Big5-HKSCS multi-code-point mapping.
- **Dependencies/integration**: exercises interaction with `mbrtowc` and trailing-byte queue semantics.
- **Risks/study notes**: critical for multi-unit output from single multibyte character.

## `sources/base-system/glibc/wcsmbs/test-wcpcpy.c`
- **Purpose**: wide variant harness for `stpcpy` tests.
- **Key config/symbols**: `#define WIDE 1`, includes `../string/test-stpcpy.c`.
- **Dependencies/integration**: reuses generic string test infra for `wcpcpy`.
- **Risks/study notes**: behavior parity with narrow-string implementation assumptions.

## `sources/base-system/glibc/wcsmbs/test-wcpncpy.c`
- **Purpose**: wide harness for `stpncpy` logic.
- **Key config/symbols**: `WIDE 1`.
- **Dependencies/integration**: shared test engine.
- **Risks/study notes**: ensures truncation/return-pointer semantics match.

## `sources/base-system/glibc/wcsmbs/test-wcscat.c`
- **Purpose**: wide harness for `strcat` tests.
- **Dependencies/integration**: shared `../string/test-strcat.c`.
- **Risks/study notes**: checks wide append behavior under generic stress patterns.

## `sources/base-system/glibc/wcsmbs/test-wcschr.c`
- **Purpose**: wide harness for `strchr` tests.
- **Dependencies/integration**: shared `test-strchr.c`.
- **Risks/study notes**: covers search semantics and boundary behavior.

## `sources/base-system/glibc/wcsmbs/test-wcschrnul.c`
- **Purpose**: wide harness for `strchrnul` tests.
- **Dependencies/integration**: shared string tests.
- **Risks/study notes**: verifies GNU extension semantics in wide domain.

## `sources/base-system/glibc/wcsmbs/test-wcscmp.c`
- **Purpose**: wide harness for `strcmp` tests.
- **Dependencies/integration**: shared compare test backend.
- **Risks/study notes**: useful to detect non-standard compare ordering regressions.

## `sources/base-system/glibc/wcsmbs/test-wcscpy.c`
- **Purpose**: wide harness for `strcpy` tests.
- **Dependencies/integration**: generic string test reuse.
- **Risks/study notes**: copy semantics/performance variants covered indirectly.

## `sources/base-system/glibc/wcsmbs/test-wcscspn.c`
- **Purpose**: wide harness for `strcspn` tests.
- **Dependencies/integration**: shared test corpus.
- **Risks/study notes**: catches reject-set scanning edge cases.

## `sources/base-system/glibc/wcsmbs/test-wcsdup.c`
- **Purpose**: wide harness for `strdup`.
- **Dependencies/integration**: shared duplication tests.
- **Risks/study notes**: allocation + exact copy behavior.

## `sources/base-system/glibc/wcsmbs/test-wcslen.c`
- **Purpose**: wide harness for `strlen`.
- **Dependencies/integration**: shared length tests.
- **Risks/study notes**: validates optimized loop behavior indirectly.

## `sources/base-system/glibc/wcsmbs/test-wcsncat.c`
- **Purpose**: wide harness for `strncat`.
- **Dependencies/integration**: shared test logic.
- **Risks/study notes**: truncation and terminator behavior coverage.

## `sources/base-system/glibc/wcsmbs/test-wcsncmp-nonarray.c`
- **Purpose**: non-array object safety test for `wcsncmp`.
- **Key config/symbols**: `TEST_IDENTIFIER wcsncmp`, includes generic `test-Xncmp-nonarray.c`.
- **Dependencies/integration**: tests compiler/bounds instrumentation interactions.
- **Risks/study notes**: useful for fortify/UB boundary diagnostics.

## `sources/base-system/glibc/wcsmbs/test-wcsncmp.c`
- **Purpose**: wide harness for `strncmp`.
- **Dependencies/integration**: shared test suite.
- **Risks/study notes**: confirms lexicographic + limit semantics.

## `sources/base-system/glibc/wcsmbs/test-wcsncpy.c`
- **Purpose**: wide harness for `strncpy`.
- **Dependencies/integration**: generic `test-strncpy.c`.
- **Risks/study notes**: zero-padding behavior correctness.

## `sources/base-system/glibc/wcsmbs/test-wcsnlen-nonarray.c`
- **Purpose**: non-array boundary test for `wcsnlen`.
- **Key config/symbols**: `TEST_IDENTIFIER wcsnlen`.
- **Dependencies/integration**: shared nonarray framework.
- **Risks/study notes**: catches over-read risks in optimized implementations.

## `sources/base-system/glibc/wcsmbs/test-wcsnlen.c`
- **Purpose**: wide harness for `strnlen`.
- **Dependencies/integration**: shared test.
- **Risks/study notes**: max-length capping behavior.

## `sources/base-system/glibc/wcsmbs/test-wcspbrk.c`
- **Purpose**: wide harness for `strpbrk`.
- **Dependencies/integration**: shared tests.
- **Risks/study notes**: pointer return semantics under mixed accept sets.

## `sources/base-system/glibc/wcsmbs/test-wcsrchr.c`
- **Purpose**: wide harness for `strrchr`.
- **Dependencies/integration**: shared test backend.
- **Risks/study notes**: last-occurrence logic coverage.

## `sources/base-system/glibc/wcsmbs/test-wcsspn.c`
- **Purpose**: wide harness for `strspn`.
- **Dependencies/integration**: shared test backend.
- **Risks/study notes**: prefix-scan correctness under large character sets.

## `sources/base-system/glibc/wcsmbs/test-wcsstr.c`
- **Purpose**: wide harness for `strstr` (newer file).
- **Dependencies/integration**: `string/test-strstr.c`.
- **Risks/study notes**: validates wide Two-Way substring behavior through generic test matrix.

## `sources/base-system/glibc/wcsmbs/test-wmemchr.c`
- **Purpose**: wide harness for `memchr`.
- **Dependencies/integration**: `test-memchr.c`.
- **Risks/study notes**: fixed-count search semantics.

## `sources/base-system/glibc/wcsmbs/test-wmemcmp.c`
- **Purpose**: wide harness for `memcmp`.
- **Dependencies/integration**: generic memory compare tests.
- **Risks/study notes**: ordering/byte-vs-element semantics alignment.

## `sources/base-system/glibc/wcsmbs/test-wmemset.c`
- **Purpose**: wide harness for `memset`.
- **Dependencies/integration**: shared memory set tests.
- **Risks/study notes**: fill-width correctness and vectorized paths.

## `sources/base-system/glibc/wcsmbs/tst-btowc.c`
- **Purpose**: locale-based functional tests for `btowc`.
- **Key config/symbols**: checks ASCII and upper-half mappings across multiple locales, explicit `EOF` handling.
- **Dependencies/integration**: requires generated locales listed in Makefile.
- **Risks/study notes**: good coverage for locale table correctness and fast-path assumptions.

## `sources/base-system/glibc/wcsmbs/tst-c16-surrogate.c`
- **Purpose**: regression test for surrogate-pair handling (`bug 23794`).
- **Key config/symbols**: validates success across range and expected `EILSEQ` error cases.
- **Dependencies/integration**: exercises `c16rtomb` + `mbrtowc` roundtrip in UTF-8 locale.
- **Risks/study notes**: protects nuanced state transitions around partial surrogates.

## `sources/base-system/glibc/wcsmbs/tst-c16c32-1.c`
- **Purpose**: cross-check `c32rtomb`/`mbrtoc32`/`mbrtoc16`/`c16rtomb` interactions.
- **Key config/symbols**: iterates many code points, including surrogate split/reassembly behavior.
- **Dependencies/integration**: integration test among 16/32-bit APIs.
- **Risks/study notes**: detects roundtrip mismatches and special return-code regressions (`-3`, `0`, etc.).

## `sources/base-system/glibc/wcsmbs/tst-c32-state.c`
- **Purpose**: regression test for independent static states (`bug 23793`).
- **Key config/symbols**: interleaves `mbrtowc` and `mbrtoc32` with `ps==NULL`.
- **Dependencies/integration**: confirms functions do not share internal state.
- **Risks/study notes**: catches subtle static-state aliasing bugs.

## `sources/base-system/glibc/wcsmbs/tst-const.c`
- **Purpose**: compile-time validation of C23 const-generic macros in `<wchar.h>`.
- **Key config/symbols**: `_Generic` assertions on `wmemchr/wcschr/wcspbrk/wcsrchr/wcsstr`.
- **Dependencies/integration**: ties to header macro definitions enabled in ISOC23 paths.
- **Risks/study notes**: API type-correctness guard, not runtime behavior.

## `sources/base-system/glibc/wcsmbs/tst-fgetwc-after-eof.c`
- **Purpose**: verifies sticky EOF behavior per C99 (bug 1190 lineage).
- **Key config/symbols**: pseudo-tty setup; ensures second `fgetwc` stays `WEOF` until `clearerr`.
- **Dependencies/integration**: tests stdio wide I/O state semantics, not pure wcsmbs conversion.
- **Risks/study notes**: high conformance significance for interactive I/O behavior.

## `sources/base-system/glibc/wcsmbs/tst-mbrtowc.c`
- **Purpose**: broad `mbrtowc` correctness across locales and UTF-8 incremental feeds.
- **Key config/symbols**: `utf8_test_1/2/3`, ASCII mapping checks, NUL/reset semantics.
- **Dependencies/integration**: central regression for conversion core.
- **Risks/study notes**: covers incomplete-sequence/state-reset edge cases heavily.

## `sources/base-system/glibc/wcsmbs/tst-mbrtowc2.c`
- **Purpose**: bug-derived tests for byte-at-a-time vs whole-buffer equivalence.
- **Key config/symbols**: locale-specific multibyte sequences, comparison of consumed lengths/output chars.
- **Dependencies/integration**: validates consistency of incremental decoding.
- **Risks/study notes**: catches state machine inconsistencies across feed granularity.

## `sources/base-system/glibc/wcsmbs/tst-mbsrtowcs.c`
- **Purpose**: verifies NUL handling and `src` nulling contract for `mbsrtowcs`.
- **Key config/symbols**: embedded buffer with internal NULs.
- **Dependencies/integration**: direct check of API contract around termination.
- **Risks/study notes**: protects caller expectations about returned count and `*src == NULL`.

## `sources/base-system/glibc/wcsmbs/tst-mbstowcs.c`
- **Purpose**: basic `mbstowcs` behavior, including `dst==NULL` length query (bug 25219).
- **Key config/symbols**: C/POSIX ASCII roundtrip, XSI extension behavior.
- **Dependencies/integration**: sanity test for higher-level conversion API.
- **Risks/study notes**: length-query behavior is portability-sensitive.

## `sources/base-system/glibc/wcsmbs/tst-wchar-h.c`
- **Purpose**: minimal compile/runtime check that `mbstate_t` is defined via `<wchar.h>`.
- **Dependencies/integration**: header completeness check.
- **Risks/study notes**: catches header breakages from include-order or feature macro changes.

## `sources/base-system/glibc/wcsmbs/tst-wcpncpy.c`
- **Purpose**: direct behavioral tests for `wcpncpy` return pointer semantics.
- **Key config/symbols**: multiple source lengths/limits.
- **Dependencies/integration**: complements generic harness tests with explicit cases.
- **Risks/study notes**: return-address correctness is easy to regress in optimized implementations.

## `sources/base-system/glibc/wcsmbs/tst-wcrtomb.c`
- **Purpose**: ASCII mapping checks for `wcrtomb` across locales.
- **Key config/symbols**: per-char conversion, length and byte checks.
- **Dependencies/integration**: reverse-direction counterpart to `tst-mbrtowc`.
- **Risks/study notes**: good smoke for locale converter output consistency.

## `sources/base-system/glibc/wcsmbs/tst-wcslcat.c`
- **Purpose**: detailed functional tests for new `wcslcat`.
- **Key config/symbols**: zero-size behavior, truncation/return value, non-NUL-terminated destination handling.
- **Dependencies/integration**: validates GNU/MISC extension API behavior.
- **Risks/study notes**: boundary and non-terminated destination handling are high-risk areas.

## `sources/base-system/glibc/wcsmbs/tst-wcslcat2.c`
- **Purpose**: wide harness variant of secondary `strlcat` tests.
- **Dependencies/integration**: includes shared `tst-strlcat2.c`.
- **Risks/study notes**: broadens coverage beyond hand-written unit cases.

## `sources/base-system/glibc/wcsmbs/tst-wcslcpy.c`
- **Purpose**: detailed tests for `wcslcpy`.
- **Key config/symbols**: truncation behavior, returned source length, no-write on size 0.
- **Dependencies/integration**: validates semantics parallel to `strlcpy`.
- **Risks/study notes**: off-by-one termination logic is core risk.

## `sources/base-system/glibc/wcsmbs/tst-wcslcpy2.c`
- **Purpose**: wide harness variant of secondary `strlcpy` tests.
- **Dependencies/integration**: shared `tst-strlcpy2.c`.
- **Risks/study notes**: catches additional corner cases not in primary unit file.

## `sources/base-system/glibc/wcsmbs/tst-wcsmbs-clone-overflow.c`
- **Purpose**: regression test for gconv module refcount leak in stack-backed `swscanf`.
- **Key config/symbols**: inspects internal `fcts->towc->__counter` before/after second call.
- **Dependencies/integration**: relies on internal locale/gconv headers; marked internal/static tests in Makefile.
- **Risks/study notes**: internal-structure coupling is brittle but necessary for leak detection.

## `sources/base-system/glibc/wcsmbs/tst-wcsnlen.c`
- **Purpose**: direct correctness tests for `wcsnlen`.
- **Key config/symbols**: macro-driven expected values across limits.
- **Dependencies/integration**: simple API validation.
- **Risks/study notes**: basic but useful guard for optimized implementations.

## `sources/base-system/glibc/wcsmbs/tst-wcstod-nan-locale.c`
- **Purpose**: wide-char NaN payload parsing in Turkish locale (bug 19266).
- **Key config/symbols**: shim macros into shared stdlib test.
- **Dependencies/integration**: tests locale-insensitive ASCII handling in NAN syntax.
- **Risks/study notes**: locale case-mapping pitfalls are historically common.

## `sources/base-system/glibc/wcsmbs/tst-wcstod-nan-sign.c`
- **Purpose**: wide-char NaN sign parsing regression (bug 23007).
- **Dependencies/integration**: macro shim to shared sign test.
- **Risks/study notes**: protects floating parse edge semantics.

## `sources/base-system/glibc/wcsmbs/tst-wcstod-round.c`
- **Purpose**: wide-char wrapper for strtod rounding skeleton.
- **Key config/symbols**: `snprintf` remapped to `swprintf`.
- **Dependencies/integration**: shared numeric conversion round tests.
- **Risks/study notes**: floating rounding regressions are subtle and architecture-sensitive.

## `sources/base-system/glibc/wcsmbs/tst-wcstof.c`
- **Purpose**: verifies `wcstof` conversion in a simple known case.
- **Key config/symbols**: warning suppression around format-truncation diagnostics.
- **Dependencies/integration**: smoke test for float conversion + formatting.
- **Risks/study notes**: narrow scope; mainly regression sentinel.

## `sources/base-system/glibc/wcsmbs/tst-wcstol-binary-c11.c`
- **Purpose**: wide `wcsto*` binary-literal tests in C11 non-C23 mode.
- **Key config/symbols**: `TEST_C23 0`, `TEST_Q 0`.
- **Dependencies/integration**: shared `tst-strtol-binary-main.c`.
- **Risks/study notes**: verifies compatibility behavior before C23 feature enablement.

## `sources/base-system/glibc/wcsmbs/tst-wcstol-binary-c23.c`
- **Purpose**: C23-mode wide `wcsto*` binary-literal tests.
- **Key config/symbols**: `_ISOC23_SOURCE`, `TEST_C23 1`.
- **Dependencies/integration**: same shared binary parser tests.
- **Risks/study notes**: validates new standards behavior despite compiler `-std` fallback strategy.

## `sources/base-system/glibc/wcsmbs/tst-wcstol-binary-gnu11.c`
- **Purpose**: tests old GNU-extension symbol behavior with C23 wcstol features forced off.
- **Key config/symbols**: overrides `__GLIBC_USE_C23_STRTOL`.
- **Dependencies/integration**: compatibility path test for historical GNU APIs.
- **Risks/study notes**: important ABI/behavior distinction for older binaries.

## `sources/base-system/glibc/wcsmbs/tst-wcstol-binary-gnu23.c`
- **Purpose**: GNU+ C23 wide binary-integer parsing tests.
- **Key config/symbols**: `TEST_C23 1`, `TEST_Q 1`, `TEST_LOCALE 1`.
- **Dependencies/integration**: shared parser tests.
- **Risks/study notes**: checks extended behavior under modern feature set.

## `sources/base-system/glibc/wcsmbs/tst-wcstol-locale.c`
- **Purpose**: Turkish-locale robustness for `wcsto*` letter handling (bug 19242).
- **Dependencies/integration**: wide shim to shared locale test.
- **Risks/study notes**: guards against locale-sensitive alpha classification bugs.

## `sources/base-system/glibc/wcsmbs/tst-wprintf-binary.c`
- **Purpose**: wide `printf` binary-format test wrapper.
- **Key config/symbols**: `SNPRINTF swprintf`, wide compare macros.
- **Dependencies/integration**: shared stdio binary format tests.
- **Risks/study notes**: ensures `%b`/binary formatting consistency in wide APIs.

## `sources/base-system/glibc/wcsmbs/tst-wprintf-intn.c`
- **Purpose**: wide-format support tests for `intN_t`/`int_leastN_t`/`int_fastN_t`.
- **Dependencies/integration**: wrapper around shared printf-intn tests.
- **Risks/study notes**: catches format macro/type-width mismatches.

## `sources/base-system/glibc/wcsmbs/tst-wscanf-binary-c11.c`
- **Purpose**: wide `scanf` binary-literal parsing tests in C11 mode.
- **Key config/symbols**: `TEST_C23 0`, `STD "c11"`.
- **Dependencies/integration**: shared scanf binary test core.
- **Risks/study notes**: validates pre-C23 scanner behavior.

## `sources/base-system/glibc/wcsmbs/tst-wscanf-binary-c23.c`
- **Purpose**: wide `scanf` binary-literal parsing tests in C23 mode.
- **Key config/symbols**: `_ISOC23_SOURCE`, `TEST_C23 1`.
- **Dependencies/integration**: shared scanner binary tests.
- **Risks/study notes**: checks C23 semantic switch in scanning layer.

## `sources/base-system/glibc/wcsmbs/tst-wscanf-binary-gnu11.c`
- **Purpose**: wide `scanf` binary tests in GNU11 mode.
- **Key config/symbols**: `STD "gnu11"`, `TEST_C23 1`.
- **Dependencies/integration**: shared scanner binary test driver.
- **Risks/study notes**: extension interactions can differ from strict C modes.

## `sources/base-system/glibc/wcsmbs/tst-wscanf-binary-gnu89.c`
- **Purpose**: wide `scanf` binary tests in GNU89 mode.
- **Key config/symbols**: `TEST_C23 0`, `STD "gnu89"`.
- **Dependencies/integration**: compatibility mode coverage.
- **Risks/study notes**: protects old-language-mode parsing behavior.

## `sources/base-system/glibc/wcsmbs/tst-wscanf-intn.c`
- **Purpose**: wide scanf formatting tests for fixed-width integer families.
- **Dependencies/integration**: shared `tst-scanf-intn-main.c`.
- **Risks/study notes**: detects format-string/type integration regressions.

## `sources/base-system/glibc/wcsmbs/tst-wscanf-to_inpunct.c`
- **Purpose**: locale digit/separator mapping test (`fa_IR.UTF-8`) for `%Id`.
- **Key config/symbols**: table of Persian digits to expected integers.
- **Dependencies/integration**: scanner locale transformation path.
- **Risks/study notes**: validates non-ASCII numeric input handling.

## `sources/base-system/glibc/wcsmbs/uchar.h`
- **Purpose**: public `<uchar.h>` declarations/types.
- **Key config/symbols**: C23 `__STDC_VERSION_UCHAR_H__`, conditional `char8_t`, declarations of `mbrtoc8/c8rtomb/mbrtoc16/c16rtomb/mbrtoc32/c32rtomb`.
- **Dependencies/integration**: feature-test-macro gating and C++ interoperability (`__cpp_char8_t`).
- **Risks/study notes**: ABI/source compatibility strongly tied to feature macro logic.

## `sources/base-system/glibc/wcsmbs/wchar.h`
- **Purpose**: primary wide-char API header with declarations, redirections, and feature gating.
- **Key config/symbols**: declarations for core wide/string/IO/convert funcs; C23 redirects (`__isoc23_*`), C99 redirects (`__isoc99_*`), const-generic macros, fortified include hooks.
- **Dependencies/integration**: central integration point for libc symbol versioning, feature macros, locale APIs, stdio internals.
- **Risks/study notes**: very high-change-impact surface; redirection logic must stay consistent with `Versions` and wrapper implementations.

## `sources/base-system/glibc/wcsmbs/wcpcpy.c`
- **Purpose**: implements `__wcpcpy` (`wcpcpy`) using `wcslen + wmemcpy`.
- **Key config/symbols**: optional `WCPCPY` macro override; weak alias.
- **Dependencies/integration**: low-level wide-string primitive used by other APIs/tests.
- **Risks/study notes**: performance-sensitive; correctness straightforward.

## `sources/base-system/glibc/wcsmbs/wcpncpy.c`
- **Purpose**: implements `__wcpncpy` (`wcpncpy`).
- **Key config/symbols**: `__wcsnlen`, `__wmemcpy`, tail zero-fill with `wmemset`.
- **Dependencies/integration**: return-pointer semantics consumed by callers/tests.
- **Risks/study notes**: truncation and returned pointer edge cases are key.

## `sources/base-system/glibc/wcsmbs/wcrtomb.c`
- **Purpose**: core `wchar_t` → multibyte conversion (`__wcrtomb_internal`, `__wcrtomb`).
- **Key config/symbols**: gconv tomb path, reset behavior when `s==NULL`, optional checked-size copy with `__chk_fail`.
- **Dependencies/integration**: foundational primitive used by `c16rtomb/c32rtomb/c8rtomb`.
- **Risks/study notes**: converter status handling and buffer bounds are high-risk/security relevant.

## `sources/base-system/glibc/wcsmbs/wcs-two-way.h`
- **Purpose**: reusable wide-char Two-Way substring search algorithm implementation.
- **Key config/symbols**: `critical_factorization`, `two_way_short_needle`, customization macros `AVAILABLE/CMP_FUNC/CANON_ELEMENT`.
- **Dependencies/integration**: intended include-time specialization by `wcsstr`-like implementations.
- **Risks/study notes**: algorithmic invariants are subtle; excellent study target for linear-time search internals.

## `sources/base-system/glibc/wcsmbs/wcsatcliff.c`
- **Purpose**: wide-char instantiation of generic stress test (`stratcliff`).
- **Key config/symbols**: macro mapping from narrow-string ops to wide equivalents.
- **Dependencies/integration**: strong regression coverage for many wide string primitives together.
- **Risks/study notes**: broad integration stress rather than single-function unit test.

## `sources/base-system/glibc/wcsmbs/wcscasecmp.c`
- **Purpose**: case-insensitive wide string compare core; also reused for locale variant by macro.
- **Key config/symbols**: `TOLOWER` macro dispatch (`towlower`/`__towlower_l`), optional locale parameter.
- **Dependencies/integration**: compiled directly or included by locale-specific file.
- **Risks/study notes**: locale-dependent casing correctness; macro-based dual-use structure.

## `sources/base-system/glibc/wcsmbs/wcscasecmp_l.c`
- **Purpose**: locale-specific `wcscasecmp_l` by including base implementation with model macro.
- **Dependencies/integration**: emits `__wcscasecmp_l`, weak alias export.
- **Risks/study notes**: include-based code reuse requires careful macro hygiene.

## `sources/base-system/glibc/wcsmbs/wcscat.c`
- **Purpose**: `wcscat` implementation.
- **Key config/symbols**: append via `__wcscpy(dest + __wcslen(dest), src)`.
- **Dependencies/integration**: composes copy + length primitives.
- **Risks/study notes**: classic unchecked append API; caller-side bounds responsibility.

## `sources/base-system/glibc/wcsmbs/wcschr.c`
- **Purpose**: `wcschr` implementation with optional loop unrolling.
- **Key config/symbols**: `UNROLL_REPEAT`, returns pointer to found char or terminating NUL.
- **Dependencies/integration**: hot-path primitive, hidden aliases for internal linkage.
- **Risks/study notes**: performance-tuned control flow; ensure no UB on scan loop.

## `sources/base-system/glibc/wcsmbs/wcschrnul.c`
- **Purpose**: GNU extension `wcschrnul` implementation.
- **Key config/symbols**: returns pointer to match or string terminator.
- **Dependencies/integration**: utility primitive used by callers wanting no-NULL result.
- **Risks/study notes**: simple logic, low algorithmic risk.

## `sources/base-system/glibc/wcsmbs/wcscmp.c`
- **Purpose**: wide lexical compare.
- **Key config/symbols**: returns `-1/1` for non-equal (not raw diff except at NUL branch).
- **Dependencies/integration**: widely used comparator in higher routines/tests.
- **Risks/study notes**: return-value normalization detail may matter in tests expecting sign only.

## `sources/base-system/glibc/wcsmbs/wcscoll.c`
- **Purpose**: locale collation compare wrapper specialization.
- **Key config/symbols**: macro instantiation of generic `strcoll.c`.
- **Dependencies/integration**: hooks into locale collation tables.
- **Risks/study notes**: behavior heavily locale-data dependent; correctness tied to collation core.

## `sources/base-system/glibc/wcsmbs/wcscoll_l.c`
- **Purpose**: locale-argument version `wcscoll_l`.
- **Key config/symbols**: macro setup for wide collation backend (`weightwc.h` etc.).
- **Dependencies/integration**: explicit-locale collation API.
- **Risks/study notes**: same complexity as `wcscoll`, with extra locale object validity concerns.

## `sources/base-system/glibc/wcsmbs/wcscpy.c`
- **Purpose**: `wcscpy` implementation (either `wmemcpy` length copy or unrolled copy path).
- **Key config/symbols**: optional `UNROLL_NTIMES`.
- **Dependencies/integration**: core copy primitive used by other routines.
- **Risks/study notes**: architecture-specific optimization toggles can affect microperformance.

## `sources/base-system/glibc/wcsmbs/wcscspn.c`
- **Purpose**: computes span of chars not in reject set.
- **Key config/symbols**: linear scan + `wcschr` per char.
- **Dependencies/integration**: straightforward helper.
- **Risks/study notes**: O(n*m) behavior; acceptable for typical API semantics.

## `sources/base-system/glibc/wcsmbs/wcsdup.c`
- **Purpose**: heap-duplicate wide string.
- **Key config/symbols**: allocates `(__wcslen(s)+1)*sizeof(wchar_t)`.
- **Dependencies/integration**: uses `malloc` + `memcpy`.
- **Risks/study notes**: standard allocation failure path only.

## `sources/base-system/glibc/wcsmbs/wcslcat.c`
- **Purpose**: bounded wide-string append (`wcslcat`).
- **Key config/symbols**: handles `size==0` even with `dest==NULL`; uses `__wcsnlen`; `_Static_assert` on `uintptr_t/size_t`.
- **Dependencies/integration**: new-ish safer string API.
- **Risks/study notes**: overlap remains undefined; return-value overflow commentary documents theoretical constraints.

## `sources/base-system/glibc/wcsmbs/wcslcpy.c`
- **Purpose**: bounded wide-string copy (`wcslcpy`).
- **Key config/symbols**: copies full `size` then overwrites last with NUL when truncating.
- **Dependencies/integration**: safer copy API companion to `wcslcat`.
- **Risks/study notes**: truncation path intentionally writes one extra char copy for efficiency.

## `sources/base-system/glibc/wcsmbs/wcslen.c`
- **Purpose**: `wcslen` implementation with manual unrolling.
- **Key config/symbols**: checks up to 4 elements per loop body.
- **Dependencies/integration**: foundational hot-path primitive.
- **Risks/study notes**: micro-optimized but simple; benchmark-sensitive.

## `sources/base-system/glibc/wcsmbs/wcsmbs-tst1.c`
- **Purpose**: older end-to-end demo-style multibyte/wide conversion test.
- **Key config/symbols**: uses `mbstowcs`, `wctomb`, `wcstombs`, formatted wide printing.
- **Dependencies/integration**: integration smoke in UTF-8 locale.
- **Risks/study notes**: mixes legacy APIs (`wctomb`) and printf `%C/%S`; useful historical compatibility check, less strict than modern support/check-based tests.


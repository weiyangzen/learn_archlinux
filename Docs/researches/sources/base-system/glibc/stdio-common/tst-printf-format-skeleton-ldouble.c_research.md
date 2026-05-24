# Research: sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-ldouble.c

Source group: `group-002593-23f547891738`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-uint.c`
- Purpose/integration: per-type test entrypoint for `printf` unsigned-int formatting; it binds the generic harness by including `tst-printf-format-p.h` and `tst-printf-format-skeleton-uint.c`; risk/study: no local logic, so correctness depends on wrapper+skeleton pairing (wrong include would silently test wrong type).

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-ullong.c`
- Purpose/integration: same pattern for unsigned long long; key config is selected by `tst-printf-format-skeleton-ullong.c`; deps: wrapper header + common skeleton framework; risk/study: compile-time composition file, minimal standalone behavior.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-ulong.c`
- Purpose/integration: instantiates `printf` format matrix for unsigned long via `tst-printf-format-p.h` + `...-skeleton-ulong.c`; risk/study: all boundary coverage comes from included skeleton values/macros.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-ushort.c`
- Purpose/integration: unsigned short variant for `printf` tests; includes wrapper and `...-skeleton-ushort.c`; risk/study: local file is declarative glue only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p.h`
- Purpose: wraps `printf` as `printf_under_test(...)` for skeleton reuse.
- Important symbols/config: GNU statement-expression macro; reports failures via `perror`; includes `<stdio.h>`.
- Integration/deps: consumed by all `tst-printf-format-p-*` translation units.
- Risks/study: macro-based wrapper is GCC-extension dependent; only negative return is checked (no deeper output integrity here).

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-c.c`
- Purpose/integration: `sprintf` test instantiation for `%c` using `tst-printf-format-s.h` + `...-skeleton-c.c`; risks: none local beyond include wiring.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-char.c`
- Purpose/integration: `sprintf` signed-char conversion instantiation; depends on `...-s.h` and `...-skeleton-char.c`; risk: behavior inherits truncation semantics from skeleton macros.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-double.c`
- Purpose/integration: `sprintf` double-format instantiation; uses floating skeleton config; risk/study: runtime cost/precision complexity lives in included skeleton.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-int.c`
- Purpose/integration: `sprintf` int conversion entrypoint; include-only composition file; risk: none local.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-ldouble.c`
- Purpose/integration: `sprintf` long-double conversion entrypoint; inherits large precision/timeout behavior from skeleton; risk: potentially expensive test matrix.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-llong.c`
- Purpose/integration: `sprintf` long-long conversion composition; depends on `...-s.h` and `...-skeleton-llong.c`; risk: no local checks.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-long.c`
- Purpose/integration: `sprintf` long conversion glue unit; no standalone logic; risk: include mismatch risk only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-s.c`
- Purpose/integration: `sprintf` `%s` conversion glue; delegates all behavior to wrapper+skeleton.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-short.c`
- Purpose/integration: `sprintf` short conversion glue; pulls in short truncation model from skeleton.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-uchar.c`
- Purpose/integration: `sprintf` unsigned-char conversion glue; depends on mask/truncation rules in skeleton.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-uint.c`
- Purpose/integration: `sprintf` unsigned-int conversion glue file; include composition only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-ullong.c`
- Purpose/integration: `sprintf` unsigned long long conversion glue; no local symbols.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-ulong.c`
- Purpose/integration: `sprintf` unsigned long conversion glue; no local runtime logic.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s-ushort.c`
- Purpose/integration: `sprintf` unsigned short conversion glue; relies on `REF_VAL` truncation in skeleton.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s.h`
- Purpose: `sprintf` wrapper that writes into a guarded buffer then emits bytes to stdout for comparison.
- Important symbols/config: `SPRINTF_BUFFER_SIZE 65536`, `support_next_to_fault` allocator, `PREPARE` init hook, destructor cleanup, `printf_under_test` macro.
- Dependencies/integration: used by all `tst-printf-format-s-*`; integrates with `support/test-driver` lifecycle via `PREPARE`.
- Risks/study: fixed buffer size could still be exceeded in `sprintf`; guard allocator mitigates overflow detection; prints raw bytes via `fwrite`, so result length correctness is critical.

### `sources/base-system/glibc/stdio-common/tst-printf-format-s.sh`
- Purpose: shell driver for `%s` conversion validation.
- Key config/deps: args (`xprintf`, `common_objpfx`, `test_program_prefix`), `AWK` parser `tst-printf-format.awk`, `set -e`, `pipefail`.
- Integration: invokes built test binary and pipelines to awk; reports first failure line.
- Risks/study: truncates diagnostics to one line (`head -n 1`), good for CI signal but less context.

### `sources/base-system/glibc/stdio-common/tst-printf-format-short.sh`
- Purpose: driver for signed short conversions (`d`, `i`).
- Config/deps: loops format specifiers; same awk validation pipeline.
- Integration: returns aggregate status instead of immediate exit.
- Risks/study: partial-failure masking until loop end; acceptable for multi-format reporting.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-c.c`
- Purpose: defines `%c` test parameters for generic skeleton.
- Key symbols: `MID_WIDTH`, `HUGE_WIDTH`, `REF_FMT "c"`, `type_t unsigned char`, test `vals`, `length ""`.
- Integration/deps: includes `tst-printf-format-skeleton.c`.
- Risks/study: `%c` handling in awk is special-cased; this file sets minimal boundary values including `UCHAR_MAX`.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-char.c`
- Purpose: signed-char conversion parameterization.
- Symbols/config: `REF_VAL` emulates 8-bit signed truncation from promoted int; `length "hh"`; boundary+overflowing `vals`.
- Integration: feeds generic skeleton with truncation-specific semantics.
- Risks/study: critical for validating narrowing behavior and UB-adjacent caller misuse patterns.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-double.c`
- Purpose: double conversion parameterization with special FP values.
- Symbols: `REF_FMT ".35e"`, `PREC DBL_MANT_DIG`, values include `±HUGE_VAL`, `±DBL_MAX`, `±DBL_MIN`, `±NAN`, `-0.0`.
- Integration: drives precision-aware output checks.
- Risks/study: FP textual edge cases depend on libc and awk compensation logic.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-int.c`
- Purpose: int conversion parameters (`REF_FMT "i"`, `length ""`, int extrema).
- Integration: baseline signed integer path for generic matrix.
- Risks/study: straightforward; primary value is coverage of `INT_MIN/INT_MAX`.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-ldouble.c`
- Purpose: long-double variant with very large width and precision demands.
- Key symbols: `REF_FMT ".35Le"`, `PREC LDBL_MANT_DIG`, `HUGE_WIDTH 4950`, optional extended `TIMEOUT`.
- Deps/integration: includes `<support/test-driver.h>` to scale timeout.
- Risks/study: can be very slow/heavy; timeout scaling prevents flaky false failures.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-llong.c`
- Purpose: long-long signed conversion parameters (`length "ll"`).
- Symbols: `REF_FMT "lli"`, LLONG boundary values.
- Risks/study: validates 64-bit signed formatting in generic flag/width matrix.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-long.c`
- Purpose: long signed conversion parameters (`length "l"`).
- Risks/study: architecture-dependent width of `long` is exercised by boundary constants.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-s.c`
- Purpose: `%s` conversion parameterization with varied string lengths.
- Symbols: `type_t const char *`, lexical sample values.
- Risks/study: width/precision truncation behavior for strings is central.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-short.c`
- Purpose: signed short conversion parameters.
- Symbols: `REF_VAL` emulates 16-bit signed truncation; `length "h"`; overflow/out-of-range test values.
- Risks/study: catches incorrect handling of promotions+narrowing.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-uchar.c`
- Purpose: unsigned-char conversion parameters.
- Symbols: `REF_VAL(v) ((v)&0xff)`, `length "hh"`, out-of-range values included.
- Risks/study: validates modulo truncation semantics.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-uint.c`
- Purpose: unsigned-int conversion parameterization (`REF_FMT "u"`).
- Risks/study: includes `UINT_MAX` boundary.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-ullong.c`
- Purpose: unsigned long long conversion parameters.
- Symbols: includes both `UINT_MAX` and `ULLONG_MAX`; `length "ll"`.
- Risks/study: ensures cross-width cases in unsigned formatting.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-ulong.c`
- Purpose: unsigned long conversion parameterization (`length "l"`).
- Risks/study: `ULONG_MAX` architecture dependence is covered.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton-ushort.c`
- Purpose: unsigned short conversion parameters.
- Symbols: `REF_VAL(v) ((v)&0xffff)`, `length "h"`, overflow values above `USHRT_MAX`.
- Risks/study: tests truncating length modifier correctness.

### `sources/base-system/glibc/stdio-common/tst-printf-format-skeleton.c`
- Purpose: core generator for exhaustive printf-format test records and execution.
- Important symbols/config: flag sets (`- + space # 0`), width/precision table `wp`, `TST_PRINTF_DUPS`, optional `PREC`, conversion allowlists for `#`, `0`, precision.
- Dependencies: stdlib/stdio/string, `mcheck` (`mtrace`), glibc test-driver, wrapper-provided `printf_under_test`, type/macro contract from includer.
- Integration role: emits canonical record stream consumed by `tst-printf-format.awk`; all per-type/per-function tests are instantiations of this engine.
- Risks/study: combinatorial explosion (runtime-heavy), heavy reliance on awk post-processor normalizations, GNU extensions and manual format synthesis; contains `dladdr` stub optimization for faster mtrace.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-c.c`
- Purpose/integration: `snprintf` `%c` instantiation via `tst-printf-format-sn.h` + char skeleton; no local logic.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-char.c`
- Purpose/integration: `snprintf` signed-char instantiation; include composition only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-double.c`
- Purpose/integration: `snprintf` double instantiation; behavior inherited from wrapper+skeleton.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-int.c`
- Purpose/integration: `snprintf` int instantiation; no local symbols.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-ldouble.c`
- Purpose/integration: `snprintf` long-double instantiation; potentially heavy runtime due to skeleton settings.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-llong.c`
- Purpose/integration: `snprintf` long-long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-long.c`
- Purpose/integration: `snprintf` long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-s.c`
- Purpose/integration: `snprintf` `%s` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-short.c`
- Purpose/integration: `snprintf` short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-uchar.c`
- Purpose/integration: `snprintf` unsigned-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-uint.c`
- Purpose/integration: `snprintf` unsigned-int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-ullong.c`
- Purpose/integration: `snprintf` unsigned long long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-ulong.c`
- Purpose/integration: `snprintf` unsigned long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn-ushort.c`
- Purpose/integration: `snprintf` unsigned short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-sn.h`
- Purpose: wrapper for `snprintf` into guard buffer, then emits produced bytes.
- Symbols/config: same `support_next_to_fault` pattern as `s.h`, uses `snprintf(str, ntf.length, ...)`.
- Integration: used by all `...-sn-*` entrypoints.
- Risks/study: writes `result` bytes with `fwrite`; if `snprintf` truncates (result >= buffer length), this can over-read beyond actual NUL-terminated buffer content in test output path.

### `sources/base-system/glibc/stdio-common/tst-printf-format-uchar.sh`
- Purpose: driver for unsigned-char conversions (`o u x X`).
- Deps/integration: test binary + awk validator pipeline.
- Risks/study: simple loop; no AWK big-int precheck needed due to small range.

### `sources/base-system/glibc/stdio-common/tst-printf-format-uint.sh`
- Purpose: driver for unsigned-int conversions with AWK capability guard.
- Key config: tries `awk -M` then plain awk to ensure 32-bit max decimal exactness; exits `77` when unavailable.
- Integration: robustness layer before running conversion matrix.
- Risks/study: environment-dependent skip logic; catches gawk bignum warning edge.

### `sources/base-system/glibc/stdio-common/tst-printf-format-ullong.sh`
- Purpose: unsigned long long driver with 64-bit AWK exactness precheck.
- Config: validates decimal `18446744073709551615`.
- Risks/study: prevents false negatives from awk numeric limitations; may skip on limited awk builds.

### `sources/base-system/glibc/stdio-common/tst-printf-format-ulong.sh`
- Purpose: unsigned long driver; same 64-bit awk guard as ullong.
- Integration/risk: same as above, architecture-independent by checking max decimal range in awk.

### `sources/base-system/glibc/stdio-common/tst-printf-format-ushort.sh`
- Purpose: unsigned short driver (`o u x X`) without big-int precheck.
- Integration/risk: straightforward multi-format loop and aggregate status.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-c.c`
- Purpose/integration: `vprintf` `%c` instantiation (`tst-printf-format-v.h` + char skeleton); glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-char.c`
- Purpose/integration: `vprintf` signed-char instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-double.c`
- Purpose/integration: `vprintf` double instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-int.c`
- Purpose/integration: `vprintf` int instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-ldouble.c`
- Purpose/integration: `vprintf` long-double instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-llong.c`
- Purpose/integration: `vprintf` long-long instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-long.c`
- Purpose/integration: `vprintf` long instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-s.c`
- Purpose/integration: `vprintf` `%s` instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-short.c`
- Purpose/integration: `vprintf` short instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-uchar.c`
- Purpose/integration: `vprintf` unsigned-char instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-uint.c`
- Purpose/integration: `vprintf` unsigned-int instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-ullong.c`
- Purpose/integration: `vprintf` unsigned long long instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-ulong.c`
- Purpose/integration: `vprintf` unsigned long instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v-ushort.c`
- Purpose/integration: `vprintf` unsigned short instantiation; glue-only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-v.h`
- Purpose: implements variadic wrapper `printf_under_test` via `vprintf`.
- Symbols/deps: `va_list`, `<stdarg.h>`, `<stdio.h>`; error path logs `perror`.
- Integration: shared by all `...-v-*` tests.
- Risks/study: direct stdout output means harness assumes stream state is valid.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-c.c`
- Purpose/integration: `vasprintf` `%c` instantiation (`...-vas.h` + skeleton-c).

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-char.c`
- Purpose/integration: `vasprintf` signed-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-double.c`
- Purpose/integration: `vasprintf` double instantiation; sets `TIMEOUT (DEFAULT_TIMEOUT * 32)` before including wrapper/skeleton.
- Risk/study: explicit timeout expansion acknowledges heavy combinatorial/alloc cost.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-int.c`
- Purpose/integration: `vasprintf` int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-ldouble.c`
- Purpose/integration: `vasprintf` long-double instantiation with extra-large timeout (`*128`).
- Risks/study: indicates especially expensive path.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-llong.c`
- Purpose/integration: `vasprintf` long-long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-long.c`
- Purpose/integration: `vasprintf` long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-s.c`
- Purpose/integration: `vasprintf` `%s` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-short.c`
- Purpose/integration: `vasprintf` short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-uchar.c`
- Purpose/integration: `vasprintf` unsigned-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-uint.c`
- Purpose/integration: `vasprintf` unsigned-int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-ullong.c`
- Purpose/integration: `vasprintf` unsigned long long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-ulong.c`
- Purpose/integration: `vasprintf` unsigned long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas-ushort.c`
- Purpose/integration: `vasprintf` unsigned short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vas.h`
- Purpose: wrapper around `vasprintf`; writes allocated string to stdout then frees.
- Symbols/config: `printf_under_test` function, failure checks for `vasprintf`/`fwrite`, default `TIMEOUT (DEFAULT_TIMEOUT * 12)` unless overridden.
- Integration: used by all `...-vas-*` tests.
- Risks/study: allocation-heavy; timeout tuning suggests potential runtime pressure.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-c.c`
- Purpose/integration: `vdprintf` `%c` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-char.c`
- Purpose/integration: `vdprintf` signed-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-double.c`
- Purpose/integration: `vdprintf` double instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-int.c`
- Purpose/integration: `vdprintf` int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-ldouble.c`
- Purpose/integration: `vdprintf` long-double instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-llong.c`
- Purpose/integration: `vdprintf` long-long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-long.c`
- Purpose/integration: `vdprintf` long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-s.c`
- Purpose/integration: `vdprintf` `%s` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-short.c`
- Purpose/integration: `vdprintf` short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-uchar.c`
- Purpose/integration: `vdprintf` unsigned-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-uint.c`
- Purpose/integration: `vdprintf` unsigned-int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-ullong.c`
- Purpose/integration: `vdprintf` unsigned long long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-ulong.c`
- Purpose/integration: `vdprintf` unsigned long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd-ushort.c`
- Purpose/integration: `vdprintf` unsigned short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vd.h`
- Purpose: wrapper for `vdprintf` against `STDOUT_FILENO`.
- Key symbols/config: POSIX stream/fd synchronization dance (`fflush`, `lseek`, `vdprintf`, `fseek`), ESPIPE allowances for non-seekable outputs.
- Dependencies: `<errno.h>`, `<unistd.h>`, varargs.
- Integration: backs all `...-vd-*` tests to validate fd-based formatted output.
- Risks/study: subtle stream-position sync rules; tolerant ESPIPE paths are important for pipe-based test harnesses.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-c.c`
- Purpose/integration: `vfprintf` `%c` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-char.c`
- Purpose/integration: `vfprintf` signed-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-double.c`
- Purpose/integration: `vfprintf` double instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-int.c`
- Purpose/integration: `vfprintf` int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-ldouble.c`
- Purpose/integration: `vfprintf` long-double instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-llong.c`
- Purpose/integration: `vfprintf` long-long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-long.c`
- Purpose/integration: `vfprintf` long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-s.c`
- Purpose/integration: `vfprintf` `%s` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-short.c`
- Purpose/integration: `vfprintf` short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-uchar.c`
- Purpose/integration: `vfprintf` unsigned-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-uint.c`
- Purpose/integration: `vfprintf` unsigned-int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-ullong.c`
- Purpose/integration: `vfprintf` unsigned long long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-ulong.c`
- Purpose/integration: `vfprintf` unsigned long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf-ushort.c`
- Purpose/integration: `vfprintf` unsigned short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vf.h`
- Purpose: variadic wrapper around `vfprintf(stdout, ...)`.
- Deps/symbols: `va_list`, `<stdarg.h>`, `<stdio.h>`, `perror` on failure.
- Integration: shared by all `...-vf-*` tests.
- Risks/study: simple adapter; stream errors only surfaced by return<0.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-c.c`
- Purpose/integration: `vsprintf` `%c` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-char.c`
- Purpose/integration: `vsprintf` signed-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-double.c`
- Purpose/integration: `vsprintf` double instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-int.c`
- Purpose/integration: `vsprintf` int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-ldouble.c`
- Purpose/integration: `vsprintf` long-double instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-llong.c`
- Purpose/integration: `vsprintf` long-long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-long.c`
- Purpose/integration: `vsprintf` long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-s.c`
- Purpose/integration: `vsprintf` `%s` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-short.c`
- Purpose/integration: `vsprintf` short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-uchar.c`
- Purpose/integration: `vsprintf` unsigned-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-uint.c`
- Purpose/integration: `vsprintf` unsigned-int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-ullong.c`
- Purpose/integration: `vsprintf` unsigned long long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-ulong.c`
- Purpose/integration: `vsprintf` unsigned long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs-ushort.c`
- Purpose/integration: `vsprintf` unsigned short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vs.h`
- Purpose: wrapper for `vsprintf` into guard buffer then `fwrite` to stdout.
- Symbols/config: same `support_next_to_fault` lifecycle (`PREPARE`, destructor), `SPRINTF_BUFFER_SIZE`.
- Integration: base adapter for all `...-vs-*` tests.
- Risks/study: `vsprintf` is unbounded; guard allocation is used to expose overflow faults during stress cases.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-c.c`
- Purpose/integration: `vsnprintf` `%c` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-char.c`
- Purpose/integration: `vsnprintf` signed-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-double.c`
- Purpose/integration: `vsnprintf` double instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-int.c`
- Purpose/integration: `vsnprintf` int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-ldouble.c`
- Purpose/integration: `vsnprintf` long-double instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-llong.c`
- Purpose/integration: `vsnprintf` long-long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-long.c`
- Purpose/integration: `vsnprintf` long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-s.c`
- Purpose/integration: `vsnprintf` `%s` instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-short.c`
- Purpose/integration: `vsnprintf` short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-uchar.c`
- Purpose/integration: `vsnprintf` unsigned-char instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-uint.c`
- Purpose/integration: `vsnprintf` unsigned-int instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-ullong.c`
- Purpose/integration: `vsnprintf` unsigned long long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-ulong.c`
- Purpose/integration: `vsnprintf` unsigned long instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn-ushort.c`
- Purpose/integration: `vsnprintf` unsigned short instantiation glue.

### `sources/base-system/glibc/stdio-common/tst-printf-format-vsn.h`
- Purpose: wrapper around `vsnprintf` with guarded fixed-size buffer and stdout emission.
- Symbols/config: `support_next_to_fault` allocation, `result = vsnprintf(...)`, then `fwrite` of `result` bytes.
- Integration: shared by all `...-vsn-*` tests.
- Risks/study: same over-read risk as `sn.h` if returned length exceeds buffer length.

### `sources/base-system/glibc/stdio-common/tst-printf-format.awk`
- Purpose: oracle/normalizer comparing generated output records against awk `sprintf`-derived expectations.
- Important symbols/config: parses `prec:`, `val:`, `%...:` records; removes C length modifiers; inlines `*` width/precision args; contains targeted workarounds for awk quirks (`#` with oct/hex zero, Inf/NaN signs, `+`/space with zero precision, `%c` numeric/string ambiguity).
- Dependencies/integration: central validator for shell drivers and skeleton-produced records.
- Risks/study: intentionally complex compatibility layer; correctness hinges on these anomaly compensations and awk implementation behavior.

### `sources/base-system/glibc/stdio-common/tst-printf-format.sh`
- Purpose: dispatcher script choosing conversion-specific shell driver.
- Key logic: parses output target name into function-under-test (`xprintf`), conversion (`conv`), optional specifier, then execs `tst-printf-format-$conv.sh`.
- Integration: glue between make target naming convention and conversion test scripts.
- Risks/study: relies on strict target naming schema (`tst-printf-format-F-T[-S]`).

### `sources/base-system/glibc/stdio-common/tst-printf-fp-free.c`
- Purpose: regression test for bug 26214 (double-free path in `__printf_fp_l`).
- Key steps/deps: `mtrace`, write to `/dev/full`, large buffered stream and extreme format `"%-1000000.65536f"`, expects `fprintf` returns `-1`; uses `support/check.h`.
- Integration: focused memory-safety regression in stdio-common suite.
- Risks/study: depends on `/dev/full` behavior and malloc tracing availability.

### `sources/base-system/glibc/stdio-common/tst-printf-fp-leak.c`
- Purpose: regression for bug 26215 (leak in `__printf_fp_l`).
- Symbols/deps: `mtrace`, `/dev/full`, format `"%.65536f"`, expects failure; `support/check.h`.
- Integration: complementary memory-leak guard test.
- Risks/study: environment must provide `/dev/full`; leak detection is indirect via mtrace.

### `sources/base-system/glibc/stdio-common/tst-printf-intn-main.c`
- Purpose: comprehensive conformance/regression suite for new `%wN` / `%wfN` length modifiers and `intN_t`/`int_leastN_t`/`int_fastN_t` formatting.
- Important symbols/config: heavy macro harness (`CHECK_PRINTF`, `CHECK_PRINTF_ERR`), per-width test functions (`test_w8`, `test_wf8`, ... `test_wf64`), compile-warning suppression for older GCC, positional args, `%n`, truncation checks, invalid-N EINVAL checks.
- Dependencies/integration: parameterized by includer macros (`SNPRINTF`, `CHAR`, `L_`, etc.); uses `support/check.h`, `libc-diag.h`, `inttypes.h`; included by narrow/wide variants.
- Risks/study: dense and high-value semantic coverage; architecture assumptions guarded with `_Static_assert` and conditional branches for wide `int_fast*`.

### `sources/base-system/glibc/stdio-common/tst-printf-intn.c`
- Purpose: narrow-char instantiation of `tst-printf-intn-main.c`.
- Symbols/config: sets `SNPRINTF=snprintf`, `CHAR=char`, string-compare/strlen macros.
- Integration: compiles generic intN test logic into concrete narrow-string test binary.
- Risks/study: relies on main template for all substantive behavior.

### `sources/base-system/glibc/stdio-common/tst-printf-macro.c`
- Purpose: tests PRI* macro behavior for narrowing/truncation in formatted output (including binary `PRIb/PRIB` families).
- Symbols/config: `CHECK_PRINTF`, `_Static_assert` for `INT_FAST8_WIDTH`, GCC diagnostic gating for `%b/%B` recognition on older compilers.
- Dependencies/integration: `inttypes.h`, `support/check.h`, `libc-diag.h`.
- Risks/study: validates interaction between macro-expanded format strings and argument promotion/truncation; strong regression value for ABI/format macro definitions.

### `sources/base-system/glibc/stdio-common/tst-printf-oct.c`
- Purpose: targeted test of octal formatting with width, `#`, zero/left padding combinations.
- Symbols/deps: straightforward `sprintf` + `TEST_COMPARE_STRING`.
- Integration: small focused regression-style unit in broader printf suite.
- Risks/study: minimal surface but catches common flag-interaction bugs.

### `sources/base-system/glibc/stdio-common/tst-printf-round.c`
- Purpose: verifies floating-point rounding behavior across decimal and hex output under different `fesetround` modes.
- Important symbols/config: table-driven `dec_tests` and `hex_tests`; per-mode validators with multiple accepted hex outputs due to normalization alternatives; uses `FE_DOWNWARD/UPWARD/TOWARDZERO`.
- Dependencies/integration: `<fenv.h>`, `snprintf`, array utilities; integrated via legacy `test-skeleton.c`.
- Risks/study: platform-dependent fenv support paths; careful round-mode restore logic avoids cross-test contamination.

### `sources/base-system/glibc/stdio-common/tst-printf.c`
- Purpose: legacy broad-spectrum “corner-case” printf regression script-style test covering many specifiers/flags/width/precision/length behaviors.
- Important symbols/config: diagnostic suppression for intentional odd/invalid formats; helper functions `fmtchk`, `fmtst1chk`, `fmtst2chk`; subtests `rfg1/rfg2/rfg3`; includes stress cases with huge precision and `%hhn` overwrite check.
- Dependencies/integration: stdio/stdlib/string/float limits; uses old `test-skeleton.c`.
- Risks/study: intentionally permissive/noisy test with many historical quirks; useful for broad compatibility but harder to localize failures due to monolithic style.


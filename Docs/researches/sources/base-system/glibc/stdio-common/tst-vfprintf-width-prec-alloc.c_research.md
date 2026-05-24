# Research: sources/base-system/glibc/stdio-common/tst-vfprintf-width-prec-alloc.c

Source group: `group-002596-b7db24e6d060`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-int.c`
- Purpose: instantiates the generic scanf-format test skeleton for `vscanf` with `int` conversions.
- Important symbols/config: includes `tst-scanf-format-v.h` (defines `scanf_under_test`) and `tst-scanf-format-skeleton-int.c`.
- Dependencies/integration/risk: relies on shared skeleton contracts (`INPUT_ERROR`, test driver behavior); very low local logic risk, but high coupling to skeleton include-order semantics.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-ldouble.c`
- Purpose: `vscanf` test instantiation for `long double` conversions.
- Important symbols/config: `tst-scanf-format-v.h` + `tst-scanf-format-skeleton-ldouble.c`.
- Dependencies/integration/risk: compile-time composition only; risk is mostly from shared skeleton changes, not this wrapper.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-llong.c`
- Purpose: `vscanf` format coverage for `long long`.
- Important symbols/config: includes `tst-scanf-format-skeleton-llong.c` through shared harness.
- Dependencies/integration/risk: template-style test generation; sensitive to macro/API contract in skeleton headers.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-long.c`
- Purpose: `vscanf` format testing for `long`.
- Important symbols/config: `tst-scanf-format-v.h`, `tst-scanf-format-skeleton-long.c`.
- Dependencies/integration/risk: no standalone logic; regression detection depends entirely on common skeleton paths.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-short.c`
- Purpose: `vscanf` format testing for `short int`.
- Important symbols/config: includes `tst-scanf-format-skeleton-short.c`.
- Dependencies/integration/risk: wrapper-only; risk is accidental drift between skeleton variants.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-uchar.c`
- Purpose: `vscanf` format testing for `unsigned char`.
- Important symbols/config: includes `tst-scanf-format-skeleton-uchar.c`.
- Dependencies/integration/risk: compile-time harness composition; no local runtime complexity.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-uint.c`
- Purpose: `vscanf` format testing for `unsigned int`.
- Important symbols/config: includes `tst-scanf-format-skeleton-uint.c`.
- Dependencies/integration/risk: delegated behavior to skeleton + wrapper function in `tst-scanf-format-v.h`.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-ullong.c`
- Purpose: `vscanf` format testing for `unsigned long long`.
- Important symbols/config: includes `tst-scanf-format-skeleton-ullong.c`.
- Dependencies/integration/risk: same generated-test pattern; low local risk.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-ulong.c`
- Purpose: `vscanf` format testing for `unsigned long`.
- Important symbols/config: includes `tst-scanf-format-skeleton-ulong.c`.
- Dependencies/integration/risk: minimal file, strongly tied to generic skeleton contracts.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-ushort.c`
- Purpose: `vscanf` format testing for `unsigned short`.
- Important symbols/config: includes `tst-scanf-format-skeleton-ushort.c`.
- Dependencies/integration/risk: no custom code; risk limited to skeleton behavior.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v.h`
- Purpose: provides `scanf_under_test` adapter for `vscanf`-based test variants.
- Important symbols/config: `scanf_under_test(fmt, ...)`, `va_start/va_end`, maps `ferror(stdin)` to `INPUT_ERROR`, `EOF` to `INPUT_EOF`.
- Dependencies/integration: depends on constants from `tst-scanf-format-skeleton.h` and global `stdin` state.
- Risks/study notes: behavior depends on stream error flags; good point to inspect when EOF/error mapping regressions appear.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-c.c`
- Purpose: `vfscanf` test instantiation for `%c`-style conversions.
- Important symbols/config: includes `tst-scanf-format-vf.h` + `tst-scanf-format-skeleton-c.c`.
- Dependencies/integration/risk: wrapper test unit; runtime behavior comes from shared skeleton and wrapper.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-char.c`
- Purpose: `vfscanf` test wrapper for signed-char conversions.
- Important symbols/config: `tst-scanf-format-skeleton-char.c`.
- Dependencies/integration/risk: generated coverage, no unique algorithm.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-double.c`
- Purpose: `vfscanf` test wrapper for `double`.
- Important symbols/config: `tst-scanf-format-skeleton-double.c`.
- Dependencies/integration/risk: direct instantiation of common scanf-format test matrix.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-float.c`
- Purpose: `vfscanf` test wrapper for `float`.
- Important symbols/config: `tst-scanf-format-skeleton-float.c`.
- Dependencies/integration/risk: low local complexity.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-int.c`
- Purpose: `vfscanf` test wrapper for `int`.
- Important symbols/config: `tst-scanf-format-skeleton-int.c`.
- Dependencies/integration/risk: as above.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-ldouble.c`
- Purpose: `vfscanf` test wrapper for `long double`.
- Important symbols/config: `tst-scanf-format-skeleton-ldouble.c`.
- Dependencies/integration/risk: composition-only unit.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-llong.c`
- Purpose: `vfscanf` test wrapper for `long long`.
- Important symbols/config: `tst-scanf-format-skeleton-llong.c`.
- Dependencies/integration/risk: skeleton contract sensitive.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-long.c`
- Purpose: `vfscanf` test wrapper for `long`.
- Important symbols/config: `tst-scanf-format-skeleton-long.c`.
- Dependencies/integration/risk: no local decision logic.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-short.c`
- Purpose: `vfscanf` test wrapper for `short`.
- Important symbols/config: `tst-scanf-format-skeleton-short.c`.
- Dependencies/integration/risk: shared harness dependent.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-uchar.c`
- Purpose: `vfscanf` test wrapper for `unsigned char`.
- Important symbols/config: `tst-scanf-format-skeleton-uchar.c`.
- Dependencies/integration/risk: thin build-time instantiation.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-uint.c`
- Purpose: `vfscanf` test wrapper for `unsigned int`.
- Important symbols/config: `tst-scanf-format-skeleton-uint.c`.
- Dependencies/integration/risk: same pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-ullong.c`
- Purpose: `vfscanf` test wrapper for `unsigned long long`.
- Important symbols/config: `tst-scanf-format-skeleton-ullong.c`.
- Dependencies/integration/risk: same pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-ulong.c`
- Purpose: `vfscanf` test wrapper for `unsigned long`.
- Important symbols/config: `tst-scanf-format-skeleton-ulong.c`.
- Dependencies/integration/risk: same pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf-ushort.c`
- Purpose: `vfscanf` test wrapper for `unsigned short`.
- Important symbols/config: `tst-scanf-format-skeleton-ushort.c`.
- Dependencies/integration/risk: same pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vf.h`
- Purpose: wrapper exposing `scanf_under_test` via `vfscanf(stdin, ...)`.
- Important symbols/config: `scanf_under_test`, error normalization (`INPUT_ERROR`, `INPUT_EOF`), `va_list`.
- Dependencies/integration: depends on `stdin` and skeleton-level error constants.
- Risks/study notes: differs from `vscanf` only by explicit stream argument; useful for stream-specific regression isolation.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-c.c`
- Purpose: `vsscanf` test wrapper for `%c` conversion skeleton.
- Important symbols/config: includes `tst-scanf-format-vs.h` + `tst-scanf-format-skeleton-c.c`.
- Dependencies/integration/risk: relies on custom buffered input emulation in `vs.h`.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-char.c`
- Purpose: `vsscanf` test wrapper for signed-char conversions.
- Important symbols/config: includes `tst-scanf-format-skeleton-char.c`.
- Dependencies/integration/risk: generated unit, shared harness risk.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-double.c`
- Purpose: `vsscanf` wrapper for `double` conversion tests.
- Important symbols/config: includes `tst-scanf-format-skeleton-double.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-float.c`
- Purpose: `vsscanf` wrapper for `float` conversions.
- Important symbols/config: includes `tst-scanf-format-skeleton-float.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-int.c`
- Purpose: `vsscanf` wrapper for `int` conversions.
- Important symbols/config: includes `tst-scanf-format-skeleton-int.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-ldouble.c`
- Purpose: `vsscanf` wrapper for `long double`.
- Important symbols/config: includes `tst-scanf-format-skeleton-ldouble.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-llong.c`
- Purpose: `vsscanf` wrapper for `long long`.
- Important symbols/config: includes `tst-scanf-format-skeleton-llong.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-long.c`
- Purpose: `vsscanf` wrapper for `long`.
- Important symbols/config: includes `tst-scanf-format-skeleton-long.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-short.c`
- Purpose: `vsscanf` wrapper for `short`.
- Important symbols/config: includes `tst-scanf-format-skeleton-short.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-uchar.c`
- Purpose: `vsscanf` wrapper for `unsigned char`.
- Important symbols/config: includes `tst-scanf-format-skeleton-uchar.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-uint.c`
- Purpose: `vsscanf` wrapper for `unsigned int`.
- Important symbols/config: includes `tst-scanf-format-skeleton-uint.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-ullong.c`
- Purpose: `vsscanf` wrapper for `unsigned long long`.
- Important symbols/config: includes `tst-scanf-format-skeleton-ullong.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-ulong.c`
- Purpose: `vsscanf` wrapper for `unsigned long`.
- Important symbols/config: includes `tst-scanf-format-skeleton-ulong.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs-ushort.c`
- Purpose: `vsscanf` wrapper for `unsigned short`.
- Important symbols/config: includes `tst-scanf-format-skeleton-ushort.c`.
- Dependencies/integration/risk: same scaffold pattern.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-vs.h`
- Purpose: `vsscanf` adapter that assembles an input slice from test stream and scans it as a string.
- Important symbols/config: global `sscanf_buf`/`sscanf_buf_size`, destructor `scanf_under_test_fini`, dynamic growth via `xrealloc`, terminator condition `ch == ':'`, `ungetc` reinjection of delimiter.
- Dependencies/integration: uses harness hooks (`read_input`, `SIZE_CHUNK`, `INPUT_*`) and `support/support.h` allocator wrappers.
- Risks/study notes: delimiter-driven buffering is test-protocol-sensitive; correctness depends on preserving stdin state with `ungetc`.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-intn-main.c`
- Purpose: exhaustive scanf tests for GNU `%wN`/`%wfN` length modifiers across `intN_t`, `int_leastN_t`, `int_fastN_t`.
- Important symbols/config: macros `CHECK_SCANF1`, `CHECK_SCANF1N`, `CHECK_SCANF_ERR`; test groups `test_w8/.../test_wf64`; compile-time diagnostic suppression for older GCC.
- Dependencies/integration: parametrized by `SSCANF`, `STRLEN`, `L_` (from narrow/wide wrappers); uses glibc support test macros and `errno` checks for invalid `N`.
- Risks/study notes: architecture-conditional paths (`INT_FAST*_MAX`) are critical for portability; includes explicit invalid-format behavior assertions (`EINVAL`) that guard parser robustness.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-intn.c`
- Purpose: narrow-string instantiation of `tst-scanf-intn-main.c`.
- Important symbols/config: `#define SSCANF sscanf`, `STRLEN strlen`, `L_(C) C`.
- Dependencies/integration/risk: compile-time specialization pattern; wide variant expected elsewhere.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-nan.c`
- Purpose: validates scanf parsing rules for `nan`, `nan()`, and `nan(payload)` forms.
- Important symbols/config: `CHECK_SCANF_RET` macro; explicit valid/partially valid/invalid case matrix.
- Dependencies/integration: `sscanf` with `%f/%lf/%Lf` conversions and return-value semantics.
- Risks/study notes: tightly captures tokenizer edge behavior (dangling parens, spaces/dots in payload, width truncation).

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-round.c`
- Purpose: regression test for negative floating parse rounding (bug 23280) under non-default rounding modes.
- Important symbols/config: `fesetround(FE_DOWNWARD/FE_UPWARD)`, compare `strtod` vs `sscanf("%lf")`.
- Dependencies/integration: `fenv.h` availability gates coverage with `#ifdef FE_*`.
- Risks/study notes: only checks `-0.1`; focused signal test, not full rounding-mode matrix.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-to_inpunct.c`
- Purpose: tests scanf digit mapping via locale `to_inpunct` (Persian digits in `fa_IR.UTF-8`).
- Important symbols/config: table `inputs[]` with UTF-8 Persian numerals; `%Id` GNU specifier.
- Dependencies/integration: `xsetlocale`, clang diagnostic suppression for `%I`.
- Risks/study notes: locale-dependent and encoding-sensitive; verifies localized digit ingestion, not formatting.

### FILE: `sources/base-system/glibc/stdio-common/tst-setvbuf1.c`
- Purpose: simple behavior test: set fully buffered `stderr`, verify observable output ordering.
- Important symbols/config: `setvbuf(stderr, NULL, _IOFBF, BUFSIZ)`, writes to stderr/stdout.
- Dependencies/integration: paired with `.expect` file for output order assertion.
- Risks/study notes: ordering check depends on buffering and test harness capture semantics.

### FILE: `sources/base-system/glibc/stdio-common/tst-setvbuf1.expect`
- Purpose: expected output oracle for `tst-setvbuf1`.
- Important symbols/config: stdout line appears before stderr line.
- Dependencies/integration/risk: strict textual comparator target; fragile to message text changes.

### FILE: `sources/base-system/glibc/stdio-common/tst-setvbuf2-ind.c`
- Purpose: builds `tst-setvbuf2.c` in “independent subprocess” mode.
- Important symbols/config: defines `INDEPENDENT_PART 1` before include.
- Dependencies/integration/risk: controls alternate entrypoint (`main`) path in shared source.

### FILE: `sources/base-system/glibc/stdio-common/tst-setvbuf2.c`
- Purpose: comprehensive `setvbuf` validation across stream kinds (stdin/stdout/stderr/fopen/fdopen), sources (file/pipe/fifo/pty/null), and buffer modes.
- Important symbols/config: enums for source/stream/config; helpers `prepare_test_file`, `open_test_stream`, `verify_*_buffered`, `do_second_part`, subprocess recursion with `execl(IND_PROC, ...)`; internal `FILE` fields (`_IO_*`) and `__fbufsize/__fpending`.
- Dependencies/integration: heavy use of glibc internals (`libio.h`, `stdio_ext.h`, `libioP` fields), support libs (`x*` wrappers, threads, tty, temp files), dual-build mode with `INDEPENDENT_PART`.
- Risks/study notes: high complexity and concurrency surface (helper threads, FIFOs, PTY termios); test intentionally glibc-specific and brittle to libio internals, but provides broad regression coverage.

### FILE: `sources/base-system/glibc/stdio-common/tst-sprintf-errno.c`
- Purpose: tests `%m` and `%#m` printf extensions for errno rendering.
- Important symbols/config: checks text and return lengths for multiple errno values and width/flag combinations.
- Dependencies/integration: GNU-vs-non-GNU behavior branches (`__GNU__`), warning suppression for unknown `%#m`.
- Risks/study notes: string expectations can vary across libc flavor/localization; this test encodes glibc’s intended semantics.

### FILE: `sources/base-system/glibc/stdio-common/tst-sprintf.c`
- Purpose: mixed regression tests for `sprintf` corner cases (precision 0 wide strings, giant width, positional/precision oddities, locale-sensitive bytes).
- Important symbols/config: large `SIZE` write length test, tricky formats with escaped `"` and huge numeric widths.
- Dependencies/integration: locale dependency (`de_DE.UTF-8`), diagnostics suppressed for intentional nonstandard format stress.
- Risks/study notes: includes memory-stress path and parser edge cases; good sentinel for format parser robustness.

### FILE: `sources/base-system/glibc/stdio-common/tst-sprintf2.c`
- Purpose: round-trip correctness tests for long-double hexadecimal `%La` formatting/parsing.
- Important symbols/config: `TEST(val)` macro does `snprintf("%LaL")` + `sscanf("%La")`, bitwise comparison for extended mantissa cases.
- Dependencies/integration: gated by `LDBL_MANT_DIG`; architecture-dependent constants.
- Risks/study notes: precision-sensitive and ABI-sensitive; validates exactness, not only approximate numeric equality.

### FILE: `sources/base-system/glibc/stdio-common/tst-sprintf3.c`
- Purpose: regression suite (bug 13941) for `%Lg` long-double formatting/parsing around hard rounding boundaries.
- Important symbols/config: `TEST_N(val,n)` and extensive literals near DBL edge regions.
- Dependencies/integration: conditional test sets by `LDBL_MANT_DIG`.
- Risks/study notes: catches subtle dtoa/atod regressions; heavy dependence on long-double representation.

### FILE: `sources/base-system/glibc/stdio-common/tst-sscanf.c`
- Purpose: broad sscanf/swscanf-compatible test corpus for numeric/string parsing, locale grouping, `%p`, `%n`, and bug 16618 overflow-crash regression.
- Important symbols/config: macro-parametrized (`CHAR`, `L`, `SSCANF`), arrays of expected values and format cases.
- Dependencies/integration: locale-sensitive branch (`en_US.ISO-8859-1`), reused by wide wrapper `tst-swscanf.c`.
- Risks/study notes: mixed historical behavior comments (OS differences) and many edge formats; high value as compatibility/regression anchor.

### FILE: `sources/base-system/glibc/stdio-common/tst-swprintf.c`
- Purpose: tests multibyte-to-wide `%s` precision/width handling in `swprintf` under `ja_JP.EUC-JP`.
- Important symbols/config: `CHECK` macro with expected lengths and exact wide output including halfwidth punctuation.
- Dependencies/integration: locale-dependent conversion behavior.
- Risks/study notes: strong encoding assumptions; useful for boundary behavior where precision cuts inside multibyte stream.

### FILE: `sources/base-system/glibc/stdio-common/tst-swscanf.c`
- Purpose: wide-character instantiation of `tst-sscanf.c`.
- Important symbols/config: `CHAR wchar_t`, `L(str) L##str`, `SSCANF swscanf`.
- Dependencies/integration/risk: shares all logic/data paths from included source, but via wide APIs.

### FILE: `sources/base-system/glibc/stdio-common/tst-tmpnam.c`
- Purpose: verifies `tmpnam(NULL)` ignores `TMPDIR` and uses `P_tmpdir`.
- Important symbols/config: sets env `TMPDIR=/usr`, validates returned prefix.
- Dependencies/integration: depends on `tmpnam` policy and `P_tmpdir` macro.
- Risks/study notes: security-wise `tmpnam` is legacy/insecure API, but test documents glibc behavior contract.

### FILE: `sources/base-system/glibc/stdio-common/tst-unbputc.c`
- Purpose: tiny test program emitting two chars to `stderr`.
- Important symbols/config: `putc('1',stderr); putc('2',stderr);`.
- Dependencies/integration: executed by shell harness `tst-unbputc.sh`.
- Risks/study notes: standalone output correctness only.

### FILE: `sources/base-system/glibc/stdio-common/tst-unbputc.sh`
- Purpose: harness script that runs `tst-unbputc`, captures stderr, compares exact bytes `12`.
- Important symbols/config: uses `${test_program_prefix}`, `${common_objpfx}`, `cmp`.
- Dependencies/integration: test runner environment arguments; exits nonzero on mismatch.
- Risks/study notes: shell portability and path assumptions matter more than C logic here.

### FILE: `sources/base-system/glibc/stdio-common/tst-ungetc-fflush.c`
- Purpose: regression coverage for `fflush` on input streams after `ungetc` (bugs 5994/12799).
- Important symbols/config: temp file workflows, checks file offset (`lseek`) and post-flush read sequence.
- Dependencies/integration: support wrappers (`xfopen`, `create_temp_file`, `TEST_COMPARE`).
- Risks/study notes: validates subtle stream state transitions between pushback buffer and underlying fd position.

### FILE: `sources/base-system/glibc/stdio-common/tst-ungetc-leak.c`
- Purpose: leak check for `ungetc` on otherwise-unused `stdin`.
- Important symbols/config: `mtrace(); ungetc('y', stdin);`.
- Dependencies/integration: mcheck tracing + support test harness.
- Risks/study notes: test outcome may rely on external leak-check harness interpretation.

### FILE: `sources/base-system/glibc/stdio-common/tst-ungetc-nomem.c`
- Purpose: stress `ungetc` behavior under induced `malloc` failures.
- Important symbols/config: local `malloc` interposer with `fail` flag; staged pushback sequence asserting guaranteed first success and later EOF on growth failures.
- Dependencies/integration: `dlsym(RTLD_NEXT,"malloc")`, temp file block size usage, support macros.
- Risks/study notes: allocator interposition can be fragile; very valuable for OOM correctness and pushback-buffer resize logic.

### FILE: `sources/base-system/glibc/stdio-common/tst-ungetc.c`
- Purpose: baseline ungetc behavior tests (multi-pushback, EOF/feof interactions, fread interplay).
- Important symbols/config: temp file `"bla"` scenario and assertions around `getc/ungetc`.
- Dependencies/integration: support temp file/xstdio wrappers.
- Risks/study notes: checks standard semantics and historical bug surfaces with straightforward deterministic inputs.

### FILE: `sources/base-system/glibc/stdio-common/tst-unlockedio.c`
- Purpose: validates selected `*_unlocked` stdio APIs and edge parameter combinations.
- Important symbols/config: tests zero-size `fwrite_unlocked/fread_unlocked`, pointer side effects, `putc_unlocked/getc_unlocked`, explicit `flockfile/funlockfile`.
- Dependencies/integration: uses `test-skeleton` `PREPARE` hook to create temporary fd.
- Risks/study notes: includes intentionally weird argument expressions (floating literals, side effects); good guard against macro/ABI regressions.

### FILE: `sources/base-system/glibc/stdio-common/tst-vfprintf-mbs-prec.c`
- Purpose: deep validation of precision/width behavior when converting between multibyte and wide strings in `vfprintf`/`swprintf` paths.
- Important symbols/config: dynamic array helpers from `malloc/dynarray-skeleton.c`; random UTF-8-like generator; tests short/long strings, left/right justification, truncation at character boundaries.
- Dependencies/integration: locale setup (`de_DE.UTF-8`), support test harness and verbosity.
- Risks/study notes: excellent integration test for conversion boundary correctness; random data generation broadens coverage but still deterministic only per run seed defaults.

### FILE: `sources/base-system/glibc/stdio-common/tst-vfprintf-user-type.c`
- Purpose: tests printf extension API for user-defined specifier `%P` with custom va_arg extraction.
- Important symbols/config: `register_printf_type`, `register_printf_specifier`, callbacks `my_va_arg_function`, `my_printf_function`, `my_arginfo_function`, precision interpreted as element count.
- Dependencies/integration: `printf.h` extension hooks, positional argument handling, both narrow and wide output checks.
- Risks/study notes: high-value for extension ABI behavior; disabled subtest notes known bug 21534.

### FILE: `sources/base-system/glibc/stdio-common/tst-vfprintf-width-i18n.c`
- Purpose: captures current width accounting behavior for grouped and translated digits across locales (`hi_IN`, `ps_AF`).
- Important symbols/config: `%I`, `%'`, `%f/%d`, `strfmon` comparisons and exact byte/character-length expectations.
- Dependencies/integration: locale data and GNU format extensions; clang warning suppression for `%I`.
- Risks/study notes: explicitly documents known inconsistencies (bugs 28943/28944), so expectation is status-quo, not idealized behavior.

### FILE: `sources/base-system/glibc/stdio-common/tst-vfprintf-width-prec-alloc.c`
- Purpose: ensures huge width/precision format values do not require huge address-space allocations.
- Important symbols/config: sets `RLIMIT_AS` to 200MB; `fprintf` to `/dev/null` with billion-scale widths/precisions.
- Dependencies/integration: runtime resource limit APIs.
- Risks/study notes: performance-sensitive; verifies return lengths and non-crashing behavior under constrained memory.

### FILE: `sources/base-system/glibc/stdio-common/tst-vfprintf-width-prec.c`
- Purpose: leak/failure-path test for large width+precision formatting in both `asprintf` and `swprintf`.
- Important symbols/config: `mtrace`, two-phase test (successful huge output then forced RLIMIT-induced failure), expects negative return on impossible precision.
- Dependencies/integration: `RLIMIT_AS`, wide-char formatting path.
- Risks/study notes: validates cleanup on allocation failure; strong regression guard for large-format memory management.

### FILE: `sources/base-system/glibc/stdio-common/tst-vfscanf-bz34008.c`
- Purpose: regression test for BZ #34008 (`vfscanf` `%Nmc` OOB write).
- Important symbols/config: `WIDTH 0x410`, `SCANFSTR "%1040mc"`, `mcheck_pedantic`, heap-allocated input and `%m` allocation target.
- Dependencies/integration: relies on scanf `%m` GNU extension; clang warning suppression.
- Risks/study notes: memory-safety focused; catches heap overwrite regressions in dynamic char-class conversion paths.

### FILE: `sources/base-system/glibc/stdio-common/tst-wc-printf.c`
- Purpose: smoke test for `%S` and `%C` legacy wide-character output through `printf`.
- Important symbols/config: defines `_GNU_SOURCE`; uses `wchar_t` buffer `"81"`.
- Dependencies/integration: checks GNU compatibility behavior.
- Risks/study notes: mainly legacy interface sanity; little strict validation beyond execution output.

### FILE: `sources/base-system/glibc/stdio-common/tstdiomisc.c`
- Purpose: mixed stdio regression suite covering scanf quirks, `%p` null formatting, and NaN/Inf text rendering across narrow/wide and long-double forms.
- Important symbols/config: functions `t1`, `t2`, `t3`, `F`; many diagnostic suppressions for intentional format-corner tests.
- Dependencies/integration: uses direct `main` (not support driver), relies on exact string spellings (`nan`, `inf`, sign/case variants).
- Risks/study notes: broad but brittle; exercises many historical behavior contracts in one binary.

### FILE: `sources/base-system/glibc/stdio-common/tstgetln.c`
- Purpose: line-reading test program for `getline`, reporting buffer growth and read lengths.
- Important symbols/config: loop on `getline(&buf,&size,stdin)` and raw `fwrite` echo.
- Dependencies/integration: paired with fixed input file; clang suppression for `%Z` size format extensions.
- Risks/study notes: useful for realloc-growth and newline-handling behavior; output format is harness-sensitive.

### FILE: `sources/base-system/glibc/stdio-common/tstgetln.input`
- Purpose: input corpus for `tstgetln` with long lines and short terminal line.
- Important symbols/config: very long `x...`, longer `y...`, final `z`.
- Dependencies/integration/risk: crafted to force `getline` buffer resizing; no code logic.

### FILE: `sources/base-system/glibc/stdio-common/tstscanf.c`
- Purpose: legacy comprehensive scanf/fscanf integration test with stdin/scripted input, field widths, scansets, pipes, floating/infinity parsing, and assorted regressions.
- Important symbols/config: sequential “Test 1..13” sections, optional `-opipe`/`-ipipe` modes, multiple exact-value assertions.
- Dependencies/integration: paired with `tstscanf.input`; uses `popen`, `fgets`, `fscanf`, `sscanf`.
- Risks/study notes: monolithic and stateful; good end-to-end confidence but can be hard to localize failures.

### FILE: `sources/base-system/glibc/stdio-common/tstscanf.input`
- Purpose: fixture input for `tstscanf` multi-phase fscanf parsing tests.
- Important symbols/config: numeric+string lines designed to exercise mixed tokenization patterns.
- Dependencies/integration/risk: directly consumed by `tstscanf` test flow.

### FILE: `sources/base-system/glibc/stdio-common/vfprintf-internal.c`
- Purpose: core implementation of glibc internal `vfprintf`/`vfwprintf` engine (parsing flags/width/precision/modifiers, argument fetch, formatting, buffering, positional handling, locale/grouping).
- Important symbols/config: major macros (`ARGCHECK`, `PARSE_FLOAT_VA_ARG*`, jump-table parser), `Xprintf_buffer` path, positional path `printf_positional`, `%wN/%wfN` modifier handling, locale-aware grouping/outdigits, custom-specifier hooks.
- Dependencies/integration: deeply tied to libio (`libioP.h`), locale internals, scratch buffers, printf extension tables, shared fragment `vfprintf-process-arg.c`; compiled for narrow and wide modes via macros.
- Risks/study notes: high-complexity, performance-critical, security-sensitive parser/formatter; key study zones are jump-table state machine, positional arg typing/fetch, and integer/float conversion branches.

### FILE: `sources/base-system/glibc/stdio-common/vfprintf-process-arg.c`
- Purpose: shared included fragment implementing per-specifier argument processing for both standard and positional `vfprintf` paths.
- Important symbols/config: labels for `%d/%u/%o/%x/%b/%p/%n/%m/%c/%s/%C`, numeric formatting/padding/grouping, `%n` fortify checks, wide/narrow conversion branches.
- Dependencies/integration: included twice by `vfprintf-internal.c` with different `process_arg_*` macros; relies on surrounding locals (`buf`, `width`, `prec`, flags, locale/grouping data).
- Risks/study notes: include-fragment style increases coupling and refactor risk; correctness of padding/precision/sign/grouping interactions is central to many tests in this work item.

### FILE: `sources/base-system/glibc/stdio-common/vfprintf.c`
- Purpose: thin exported wrapper binding public `vfprintf` symbols to `__vfprintf_internal`.
- Important symbols/config: `__vfprintf(fp,format,ap)` calls internal with `mode_flags=0`; alias definitions for `_IO_vfprintf` and `vfprintf`.
- Dependencies/integration: symbol/ABI glue with libio alias macros.
- Risks/study notes: minimal logic; failures here are usually linkage/symbol-versioning issues, not formatting behavior bugs.


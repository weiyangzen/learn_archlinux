# Research: sources/base-system/glibc/setjmp/tst-setjmp-static.c

Source group: `group-002576-d5ad2654abd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/setjmp/Makefile`
- **Purpose:** Build/test orchestration for the `setjmp` subdir in glibc.
- **Important symbols/config:** `headers`, `routines`, `tests`, `tests-static`, `tests-internal`, `gen-as-const-headers += jmp_buf-macros.sym`, `routines_no_fortify += longjmp`, `CFLAGS-bug269-setjmp.c += $(no-fortify-source)`.
- **Dependencies:** Global glibc build system via `../Makeconfig` and `../Rules`; `$(libm)` required by `tst-setjmp-fp`.
- **Integration role:** Declares ABI-facing sources plus validation coverage; explicitly adjusts fortify behavior for longjmp-sensitive tests/routines.
- **Risks/study notes:** Fortify interaction is delicate around intentional stack manipulation and non-local jumps; generated macro header is part of ABI layout validation pipeline.

### `sources/base-system/glibc/setjmp/Versions`
- **Purpose:** Version-script entries for exported `setjmp/longjmp` family symbols.
- **Important symbols/config:** `GLIBC_2.0` exports `_longjmp`, `__sigsetjmp`, `_setjmp`, `longjmp`, `setjmp`.
- **Dependencies:** glibc symbol versioning/linker scripts.
- **Integration role:** Preserves historical ABI contracts for libc consumers.
- **Risks/study notes:** Any symbol movement/renaming here is ABI-breaking; private/public boundary must stay aligned with aliases in C sources.

### `sources/base-system/glibc/setjmp/__longjmp.c`
- **Purpose:** Stub fallback for low-level machine-dependent jump restore.
- **Important symbols/config:** `__longjmp(__jmp_buf env, int val)`, `__set_errno(ENOSYS)`, `stub_warning(longjmp)`.
- **Dependencies:** `<setjmp.h>`, errno machinery.
- **Integration role:** Placeholder when arch-specific `__longjmp` is absent.
- **Risks/study notes:** Function cannot report failure and does not actually jump; safe only as build-time stub, not runtime-capable implementation.

### `sources/base-system/glibc/setjmp/bsd-_setjmp.c`
- **Purpose:** BSD `_setjmp` entry point stub mapping to `__sigsetjmp(env, 0)`.
- **Important symbols/config:** `_setjmp`, `libc_hidden_def(_setjmp)`, explicit comment that C impl is usually incorrect without tail-call.
- **Dependencies:** `__sigsetjmp`, glibc symbol visibility macros.
- **Integration role:** Compatibility shim for BSD-style API naming.
- **Risks/study notes:** Non-tail-call may save wrong frame context; real ports should provide arch/asm path.

### `sources/base-system/glibc/setjmp/bsd-setjmp.c`
- **Purpose:** BSD `setjmp` entry point stub mapping to `__sigsetjmp(env, 1)`.
- **Important symbols/config:** `setjmp (jmp_buf env)` after `#undef setjmp`.
- **Dependencies:** `__sigsetjmp`.
- **Integration role:** Compatibility frontend for behavior that saves signal mask.
- **Risks/study notes:** Same tail-call caveat as `_setjmp` stub; can be semantically wrong if used as final implementation.

### `sources/base-system/glibc/setjmp/bug269-setjmp.c`
- **Purpose:** Regression test for Bugzilla #269 involving stack reuse plus repeated `setjmp/longjmp` and `_setjmp/_longjmp`.
- **Important symbols/config:** Global `buf1`, `buf2`, `g_counter`; `f()` manipulates VLAs and nested jump paths; pass criteria on `way_point1/2`, `g_counter`, `counter`.
- **Dependencies:** glibc test harness via `../test-skeleton.c`.
- **Integration role:** Guards against mis-handling of reallocated stack frames and mixed jump APIs.
- **Risks/study notes:** Intentionally “stack-messing” behavior; build disables fortify for this test to avoid expected fortify aborts.

### `sources/base-system/glibc/setjmp/jmp-unwind.c`
- **Purpose:** Stub for `_longjmp_unwind`, hook to run cleanups while unwinding across frames.
- **Important symbols/config:** `_longjmp_unwind (jmp_buf env, int val)` empty body.
- **Dependencies:** Called by higher-level `__libc_siglongjmp`.
- **Integration role:** Extension point for platform/runtime-specific cleanup semantics.
- **Risks/study notes:** Empty stub means no cleanup handling in fallback path; correctness depends on arch/runtime overrides.

### `sources/base-system/glibc/setjmp/jmp_buf-macros.sym`
- **Purpose:** Generate constant macros describing `jmp_buf`/`sigjmp_buf` layout.
- **Important symbols/config:** `JMP_BUF_SIZE`, `JMP_BUF_ALIGN`, `SIGJMP_BUF_SIZE`, `SIGJMP_BUF_ALIGN`, offsets for `__mask_was_saved` and `__saved_mask`.
- **Dependencies:** `setjmp.h`, `stddef.h`, glibc `gen-as-const-headers`.
- **Integration role:** Feeds compile-time layout checks (`tst-setjmp-check.c`) and prevents ABI drift.
- **Risks/study notes:** Any struct layout change must update generated expectations consistently across build artifacts.

### `sources/base-system/glibc/setjmp/jmpbug.c`
- **Purpose:** Historical runtime test for `setjmp` vs `alloca` interaction (notably sparc bug exposure).
- **Important symbols/config:** `test(int x)` stores in local array, calls `alloca`, then `longjmp`; verifies local value survives expected semantics.
- **Dependencies:** `<alloca.h>`, standard I/O.
- **Integration role:** Stress test for stack frame handling correctness under dynamic stack allocation.
- **Risks/study notes:** Architecture/compiler optimization sensitivity; useful for spotting frame-pointer/stack restoration regressions.

### `sources/base-system/glibc/setjmp/longjmp.c`
- **Purpose:** Core libc-level `siglongjmp/longjmp` flow.
- **Important symbols/config:** `__libc_siglongjmp`, calls `_longjmp_unwind`, conditionally restores signal mask via `__sigprocmask`, then delegates to `__longjmp(env[0].__jmpbuf, val ?: 1)`; aliasing with `_longjmp`, `longjmp`, `siglongjmp`, optional `__libc_longjmp`.
- **Dependencies:** `setjmpP.h` internals, signal APIs, arch-specific `__longjmp`.
- **Integration role:** Central policy layer between POSIX-visible APIs and machine-dependent state restore.
- **Risks/study notes:** Correctness hinges on jmp_buf internals and mask flag; cleanup + mask restore ordering is semantically important.

### `sources/base-system/glibc/setjmp/setjmp.c`
- **Purpose:** Stub implementation of `__libc_sigsetjmp`.
- **Important symbols/config:** Calls `__sigjmp_save(env, savemask)`, sets `errno=ENOSYS`, returns `0`; `weak_alias(__libc_sigsetjmp, __sigsetjmp)`, `stub_warning(__sigsetjmp)`.
- **Dependencies:** `__sigjmp_save`, errno.
- **Integration role:** Fallback frontend for saving mask metadata before machine-specific context save.
- **Risks/study notes:** Stub does not persist full execution context; runtime-safe behavior requires arch-specific real setjmp path.

### `sources/base-system/glibc/setjmp/setjmp.h`
- **Purpose:** Public API/type contract for ISO/POSIX/BSD non-local jump interfaces.
- **Important symbols/config:** `jmp_buf`/`sigjmp_buf` as `struct __jmp_buf_tag[1]`; declarations for `setjmp`, `__sigsetjmp`, `_setjmp`, `longjmp`, `_longjmp`, `siglongjmp`; macro redirects `setjmp(env)` to `_setjmp(env)` in this header; optional fortify include `bits/setjmp2.h`; C23 macro `__STDC_VERSION_SETJMP_H__`.
- **Dependencies:** `features.h`, `bits/setjmp.h`, `bits/types/struct___jmp_buf_tag.h`, optionally fortify headers.
- **Integration role:** Front-door ABI header consumed by all libc users; feature-test macros shape visible API.
- **Risks/study notes:** Macro/function duality of `setjmp` is subtle; internal struct exposure via typedef makes layout stability critical.

### `sources/base-system/glibc/setjmp/sigjmp.c`
- **Purpose:** Save signal-mask state metadata for `sigsetjmp`.
- **Important symbols/config:** `__sigjmp_save(sigjmp_buf env, int savemask)` sets `__mask_was_saved` and captures `__saved_mask` via `__sigprocmask(SIG_BLOCK, NULL, ...)`.
- **Dependencies:** signal subsystem, `setjmpP.h`.
- **Integration role:** Shared helper used before actual context capture.
- **Risks/study notes:** Uses `SIG_BLOCK` with null set as a read-current-mask idiom; return value always `0` to match macro semantics.

### `sources/base-system/glibc/setjmp/tst-setjmp-check.c`
- **Purpose:** Compile-time ABI/layout verification of jump buffer sizes, alignment, and member offsets.
- **Important symbols/config:** `_Static_assert` helpers `TEST_SIZE`, `TEST_ALIGN`, `TEST_OFFSET`; includes generated `jmp_buf-macros.h`.
- **Dependencies:** Generated constants from `jmp_buf-macros.sym`.
- **Integration role:** Detects accidental ABI/layout regressions during build.
- **Risks/study notes:** Fails at compile time, so highly effective guard; depends on correctness of generation step and includes.

### `sources/base-system/glibc/setjmp/tst-setjmp-fp.c`
- **Purpose:** Verifies `setjmp/longjmp` do not restore floating-point environment bits tested here (rounding mode and exception flags remain as changed).
- **Important symbols/config:** Conditional tests on `FE_TONEAREST`, `FE_TOWARDZERO`, `FE_INVALID`; uses `fesetround`, `feraiseexcept`, `fetestexcept`, `longjmp`.
- **Dependencies:** `<fenv.h>`, test skeleton, `libm` linkage.
- **Integration role:** Behavioral conformance test for FP-environment interaction.
- **Risks/study notes:** Hardware/libm-dependent feature availability; test is resilient with skip-like messaging when operations unsupported.

### `sources/base-system/glibc/setjmp/tst-setjmp-static.c`
- **Purpose:** Static-build variant wrapper for `tst-setjmp`.
- **Important symbols/config:** Single include of `"tst-setjmp.c"`.
- **Dependencies:** Build system target `tests-static`.
- **Integration role:** Reuses test logic for static-linking coverage.
- **Risks/study notes:** Include-based reuse can hide compile-mode differences; but keeps behavioral parity with dynamic test.

### `sources/base-system/glibc/setjmp/tst-setjmp.c`
- **Purpose:** Functional test of `setjmp/longjmp` return-value semantics across macro `setjmp`, function `setjmp`, and `_setjmp`.
- **Important symbols/config:** Global `env`, `last_value`, `lose`; `jump()` noreturn wrapper; loops via successive `longjmp` values until 10.
- **Dependencies:** Standard I/O, test skeleton.
- **Integration role:** Core sanity coverage for API compatibility and legacy non-macro `setjmp` usage.
- **Risks/study notes:** Exercises both macro and symbol forms, which is important given header macro redefinitions and ABI aliases.

### `sources/base-system/glibc/setjmp/tst-sigsetjmp.c`
- **Purpose:** Regression test for BZ #15493 around `sigsetjmp(savemask=0)` and signal-mask behavior after `siglongjmp`.
- **Important symbols/config:** Initializes empty mask, sets `SIGUSR1`, jumps back, then checks membership.
- **Dependencies:** signal APIs, setjmp APIs, test skeleton.
- **Integration role:** Ensures no unintended signal-mask restoration when `savemask` is zero.
- **Risks/study notes:** Semantics are subtle: expected result here is that modified mask state persists across jump for this usage pattern.


# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-shared-enforced-abort.c

Source group: `group-003064-45112a4307a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-preload-override.c`
- **Purpose:** Defines a GCS test variant for `LD_PRELOAD` + override scenario.
- **Key symbols/config:** `#define TEST_GCS_EXPECT_ENABLED 1`, then includes [`tst-gcs-skeleton.c`]( /home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-skeleton.c ).
- **Dependencies:** Entire behavior comes from `tst-gcs-skeleton.c` and `tst-gcs-helper.h`.
- **Integration role:** Thin compile-time specialization; expected outcome is “GCS enabled”.
- **Risks:** Real test semantics are external; this file alone cannot verify preload mechanics.
- **Study notes:** Pattern indicates glibc test matrix via macro+include reuse.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-shared-disabled.c`
- **Purpose:** Shared-object GCS test variant expecting disabled state.
- **Key symbols/config:** `TEST_GCS_EXPECT_ENABLED 0` + include of `tst-gcs-shared.c`.
- **Dependencies:** `tst-gcs-shared.c`, linked test modules (`fun1`, `fun3`).
- **Integration role:** Negative-path test in shared-library GCS policy matrix.
- **Risks:** Coverage depends on build/runtime flags not visible here.
- **Study notes:** Same source reused for multiple policy outcomes.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-shared-enforced-abort.c`
- **Purpose:** Shared-object GCS enforced variant expecting enabled state (likely abort-policy scenario).
- **Key symbols/config:** `TEST_GCS_EXPECT_ENABLED 1`; includes `tst-gcs-shared.c`.
- **Dependencies:** Shared test harness and helper APIs.
- **Integration role:** Positive-path enforcement case in GCS shared-object tests.
- **Risks:** “abort” behavior is implied by filename; not encoded in this translation unit.
- **Study notes:** File naming carries scenario identity; macro carries pass criterion.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-shared-optional.c`
- **Purpose:** Shared-object optional-policy variant expecting GCS off.
- **Key symbols/config:** `TEST_GCS_EXPECT_ENABLED 0`; includes `tst-gcs-shared.c`.
- **Dependencies:** Shared harness + helper.
- **Integration role:** Optional-policy branch in GCS enablement matrix.
- **Risks:** Optionality source (ELF notes/env/loader policy) is outside this file.
- **Study notes:** Confirms test-suite strategy: one logic file, many macro-instantiated cases.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-shared-override.c`
- **Purpose:** Shared-object override variant expecting GCS on.
- **Key symbols/config:** `TEST_GCS_EXPECT_ENABLED 1`; includes `tst-gcs-shared.c`.
- **Dependencies:** Core shared harness.
- **Integration role:** Override-path positive test complementing disabled/optional variants.
- **Risks:** Override mechanism details are external and should be traced in test driver/build rules.
- **Study notes:** Macro-controlled expectation separates scenario setup from assertion logic.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-shared.c`
- **Purpose:** Core AArch64 GCS shared-library test logic.
- **Key symbols/config:** `do_test`, `TEST_GCS_EXPECT_ENABLED`, `getauxval(AT_HWCAP)`, `HWCAP_GCS`, `__check_gcs_status()`, `fun1()`, `fun3()`, `FAIL_UNSUPPORTED`, `TEST_VERIFY`.
- **Dependencies:** `tst-gcs-helper.h`; external test modules (`tst-gcs-mod1.c`, `tst-gcs-mod3.c`); glibc test framework via `<support/test-driver.c>`.
- **Integration role:** Validates runtime GCS state, skips when CPU/kernel unsupported, then executes cross-DSO functions to exercise shared-module path.
- **Risks:** Depends on hardware/kernel feature flags and external modules; typo in comment suggests minor editorial debt only.
- **Study notes:** Good entry point for understanding glibc’s AArch64 GCS runtime checks and test skip semantics.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-skeleton.c`
- **Purpose:** Generic reusable GCS test skeleton with status printout.
- **Key symbols/config:** `TEST_GCS_EXPECT_ENABLED`, `__check_gcs_status`, `puts("GCS enabled"/"GCS not enabled")`, `TEST_VERIFY`.
- **Dependencies:** `tst-gcs-helper.h`, test-driver.
- **Integration role:** Base harness included by multiple tiny scenario files; centralizes skip/check/report behavior.
- **Risks:** Scenario setup is external; this file only asserts resulting state.
- **Study notes:** Useful minimal harness for new GCS scenario instantiations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-unlock-static.c`
- **Purpose:** Builds a GCS “unlock” static variant by macro specialization.
- **Key symbols/config:** `#define GCS_SHOULD_UNLOCK` then include `tst-gcs-lock.c`.
- **Dependencies:** `tst-gcs-lock.c` (not provided).
- **Integration role:** Likely static-link or static-policy flavor of lock/unlock GCS tests.
- **Risks:** Behavior opaque without included file; “static” distinction inferred from filename only.
- **Study notes:** Mirrors glibc’s common pattern: policy macro controls shared implementation.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-unlock.c`
- **Purpose:** Non-static unlock variant of GCS lock test logic.
- **Key symbols/config:** `GCS_SHOULD_UNLOCK` + include `tst-gcs-lock.c`.
- **Dependencies:** `tst-gcs-lock.c`.
- **Integration role:** Complements static variant to cover unlock behavior across link/runtime modes.
- **Risks:** Cannot inspect unlock mechanics from this file alone.
- **Study notes:** Compare against lock/default variants in repo to map full matrix.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-tlsdesc-pac-mod.c`
- **Purpose:** Test module (`.so`) used to exercise TLSDESC slow path under unwinding/PAC conditions (BZ 32612).
- **Key symbols/config:** `_Thread_local int foo;`, `_Thread_local int foobar[1000];`, `bar()` writes `foo=1`.
- **Dependencies:** Loaded by main test via `dlopen`; relies on TLS runtime.
- **Integration role:** Large TLS object is designed to force dynamic TLSDESC handling (`_dl_tlsdesc_dynamic`) when symbol is accessed.
- **Risks:** Assumption about triggering slow path may be architecture/runtime dependent.
- **Study notes:** Keep paired with `tst-tlsdesc-pac.c`; alone it only provides stimulus.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-tlsdesc-pac.c`
- **Purpose:** Main test for unwinding through TLSDESC-related allocation path on AArch64.
- **Key symbols/config:** Custom `malloc(size_t)` calls `_Unwind_Backtrace`, returns `calloc`; `xdlopen("tst-tlsdesc-pac-mod.so")`; `xdlsym("bar")`; executes `bar`.
- **Dependencies:** `<unwind.h>`, `<support/xdlfcn.h>`, test driver; dynamically loaded module above.
- **Integration role:** Forces backtrace during allocator call potentially reached in dynamic TLS descriptor resolution to catch unwind/PAC regressions.
- **Risks:** Interposing `malloc` can affect unrelated allocations; assumes module access triggers the target path.
- **Study notes:** Key bug-probe mechanism is intentional reentrancy-sensitive `malloc` hook + unwind.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/ucontext-internal.h`
- **Purpose:** Internal constants/macros for AArch64 `ucontext`/register layout and alignment.
- **Key symbols/config:** `SP_ALIGN_SIZE`, `SP_ALIGN_MASK`, `SZREG`, `SZVREG`, arg-register counts, stack arg sizes, register offsets (`oX21`, `oFP`, `oLR`), GCS context constants (`GCS_MAGIC`, `GCS_CONTEXT_SIZE`, `oGCSPR`).
- **Dependencies:** Consumed by architecture-specific context save/restore and signal/unwind code.
- **Integration role:** Defines ABI-sensitive offsets used across assembly/C low-level runtime paths.
- **Risks:** Any mismatch with kernel/user ABI layouts causes severe corruption or unwind failures.
- **Study notes:** Treat as contract file; cross-check against generated symbols (`ucontext_i.sym`) and kernel headers.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/ucontext_i.sym`
- **Purpose:** Symbol-offset definition input used to generate assembler-visible constants for AArch64 signal/ucontext structures.
- **Key symbols/config:** `RT_SIGFRAME_*`, `UCONTEXT_*`, `STACK_*`, `oX0/oSP/oPC/oPSTATE/oEXTENSION`, FPSIMD offsets, `FPSIMD_MAGIC`.
- **Dependencies:** `<sys/ucontext.h>`, `<asm/sigcontext.h>`, `kernel_rt_sigframe.h`; build tooling that parses `.sym`.
- **Integration role:** Bridges C struct layouts into assembly-safe constants, avoiding hardcoded offsets.
- **Risks:** Header drift across kernel/libc versions can break assumptions if generation inputs mismatch runtime.
- **Study notes:** Central for signal trampoline/context assembly correctness.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/uw-sigframe.h`
- **Purpose:** AArch64 SFrame/libunwind fallback logic for decoding signal frames.
- **Key symbols/config:** Endian-specific syscall instruction constants (`MOVZ_X8_8B`, `SVC_0`), `MD_DECODE_SIGNAL_FRAME`, `aarch64_decode_signal_frame`, `MD_DETECT_OUTERMOST_FRAME`, `aarch64_detect_outermost_frame`.
- **Dependencies:** `signal.h`, `sys/ucontext.h`, `kernel_rt_sigframe.h`, unwind `frame` type and `_Unwind_Reason_Code`.
- **Integration role:** Detects `__kernel_rt_sigreturn` pattern, then restores `pc/sp/fp` from signal frame context for backtracing.
- **Risks:** Instruction-pattern matching is brittle if kernel trampoline encoding changes; alignment and frame-layout assumptions are strict.
- **Study notes:** Inspired by libgcc fallback; critical for reliable unwinding across signal handlers.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/vfork.S`
- **Purpose:** AArch64 assembly implementation of `__vfork`.
- **Key symbols/config:** Clears SME ZA state (`CALL_LIBC_ARM_ZA_DISABLE`), uses `clone` syscall with `CLONE_VM|CLONE_VFORK|SIGCHLD` (`0x4111`), syscall error check, child returns via `br x30` for GCS/BTI compatibility, aliases (`vfork`, `__libc_vfork`).
- **Dependencies:** `sysdep.h`, errno internals, kernel `clone` ABI, BTI/GCS behavior expectations.
- **Integration role:** Low-level process-creation primitive in libc, with architecture/security-feature-specific return behavior.
- **Risks:** ABI- and feature-sensitive assembly; wrong branch/return semantics can break BTI/GCS or parent/child control flow.
- **Study notes:** `br x30` comment is key: indirect return is deliberate for guarded control stack support.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/vltest.py`
- **Purpose:** Helper wrapper to set AArch64 SVE vector length (VL) before executing a child command.
- **Key symbols/config:** `AT_HWCAP`, `HWCAP_SVE`, `PR_SVE_SET_VL`, `PR_SVE_SET_VL_ONEXEC`, `PR_SVE_VL_INHERIT`; CLI `vl` choices `16..256 step 16`; `args` remainder passed to `execvp`.
- **Dependencies:** Python `argparse`, `ctypes` (`CDLL("libc.so.6")`), Linux `prctl`, child executable.
- **Integration role:** Test harness utility for reproducible SVE-VL-dependent glibc tests.
- **Risks:** No explicit `prctl` return-value/error handling; if no child args are supplied, `execvp(args.args[0], ...)` can fail.
- **Study notes:** Exit code `77` aligns with glibc “unsupported” convention; used as `test-wrapper` in examples.


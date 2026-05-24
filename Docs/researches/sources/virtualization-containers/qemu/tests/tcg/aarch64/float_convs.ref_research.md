# Research: sources/virtualization-containers/qemu/tests/tcg/aarch64/float_convs.ref

Source group: `group-036909-58870ca2e27f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/float_convs.ref`
- **Purpose:** Golden-reference output for float conversion tests (`f32 -> f64/i32/i64/u32/u64`) across four rounding modes.
- **Important data patterns:** Encodes expected numeric result plus FP exception flags (`OK`, `INEXACT`, `INVALID`), including NaN/Inf, subnormals, exact integers, and overflow/saturation boundaries.
- **Dependencies:** Consumed by a matching test driver that emits identically formatted lines; assumes IEEE-754 + AArch64 FP status behavior.
- **Integration role:** Regression oracle for QEMU TCG AArch64 conversion semantics and exception propagation.
- **Risks/study notes:** Very strict textual oracle; even benign formatting drift fails tests. Good file to map “which inputs should saturate vs raise INVALID” and signaling-NaN handling.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/float_madds.ref`
- **Purpose:** Expected results for fused multiply-add single-precision cases under all rounding modes.
- **Important data patterns:** Covers NaN payload/sign behavior, inf arithmetic, overflow/underflow/inexact, denormals, and permutation of operand order (`(i/j)` indices). Includes LP184149 regression cases.
- **Dependencies:** Paired with a runtime test binary that prints the same `op/res/flags` format.
- **Integration role:** High-sensitivity oracle for FMA semantics, exception flags, and rounding-mode-dependent last-bit differences.
- **Risks/study notes:** Dense and fragile; tiny codegen/softfloat changes can shift many lines. Useful to isolate rounding-mode deltas (notably near-subnormal and boundary products).

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/gcs.h`
- **Purpose:** Compatibility header + helpers for Guarded Control Stack (GCS) tests when libc/kernel headers lag.
- **Important symbols/config:** `PR_*_SHADOW_STACK_STATUS`, `PR_SHADOW_STACK_*` flags, `__NR_map_shadow_stack`, macros `enable_gcs`, `gcspr`, `gcsss1`, `gcsss2`.
- **Dependencies:** Linux `prctl`, syscall ABI, AArch64 system-register and `sys/sysl` instructions.
- **Integration role:** Shared infra for GCS test programs.
- **Risks/study notes:** `enable_gcs` is inline-asm syscall with hardcoded registers; ABI drift or non-Linux environment breaks quickly.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/gcspushm.c`
- **Purpose:** Tests `GCSPUSHM/GCSPOPM` behavior, including disabled-instruction and invalid-value faults.
- **Important symbols/config:** `GCSPUSHM`, `GCSPOPM`, SIGILL/SIGSEGV handlers validate `pc` and `si_code`.
- **Dependencies:** `gcs.h`, signal/ucontext semantics, GCS enabled with `PR_SHADOW_STACK_PUSH`.
- **Integration role:** Verifies instruction gating and architectural fault classification in emulation.
- **Risks/study notes:** Relies on exact instruction-address matching and handler PC advance (`+4`).

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/gcsss.c`
- **Purpose:** End-to-end test for switching shadow stacks (`GCSSS1/GCSSS2`) and token/cap invariants.
- **Important symbols/config:** `IN_PROGRESS`, `CAP`, `map_shadow_stack`, guard pages, recursive depth to consume full stack.
- **Dependencies:** `gcs.h`, `mmap/munmap`, direct syscall `__NR_map_shadow_stack`.
- **Integration role:** Validates stack swap protocol and metadata transitions.
- **Risks/study notes:** Assumes page size granularity and exact token layout; pointer arithmetic on `void *` is compiler-extension-dependent.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/gcsstr.c`
- **Purpose:** Tests `GCSSTR` store instruction success when enabled and `SEGV_CPERR` when disabled.
- **Important symbols/config:** Raw `.inst 0xd91f1c01`, SIGSEGV handler checks faulting PC label.
- **Dependencies:** `gcs.h`, signal delivery semantics.
- **Integration role:** Instruction-permission regression test.
- **Risks/study notes:** Exits from signal handler; any unexpected non-fault path is treated as failure (`abort`).

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/lse2-fault.c`
- **Purpose:** Fault-behavior test for cross-page load near page end with second page `PROT_NONE`.
- **Important symbols/config:** Shared mapping via `shmget/shmat`, `mprotect` second page, load from `page_end - 6`.
- **Dependencies:** SysV SHM APIs; memory protection behavior.
- **Integration role:** Targets LSE2/parallel memory path correctness in translated execution.
- **Risks/study notes:** Uses GNU pointer arithmetic on `void *`; behavior assumes page is zero-filled on first page.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/mte-1.c`
- **Purpose:** Basic MTE pass-path smoke test (tag generation, subtraction, store/load allocation tag).
- **Important symbols/config:** `irg`, `subp`, `stg`, `ldg`; `PR_MTE_TCF_NONE`.
- **Dependencies:** `mte.h` helper and MTE-capable environment.
- **Integration role:** Confirms nominal tag operations without enforced faulting.
- **Risks/study notes:** Fails hard via `assert`; no skip path if hardware/kernel lacks support (helper exits).

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/mte-2.c`
- **Purpose:** Synchronous MTE fault test.
- **Important symbols/config:** `PR_MTE_TCF_SYNC`, expects `SEGV_MTESERR` on mismatched tagged pointer store.
- **Dependencies:** `mte.h`, SIGSEGV handling.
- **Integration role:** Validates sync tag-check exception path.
- **Risks/study notes:** Depends on deterministic signal code and immediate fault timing.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/mte-3.c`
- **Purpose:** Asynchronous MTE fault test.
- **Important symbols/config:** `PR_MTE_TCF_ASYNC`, expects `SEGV_MTEAERR`; loops after `yield` until fault delivered.
- **Dependencies:** `mte.h`, signal handling, async fault delivery model.
- **Integration role:** Checks delayed-fault behavior differences vs sync mode.
- **Risks/study notes:** Potential hang if async exception delivery is broken.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/mte-4.c`
- **Purpose:** Repeated tag set/check over multi-page buffer.
- **Important symbols/config:** `tagset` writes tags every 16 bytes; `tagcheck` reloads via `ldg` and validates equality.
- **Dependencies:** `mte.h`, page-sized `mmap` with `PROT_MTE`.
- **Integration role:** Coverage for repeated tag operations and consistency.
- **Risks/study notes:** Uses `void *` arithmetic extension.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/mte-5.c`
- **Purpose:** Fault on unaligned access crossing granules with mismatched tags.
- **Important symbols/config:** Sets two different granule tags, then `ldr` at `+12` crossing boundary; expects `SEGV_MTESERR`.
- **Dependencies:** `mte.h`, sync mode and signal handler.
- **Integration role:** Edge-case correctness for unaligned tagged accesses.
- **Risks/study notes:** Sensitive to granule size assumption (16 bytes).

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/mte-6.c`
- **Purpose:** MTE fault test on memory obtained via `sbrk` then `mprotect(PROT_MTE)`.
- **Important symbols/config:** Manual heap extension, tag mismatch store, expects sync `SEGV_MTESERR`.
- **Dependencies:** `mte.h`, `sbrk`, `mprotect`.
- **Integration role:** Confirms MTE behavior outside anonymous `mmap` helper path.
- **Risks/study notes:** `mprotect` alignment/length assumptions can vary by kernel/libc behavior.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/mte-7.c`
- **Purpose:** Regression for unaligned tagged store crossing page boundary (issue #403).
- **Important symbols/config:** `stz2g` to tag two granules, then unaligned `str` at `+0xffc`.
- **Dependencies:** `mte.h`, sync mode.
- **Integration role:** Ensures page-crossing/tag-check path is handled correctly.
- **Risks/study notes:** No explicit signal handler; failure is process crash.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/mte-8.c`
- **Purpose:** Linux-doc-style MTE usage example test.
- **Important symbols/config:** `HWCAP2_MTE` probe, `PR_SET_TAGGED_ADDR_CTRL`, `insert_random_tag`, `set_tag`.
- **Dependencies:** `<sys/auxv.h>`, `<sys/prctl.h>`, `mprotect(PROT_MTE)`.
- **Integration role:** Functional sanity for user-facing MTE enable/setup flow.
- **Risks/study notes:** Returns failure if MTE absent (not a skip), which may be intentional for target environments.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/mte.h`
- **Purpose:** Shared MTE compatibility definitions and setup helpers.
- **Important symbols/config:** fallback `PR_*`, `PROT_MTE`, `SEGV_MTE*`, `enable_mte()`, `alloc_mte_mem()`.
- **Dependencies:** Linux `prctl` + `mmap`.
- **Integration role:** Common test utility layer.
- **Risks/study notes:** Helper exits process on setup failure, so callers don’t manage recoverable errors.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/pauth-1.c`
- **Purpose:** Statistical sanity test that PAC changes pointers and key reset changes signatures.
- **Important symbols/config:** `pacdza`, `PR_PAC_RESET_KEYS`, threshold `perc > 0.95`.
- **Dependencies:** `prctl`, PAuth support.
- **Integration role:** Broad probabilistic regression for pointer-auth entropy/effectiveness.
- **Risks/study notes:** Probabilistic assertions can be flaky if implementation deviates in entropy model.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/pauth-2.c`
- **Purpose:** Tests valid/invalid `autda` decode behavior, with optional FEAT_FPAC SIGILL path.
- **Important symbols/config:** salt search loops, `auth2_insn` fault label, `get_pac_feature()`.
- **Dependencies:** `pauth.h`, signal handling, PAuth/FPAC feature encoding.
- **Integration role:** Core semantic test for auth success/failure and output bit patterns.
- **Risks/study notes:** Assumes 48-bit VA/TBI implications in comments; implementation-specific bit checks may need updates for new VA configs.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/pauth-4.c`
- **Purpose:** Tests AUTIA failure indication after single-bit corruption of PACed pointer.
- **Important symbols/config:** `pacia`, `autia`, `xpaci`, pass threshold `>95%`.
- **Dependencies:** `pauth.h`; skips when no PAuth or FPAC present.
- **Integration role:** Regression for failure-marking path in non-FPAC mode.
- **Risks/study notes:** Statistical threshold again introduces mild flake risk.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/pauth-5.c`
- **Purpose:** Tests nested `pacda` misuse and subsequent `autda` failure.
- **Important symbols/config:** Finds salt making non-zero auth; applies PAC to already PACed pointer; asserts final decode mismatch.
- **Dependencies:** `pauth.h`; skips for no PAuth/FPAC.
- **Integration role:** Negative-path correctness for malformed authenticated pointers.
- **Risks/study notes:** Relies on architecture-defined top-bit error signaling behavior.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/pauth.h`
- **Purpose:** PAuth feature-detection helper.
- **Important symbols/config:** `get_pac_feature()` reads `id_aa64isar1_el1` and `id_aa64isar2_el1` fields (`APA/API/APA3`).
- **Dependencies:** `getauxval(AT_HWCAP)` with `HWCAP_CPUID`, `mrs` access.
- **Integration role:** Gating logic for multiple pauth tests.
- **Risks/study notes:** Hard assert on CPUID availability.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/pcalign-a64.c`
- **Purpose:** Verifies misaligned branch target raises `SIGBUS`/`BUS_ADRALN`.
- **Important symbols/config:** Branch to `label+1`, handler checks `si_addr`.
- **Dependencies:** signal/ucontext behavior.
- **Integration role:** Exception-accuracy regression for PC alignment faults.
- **Risks/study notes:** Tight coupling to exact delivered signal semantics.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/semicall.h`
- **Purpose:** Tiny AArch64 semihosting helper.
- **Important symbols/config:** `__semi_call(type,arg0)` via `hlt 0xf000`, x0/x1 ABI.
- **Dependencies:** Semihosting trap handling in runtime/emulator.
- **Integration role:** Shared primitive for semihosting tests.
- **Risks/study notes:** Non-semihosting environments will trap/fail.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/sme-fmopa-1.c`
- **Purpose:** Validates SME floating outer-product producing 4x4 matrix of ones.
- **Important symbols/config:** `smstart/smstop`, `zero {za}`, `fmopa za1.s`, `mova` + `st1w`.
- **Dependencies:** SME-capable assembler/runtime.
- **Integration role:** Basic functional correctness for FMOPA + ZA tile access.
- **Risks/study notes:** No feature probe; unsupported systems may SIGILL.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/sme-fmopa-2.c`
- **Purpose:** Tests FMOPA behavior under FPCR `FZ=1, FZ16=0` with fp16 denormals.
- **Important symbols/config:** explicit `msr fpcr`, expected first word `0x2f7e0100`, rest zero.
- **Dependencies:** SME + FPCR semantics.
- **Integration role:** Precision/flush-mode regression for half-precision inputs in FMOPA path.
- **Risks/study notes:** Extremely value-specific oracle; sensitive to FPCR handling bugs.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/sme-fmopa-3.c`
- **Purpose:** FMOPA numeric regression with known float vector input.
- **Important symbols/config:** loads `[1,2,3,4]`, accumulates into ZA tile, compares first row against expected floats with tolerance.
- **Dependencies:** SME + libm (`fabsf`).
- **Integration role:** End-to-end arithmetic validation beyond trivial all-ones case.
- **Risks/study notes:** Only checks first 4 outputs; partial coverage by design.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/sme-outprod1.c`
- **Purpose:** Assembly-heavy variant of outer-product 1x1 test (`foo` in global asm).
- **Important symbols/config:** Manual function prologue/epilogue, FMOPA sequence, stores matrix to C buffer.
- **Dependencies:** SME assembler support and ABI correctness.
- **Integration role:** Validates integration of standalone asm function + C harness.
- **Risks/study notes:** Handwritten stack/frame management increases maintenance risk.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/sme-smopa-1.c`
- **Purpose:** Integer signed outer-product (`smopa za0.s`) correctness check.
- **Important symbols/config:** `index` vectors, compares 4x4 int matrix against fixed `cmp`.
- **Dependencies:** SME support.
- **Integration role:** Covers integer outer-product datapath, not just float FMOPA.
- **Risks/study notes:** Uses `.arch armv8-r+sme`; toolchain/target must accept profile.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/sme-smopa-2.c`
- **Purpose:** 64-bit (`za0.d`) signed outer-product variant.
- **Important symbols/config:** checks `rdsvl` width (`svl < 32` => skip), compares 4x4 `long` matrix.
- **Dependencies:** SME-i64 extension.
- **Integration role:** Extends SMOPA coverage to wider element sizes and vector-length constraints.
- **Risks/study notes:** `long` size/ABI assumptions are AArch64-friendly but still platform-sensitive.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/sve-ioctls.c`
- **Purpose:** Tests SVE vector-length `prctl` get/set flow.
- **Important symbols/config:** `PR_SVE_GET_VL`, repeated `PR_SVE_SET_VL` halving loop, lightweight `z0` asm exercise after each set.
- **Dependencies:** `HWCAP_SVE`, Linux SVE prctl interface.
- **Integration role:** Functional and gdbstub baseline for VL reconfiguration behavior.
- **Risks/study notes:** Prints diagnostics but limited post-set semantic checking.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/sve-str.c`
- **Purpose:** Verifies `str z0` writes exactly active VL bytes.
- **Important symbols/config:** loops over VL candidates (16..256), checks modified vs untouched buffer regions.
- **Dependencies:** `PR_SVE_SET_VL`, SVE store semantics.
- **Integration role:** Precise memory footprint test for vector register store.
- **Risks/study notes:** Assumes max tested VL 256 bytes; larger hardware VLs are not exercised here.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/sysregs.c`
- **Purpose:** Validates linux-user system register exposure: allowed fields, RAZ fields, and SIGILL on forbidden registers.
- **Important symbols/config:** masking macros `_m(...)`, `get_cpu_reg_check_mask/zero`, SIGILL handler with fail accounting.
- **Dependencies:** `HWCAP_CPUID`, signal/ucontext, inline `mrs`.
- **Integration role:** Security/correctness guard against leaking unexposed CPU feature bits.
- **Risks/study notes:** Hardcoded masks require updates as architectural exposure policy evolves.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/test-2150.c`
- **Purpose:** Minimal regression for issue #2150 involving AdvSIMD `sub v?.2d`.
- **Important symbols/config:** `movi` init then vector subtract.
- **Dependencies:** NEON/AdvSIMD decode+execute.
- **Integration role:** Crash/miscompile reproducer test.
- **Risks/study notes:** No assertions; pass criterion is “does not fault”.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/test-2248.c`
- **Purpose:** Regression for issue #2248 around mixed-width condition/shift/sign-extend sequence.
- **Important symbols/config:** `cset`, `csetm`, `lsr`, `sxtb`; expects `-1`.
- **Dependencies:** Correct flag propagation and register-width behavior.
- **Integration role:** Targets subtle TCG lowering/flags bug class.
- **Risks/study notes:** Single test vector; narrow but high-value.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/test-2375.c`
- **Purpose:** Regression for issue #2375 (`fjcvtzs` + FPCR FZ handling and flags).
- **Important symbols/config:** sets `fpcr` (`FZ=1`), converts denormal-like input, checks result and EQ flag-derived `cset`.
- **Dependencies:** FPCR control and `fjcvtzs` correctness.
- **Integration role:** Verifies FP conversion edge semantics and condition flag behavior.
- **Risks/study notes:** Highly instruction-specific; good canary for JIT helper mismatches.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/test-826.c`
- **Purpose:** Regression with SVE non-temporal loads and fault address correctness (issue #826 context).
- **Important symbols/config:** SIGSEGV handler checks `si_addr`, executes two `ldnt1h` forms.
- **Dependencies:** `mmap(PROT_NONE)`, SVE load fault behavior, ucontext PC skip.
- **Integration role:** Ensures precise fault address/reporting for SVE memory ops.
- **Risks/study notes:** Uses `void *` arithmetic extension and relies on signal restart pattern.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/test-aes.c`
- **Purpose:** AArch64 backend implementation hooks for shared AES test harness (`test-aes-main.c.inc`).
- **Important symbols/config:** Implements `test_SB_SR`, `test_MC`, `test_ISB_ISR`, `test_IMC` using `aese/aesmc/aesd/aesimc`; some combined-path helpers return `false` (unimplemented).
- **Dependencies:** AES ISA extension and shared multiarch test include.
- **Integration role:** Supplies architecture-specific primitives for cross-arch AES validation suite.
- **Risks/study notes:** Unimplemented combined tests may intentionally skip coverage; confirm harness treats `false` as skip/fail as expected.


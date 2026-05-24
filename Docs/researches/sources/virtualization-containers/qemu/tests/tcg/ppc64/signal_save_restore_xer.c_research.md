# Research: sources/virtualization-containers/qemu/tests/tcg/ppc64/signal_save_restore_xer.c

Source group: `group-036972-6eab254ac254`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/Makefile.target`
- **Purpose:** PPC64-specific TCG test build/run wiring, including CPU-feature gating and known-flaky test skips.
- **Important symbols/config:** `config-cc.mak` generated via `cc-option` probes (`-mcpu=power8`, `-mpower10`); `PPC64_TESTS`; per-target `CFLAGS`; `run-*` rules adding `QEMU_OPTS += -cpu POWER10`; explicit skips for `signals`/`threadcount` (+plugin variants).
- **Dependencies:** QEMU TCG test harness make macros (`skip-test`, `cc-option`), compiler support for POWER8/10 flags, QEMU CPU models.
- **Integration role:** Central manifest/dispatch for which PPC64 tests are built and under what emulated CPU/options.
- **Risks:** Skipped flaky tests can hide regressions; compiler-flag probing may differ across toolchains; disabling plugin output check for mem-access reduces validation depth.
- **Study notes:** Note ABI comment: function descriptors on ppc64 affect plugin symbol matching.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/bcdsub.c`
- **Purpose:** Validates `bcdsub.` instruction behavior (result and CR6 flags) across equal/gt/lt/invalid BCD cases.
- **Important symbols/config:** `TEST(...)` macro drives inline-asm execution and assertions; CR flag bits (`CRF_LT/GT/EQ/SO`); `BCDSUB(...)` uses builtin mnemonic or raw opcode fallback.
- **Dependencies:** PPC64 VSX/GPR move instructions, signal handling (`SIGABRT`), libc `assert`.
- **Integration role:** ISA-correctness test for decimal arithmetic and condition-code behavior in TCG.
- **Risks:** Heavy inline asm is sensitive to compiler/ABI details; invalid-data cases intentionally skip result-value checks (`UNDEF`) and only assert status.
- **Study notes:** Uses older instruction sequence intentionally to remain POWER8-compatible.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/byte_reverse.c`
- **Purpose:** Checks `brh`, `brw`, `brd` byte-reversal instructions against fixed expected outputs.
- **Important symbols/config:** Three inline asm ops on one `unsigned long` test value.
- **Dependencies:** POWER10 instruction support (enabled in Makefile), libc `assert`.
- **Integration role:** Small deterministic ISA sanity test for byte-reverse instructions.
- **Risks:** Assumes 64-bit `unsigned long` on target ABI.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/mffsce.c`
- **Purpose:** Verifies `mffsce` returns prior FPSCR state and clears exception-enable bits while preserving low control bits.
- **Important symbols/config:** `MTFSF`, `MFFS`, `MFFSCE` macros; FPSCR bit constants via `PPC_BIT_NR`.
- **Dependencies:** PPC floating-point status/control instructions, libc `assert`.
- **Integration role:** Checks nuanced FPSCR side effects in emulation.
- **Risks:** Bit-number mapping is easy to misread; behavior assumptions are instruction-semantics specific.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/mtfsf.c`
- **Purpose:** Tests `mtfsf` effects: setting `FI`, and deferred FP exception delivery (`SIGFPE`) for enabled invalid-op condition.
- **Important symbols/config:** `FPSCR_VE/VXSOFT/FI`; `sigfpe_handler`; `prctl(PR_SET_FPEXC, PR_FP_EXC_PRECISE)`.
- **Dependencies:** Linux `prctl`, POSIX signals, PPC FPSCR instructions.
- **Integration role:** Cross-checks exception-path behavior relevant to linux-user/VM consistency.
- **Risks:** Linux-specific control path; signal `si_code` expectation may vary if exception choice changes.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/non_signalling_xscv.c`
- **Purpose:** Ensures specific VSX scalar-conversion instructions handle SNaN patterns as expected (non-signalling/silencing edge behavior).
- **Important symbols/config:** `TEST(...)` macro runs instruction string (`xscvspdpn`, `xscvdpspn`) and asserts full 128-bit result.
- **Dependencies:** VSX register move/merge ops, libc `assert/printf`.
- **Integration role:** Targets NaN-corner semantics that commonly diverge in emulators.
- **Risks:** Exact payload/Infinity expectations are architecture-semantic edge cases and brittle across interpretation errors.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/signal_save_restore_xer.c`
- **Purpose:** Validates signal delivery/restoration of XER, including handler modifications persisting after return.
- **Important symbols/config:** XER bit masks (`SO/OV/CA/OV32/CA32`); `sigtrap_handler` edits `ucontext` (`nip += 4`, mutate `xer`).
- **Dependencies:** Linux/PPC `ucontext` layout (`sys/user.h`), `SIGTRAP`, SPR access (`mtspr/mfspr`).
- **Integration role:** ABI/runtime correctness test for register state save/restore in exception paths.
- **Risks:** Tightly coupled to kernel/user ABI structure and trap semantics.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/test-aes.c`
- **Purpose:** PPC64 implementation hooks for shared AES test harness (`test-aes-main.c.inc`) using vector crypto instructions.
- **Important symbols/config:** Endianness handling via `BIG_ENDIAN` and `bswap_le`; implemented callbacks (`test_SB_SR`, `test_SB_SR_MC_AK`, `test_ISB_ISR`, `test_ISB_ISR_AK_IMC`); unimplemented paths return `false` (`test_MC`, `test_IMC`, `test_ISB_ISR_IMC_AK`).
- **Dependencies:** Shared multiarch test include, VSX/VMX AES instructions (`vcipher*`, `vncipher*`, `vperm`).
- **Integration role:** Architecture-specific backend under common AES conformance tests.
- **Risks:** Partial callback coverage means some algorithm stages are intentionally not validated here.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/vector.c`
- **Purpose:** Tests vector extract-mask instructions (`vextractbm/hm/wm/dm/qm`) and endian-dependent bit ordering.
- **Important symbols/config:** `HOST_BIG_ENDIAN` branches for expected masks; vector typed literals and `vector __uint128_t`.
- **Dependencies:** Altivec/VSX vector types, `qemu/compiler.h`, libc `assert`.
- **Integration role:** Verifies POWER10 vector mask extraction semantics in TCG.
- **Risks:** Compiler/vector-extension support and endian expectations are portability-sensitive.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/vsx_f2i_nan.c`
- **Purpose:** Broad NaN-focused validation of VSX float-to-int vector conversions (f32/f64 to i/u32/i/u64).
- **Important symbols/config:** Macro-generated conversion helpers (`xvcvs*`/`xvcvdp*`), NaN-mask builders, logical combinators, lane-masking for f64→32-bit results, equality reducers via CR6 (`mfocrf`).
- **Dependencies:** VSX/Altivec instruction set, `HOST_BIG_ENDIAN`, `qemu/compiler.h`, stdio.
- **Integration role:** High-coverage semantic test for conversion correctness under mixed NaN/non-NaN lane patterns.
- **Risks:** Complex macro/asm matrix can hide subtle bugs; validates result equivalence property but not explicit FPSCR exception flags.

## `sources/virtualization-containers/qemu/tests/tcg/ppc64/xxspltw.c`
- **Purpose:** Validates `xxspltw` word-splat behavior for each immediate selector (0..3).
- **Important symbols/config:** Fixed word constants (`WORD_A..D`), `TEST(...)` macro, FPR-pair/VSR manipulation sequence.
- **Dependencies:** VSX instructions (`xxmrghd`, `xxspltw`, `xxswapd`), libc `assert/printf`.
- **Integration role:** Focused instruction-level correctness check with deterministic expected patterns.
- **Risks:** Relies on careful register movement conventions; union-based float/int transport can be fragile if compiler assumptions differ.


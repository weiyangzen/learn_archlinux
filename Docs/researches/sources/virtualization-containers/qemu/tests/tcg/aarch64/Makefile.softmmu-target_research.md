# Research: sources/virtualization-containers/qemu/tests/tcg/aarch64/Makefile.softmmu-target

Source group: `group-036908-80b4e1d1775c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/Makefile.softmmu-target`
- **Purpose:** Build and run AArch64 **system-mode** TCG tests (bare-metal style kernels loaded with `-kernel`).
- **Important symbols/configuration:** `AARCH64_SYSTEM_SRC`, `CRT_OBJS=boot.o`, custom linker script `kernel.ld`, `-nostdlib/-static`, feature probes in `config-cc.mak` for `-march=armv8.3-a` and `-march=armv8.5-a+memtag`, run presets like `QEMU_BASE_MACHINE`, EL2 machine config for `vtimer`, MTE-specific `QEMU_OPTS_WITH_MTE_ON`.
- **Dependencies:** Relies on shared minilib objects/includes (`MINILIB_OBJS`, `MINILIB_INC`), QEMU runner macros (`run-test`, `skip-test`), optional GDB/gdbstub support flags, compiler feature detection.
- **Integration role:** Adds tests to global `TESTS` and run jobs to `EXTRA_RUNS`; gates BTI/PAUTH/MTE variants by compiler/GDB capability to keep CI portable.
- **Risks:** Toolchain-dependent coverage (tests silently skipped when features missing), manual-only semiconsole paths are easy to overlook, record/replay test depends on deterministic `-icount` behavior.
- **Study notes:** Distinguish build-time feature gates (`CROSS_CC_HAS_*`) from run-time machine toggles (e.g., `mte=on`, `virtualization=on`); this file is the central map for system-test execution semantics.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/Makefile.target`
- **Purpose:** Define AArch64 **user-mode** TCG test set, feature-conditioned test inclusion, and special run rules.
- **Important symbols/configuration:** `AARCH64_TESTS` baseline + conditional additions (`dcpop`, `dcpodp`, `pauth-*`, `bti-*`, `mte-*`, `sve-ioctls`, SME/GCS/sysregs), compiler capability cache `config-cc.mak`, per-test `CFLAGS/LDFLAGS`, custom run hooks (`run-fcvt`, gdbstub runs).
- **Dependencies:** QEMU test harness macros (`run-test`, `diff-out`), optional `GDB` and `run-test.py`, assembly capability checks for SME, external reference files (e.g., `fcvt.ref`).
- **Integration role:** Primary aggregator that feeds `TESTS += $(AARCH64_TESTS)` and `EXTRA_RUNS`, controlling which architecture features are validated in CI.
- **Risks:** Large conditional matrix can hide regressions if host compiler/assembler lacks flags; some tests require very specific CPU feature combinations (`neoverse-v1` for pauth-4/5 behavior).
- **Study notes:** Use this file to understand why a test is present/absent in a run; it encodes the feature-to-test contract for AArch64 TCG.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/bti-1.c`
- **Purpose:** Validate BTI landing-pad acceptance/rejection for different branch types using inline asm and SIGILL recovery.
- **Important symbols/configuration:** `BTYPE_1/2/3` macros encode branch patterns (`br/blr`, register choice), BTI encodings (`hint #32/#34/#36/#38`), `skip2_sigill` advances PC by 8 to skip faulting pattern.
- **Dependencies:** `bti-crt.c.inc` minimal runtime + `signal_info`, Linux `ucontext_t` layout for PC/PSTATE modification.
- **Integration role:** One of BTI user tests enabled when BTI-capable compiler flags are available.
- **Risks:** Assumes fixed instruction width and specific fault point (`pc += 8`), tightly coupled to AArch64 signal context ABI.
- **Study notes:** The pass/fail model is “did fault cause skip or not” (`skipped ^ EXPECT`), making branch-type semantics explicit.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/bti-2.c`
- **Purpose:** BTI test variant that executes copied code from an mmap’d `PROT_BTI` page to verify runtime BTI memory protection behavior.
- **Important symbols/configuration:** Inline asm block labels `test_begin/test_end`, `PROT_BTI` fallback define, SA_SIGINFO handler mutating `ucontext_t`, dynamic call through `((int (*)(void))p)()`.
- **Dependencies:** libc/syscalls (`mmap`, `sigaction`, `memcpy`), Linux BTI page protection support, AArch64 signal frame.
- **Integration role:** Complements `bti-1` by testing BTI with executable memory attributes rather than only static text section behavior.
- **Risks:** Sensitive to linker/compiler symbol reference quirks (explicitly documented), ABI-specific context editing, platform differences in `PROT_BTI` availability.
- **Study notes:** The explicit `adr` workaround is key historical context for avoiding GOT/static-symbol resolution issues.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/bti-3.c`
- **Purpose:** Check BTI interaction with PACIASP (`hint #25`) and branch type constraints.
- **Important symbols/configuration:** Same signal-skip pattern as other BTI tests; `BTYPE_1/2/3` target PACIASP landing site; comment ties expectation to `SCTLR_EL1.BT0`.
- **Dependencies:** `bti-crt.c.inc`, AArch64 context/signal handling.
- **Integration role:** Focused regression test for BTI+PAUTH compatibility edge case.
- **Risks:** Architectural-state dependent assumptions (BT0 setting) may be subtle when debugging unexpected results.
- **Study notes:** Small but high-value semantic test: confirms PACIASP is invalid for one branch type while valid for others in this setup.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/bti-crt.c.inc`
- **Purpose:** Minimal BTI-safe runtime replacing normal libc startup/signal wrappers for tests that need controlled entry/ABI behavior.
- **Important symbols/configuration:** Custom `_start`, raw `exit` syscall via `svc #0`, `signal_info` using kernel-style `rt_sigaction` struct and syscall ABI registers.
- **Dependencies:** Linux AArch64 syscall numbers (`__NR_exit`, `__NR_rt_sigaction`), `<ucontext.h>`, kernel ABI expectations.
- **Integration role:** Shared include used by BTI tests to avoid libc-generated instructions that could interfere with BTI expectations before `main`.
- **Risks:** Hardcoded kernel ABI layout (`kernel_sigaction`) and register conventions; fragile if ABI assumptions drift.
- **Study notes:** This file is essential context for understanding why BTI tests bypass normal libc: deterministic control over startup and signal delivery.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/dcpodp.c`
- **Purpose:** Validate execution/fault behavior of `dc cvadp` (DCPODP feature) with valid and invalid addresses.
- **Important symbols/configuration:** `HWCAP2_DCPODP` gate via `getauxval(AT_HWCAP2)`, `should_fail` controls signal-handler expectation, SIGSEGV handler skips faulting instruction (`pc += 4`).
- **Dependencies:** Linux auxv/HWCAP2, signal/ucontext APIs, architecture instruction support.
- **Integration role:** Conditional feature test included only when build flags indicate ARMv8.5-level support (`dcpodp` wiring in Makefile).
- **Risks:** Relies on precise signal type and instruction size; if fault mode differs from expectation, test can false-fail.
- **Study notes:** Pattern mirrors many architectural fault tests: execute legal case first, then deliberate NULL case to confirm trap handling semantics.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/dcpop.c`
- **Purpose:** Validate `dc cvap` (DCPOP) instruction behavior using HWCAP gating plus deliberate fault path.
- **Important symbols/configuration:** `HWCAP_DCPOP` gate (`AT_HWCAP`), shared `should_fail` + SIGSEGV skip logic, legal/NULL operand sequence.
- **Dependencies:** Linux auxv/signal/ucontext, availability of DCPOP instruction.
- **Integration role:** Companion to `dcpodp.c`; together they cover adjacent cache maintenance features across architecture levels.
- **Risks:** Same ABI/fault-path sensitivity as `dcpodp`; behavior depends on environment accurately surfacing HWCAP bits.
- **Study notes:** Useful for comparing architectural feature probing strategy (`AT_HWCAP` vs `AT_HWCAP2`) in QEMU user tests.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/fcvt.ref`
- **Purpose:** Golden reference output for `fcvt` conversion test, covering extensive FP conversion cases and exception flags.
- **Important symbols/configuration:** Organized by rounding modes (nearest/up/down/zero), IEEE half precision and ARM alternative half precision modes, conversions among half/single/double/int64 with expected flags (`INVALID`, `OVERFLOW`, `UNDERFLOW`, `INEXACT`).
- **Dependencies:** Consumed by `run-fcvt` via `diff-out` in `Makefile.target`.
- **Integration role:** Defines correctness oracle for QEMU’s FP conversion and status-flag behavior; regression detector for tiny semantic changes.
- **Risks:** Very large static oracle is hard to manually audit; formatting-sensitive diffs can obscure semantic issues.
- **Study notes:** Best used as a taxonomy: NaN payload handling, boundary magnitudes, subnormals, rounding-direction deltas, and integer saturation behavior.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64/float_convd.ref`
- **Purpose:** Golden reference for double-origin conversion tests (`f64 -> f32/int32/int64/uint32/uint64`) across rounding modes.
- **Important symbols/configuration:** Per-input structured blocks reporting output value/bit pattern and exception status; explicitly captures signed/unsigned integer conversion outcomes and invalid cases.
- **Dependencies:** Used by a corresponding conversion test binary (not shown here) through output comparison in test harness.
- **Integration role:** Acts as precise expected-behavior contract for float conversion and exception semantics from double inputs.
- **Risks:** Like `fcvt.ref`, high maintenance and readability cost; duplicated cases can hide accidental drift unless diff tooling is careful.
- **Study notes:** Particularly useful for studying corner behavior: NaNs, infinities, max finite values, subnormal-to-zero transitions, and rounding-dependent one-ULP shifts.


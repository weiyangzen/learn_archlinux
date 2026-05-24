# Research: sources/virtualization-containers/qemu/tests/tcg/arm/Makefile.softmmu-target

Source group: `group-036915-92f06d02566f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/arm/Makefile.softmmu-target`
- **Purpose:** Build/run ARM **system-mode (SoftMMU)** TCG tests, including generic ARM system tests plus special cases (`armv6m-undef`, record/replay).
- **Important symbols/config:** `ARM_SRC`, `VPATH`, `CRT_OBJS=boot.o`, `LINK_SCRIPT=kernel.ld`, `QEMU_BASE_MACHINE=-M virt -cpu max`, `QEMU_OPTS` with semihosting; custom `run-test-armv6m-undef` uses `-M microbit`.
- **Dependencies:** Parent `tests/tcg/Makefile` macros (`run-test`, `skip-test`, `diff-out`), `arm/system` sources/linker scripts, minilib objects, GCC/libgcc, QEMU icount/rr support.
- **Integration role:** Populates `TESTS` and `EXTRA_RUNS`; extends common harness with ARM-specific build/run rules and record/replay coverage.
- **Risks:** Very config-sensitive flags (`-nostdlib`, static linking, CPU-specific asm); manual semiconsole tests are intentionally skipped in automation; `record.bin` is reused and can be clobbered.

## `sources/virtualization-containers/qemu/tests/tcg/arm/Makefile.target`
- **Purpose:** Build/run ARM **linux-user** TCG tests.
- **Important symbols/config:** `ARM_TESTS` list (`hello-arm`, `fcvt`, `pcalign-a32`, `commpage`, vector SHA tests); conditional semihosting block via `CONFIG_ARM_COMPATIBLE_SEMIHOSTING`; plugin guard via `CONFIG_PLUGIN`; compiler capability probe to `config-cc.mak`.
- **Dependencies:** Cross toolchain feature support (NEON/FP16 flags), libc/libm for some tests, parent test harness macros.
- **Integration role:** Registers ARM user-mode tests into global `TESTS`; `run-fcvt` enforces output stability with `fcvt.ref`.
- **Risks:** Coverage varies with build-time config; some targets override `CFLAGS` directly (not `+=`), which can unintentionally drop inherited flags if modified later.

## `sources/virtualization-containers/qemu/tests/tcg/arm/README`
- **Purpose:** Minimal directory note: these are ARM guest programs; explicitly documents `hello-arm` as inline-asm syscall hello-world.
- **Integration role:** Human orientation only; no build/runtime effect.
- **Risks:** Sparse documentation increases reliance on Makefiles/source for intent.
- **Study notes:** Treat as index stub, not authoritative behavior spec.

## `sources/virtualization-containers/qemu/tests/tcg/arm/commpage.c`
- **Purpose:** Validate emulation of ARM Linux commpage helper ABI (`kuser` helpers).
- **Important symbols/config:** Fixed commpage base `0xffff0f00`; helper offsets/macros (`ARM_KUSER_VERSION`, `GET_TLS`, `CMPXCHG`, `DMB`, `CMPXCHG64`); `fail_unless` abort macro.
- **Dependencies:** 32-bit ARM Linux helper-page ABI semantics, stdlib/stdio/stdint.
- **Integration role:** Runtime smoke/regression check that QEMU user-mode exposes key kernel helper behavior.
- **Risks:** Hard-coded ABI/version (`0x5`) and addresses make test intentionally strict and architecture-specific; barrier check is crash-only (does not verify ordering semantics).

## `sources/virtualization-containers/qemu/tests/tcg/arm/fcvt.c`
- **Purpose:** Exhaustive FP conversion testbed across single/double/half/int conversions, exception flags, rounding modes, and ARM Alternative Half Precision mode.
- **Important symbols/config:** Test vectors (`single_numbers`, `double_numbers`, `half_numbers`), rounding map (`round_flags`), flag reporting via `fetestexcept`, AHP enable via FPSCR/FPCR bit 26, arch-specific inline asm paths (`__arm__` vs AArch64).
- **Dependencies:** FPU ISA support (`-march=armv8.2-a+fp16`, NEON), `fenv.h` behavior, compiler inline-asm compatibility.
- **Integration role:** Generates deterministic textual trace for `run-fcvt` diff against `fcvt.ref`.
- **Risks:** Output is intentionally brittle to formatting/semantics changes; inline asm constraints and fallback conversions on `__arm__` can diverge by compiler/target details.

## `sources/virtualization-containers/qemu/tests/tcg/arm/fcvt.ref`
- **Purpose:** Golden output for `fcvt` regression comparison.
- **Important content:** Captures conversion result bits and IEEE exception flags across four rounding modes, then repeats after enabling ARM Alternative Half Precision.
- **Dependencies:** Exact stdout format from `fcvt.c`; stable guest FP behavior expected by QEMU test harness.
- **Integration role:** `run-fcvt` uses strict diff to detect FP semantic regressions.
- **Risks:** Extremely sensitive to any text/format/order drift; large fixture can obscure root cause unless narrowed by section (`Rounding ...`, conversion block headers).
- **Study notes:** Triage by first mismatch section; differences around NaN payloads, underflow, and rounding-direction edges are most informative.

## `sources/virtualization-containers/qemu/tests/tcg/arm/float_convd.ref`
- **Purpose:** Golden output for a double-conversion-focused FP test (double → single/int/uint across rounding modes).
- **Important content:** Structured per-input records with decoded value forms, converted outputs, and exception flag sets (`INVALID`, `OVERFLOW`, `UNDERFLOW`, `INEXACT`).
- **Dependencies:** Matching test binary output format and deterministic FP exception behavior.
- **Integration role:** Acts as oracle for conversion correctness and rounding-policy behavior in TCG.
- **Risks:** Same brittleness as other `.ref` files; especially sensitive to NaN handling, signed overflow saturation behavior, and tie-breaking under different rounding modes.
- **Study notes:** Useful companion to `fcvt.ref` when isolating regressions specifically in float64 conversion paths and integer-conversion edge semantics.


# Research: sources/virtualization-containers/qemu/tests/tcg/arm/float_convs.ref

Source group: `group-036916-47c0ca2df2fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/arm/float_convs.ref`
- **Purpose**: Golden/reference output for ARM TCG floating-point conversion tests (`f32 -> f64/i32/i64/u32/u64`) across all IEEE rounding modes.
- **Important symbols/config**:
  - Sections: `Rounding to nearest`, `upwards`, `downwards`, `to zero`.
  - Input classes: signaling/quiet NaNs, infinities, normals, subnormals, zero, extreme magnitudes.
  - Result flags: `OK`, `INVALID`, `INEXACT`, `OVERFLOW`, `UNDERFLOW` (in combinations).
- **Dependencies**: Consumed by a test harness that compares runtime output to this `.ref` text; relies on stable textual formatting and exact bit-pattern printouts.
- **Integration role**: Verifies QEMU ARM softfloat/TCG conversion behavior and exception flag propagation, including NaN payload handling and signed/unsigned integer edge behavior.
- **Risks/quirks**:
  - Some integer-conversion results are non-intuitive under `INVALID` (e.g., sentinel-like values such as `-2147483648`, `-1`, `1`), so downstream readers must treat flags as authoritative.
  - Exact text coupling makes tests brittle to formatting or diagnostic wording changes.
- **Study notes**:
  - Compare same operand across four rounding sections to isolate rounding-sensitive vs flag-only behavior.
  - Pay attention to sNaN (`...a00000`) vs qNaN (`...c00000`) differences and whether conversion to `f64` raises `INVALID`.

### `sources/virtualization-containers/qemu/tests/tcg/arm/float_madds.ref`
- **Purpose**: Golden output for fused multiply-add style single-precision tests (`a*b+c`) under multiple rounding modes and operand permutations.
- **Important symbols/config**:
  - Repeated triplets `(n/0..2)` indicate operand-order permutations for commutativity/association stress.
  - Covers NaN/Inf interactions, overflow/underflow boundaries, subnormal behavior, and signed zero.
  - Includes explicit regression marker `# LP184149`.
  - Flags exercised: `OK`, `INVALID`, `INEXACT`, `OVERFLOW`, `UNDERFLOW`.
- **Dependencies**: Paired with a generator/test binary that emits identical textual lines; depends on deterministic FP environment and exact formatting.
- **Integration role**: High-sensitivity oracle for ARM TCG FP datapath correctness, especially rounding-mode-specific low-bit differences and exception flag correctness.
- **Risks/quirks**:
  - Very long file with many near-duplicate lines; easy to miss meaningful 1-ULP deltas between rounding modes.
  - Any change in NaN canonicalization/payload policy can cause wide diff churn.
- **Study notes**:
  - Focus first on rows where only one hex LSB changes across rounding modes.
  - Regression block (`LP184149`) is likely a historically fragile denormal/subnormal corner and should be prioritized during bisects.

### `sources/virtualization-containers/qemu/tests/tcg/arm/hello-arm.c`
- **Purpose**: Minimal libc-free ARM program that performs raw syscalls to print `"Hello World\n"` and exit.
- **Important symbols/config**:
  - OABI-style syscall encoding via `swi` immediate:
    - `__NR_SYSCALL_BASE 0x900000`
    - `__NR_write`, `__NR_exit1`
  - Macro-generated syscall wrappers `_syscall0.._syscall5`; only `_syscall1(exit1)` and `_syscall3(write)` are instantiated.
  - Entry point is `_start`, not `main`.
- **Dependencies**: Requires ARM Linux syscall ABI semantics as emulated by QEMU/linux-user test setup; no standard library dependency at runtime.
- **Integration role**: Sanity/smoke test for ARM instruction execution and syscall path handling in emulation.
- **Risks/quirks**:
  - Hardcoded legacy syscall convention (`swi` immediate numbers) is ABI-sensitive and not portable.
  - Inline asm clobbers are minimal; unsuitable as general syscall wrapper library.
- **Study notes**:
  - Good reference for how tests avoid CRT/startup and directly validate emulated syscall behavior.

### `sources/virtualization-containers/qemu/tests/tcg/arm/pcalign-a32.c`
- **Purpose**: Tests behavior when branching (`bx`) to a deliberately misaligned ARM PC target.
- **Important symbols/config**:
  - Guard: `#ifdef __thumb__` hard-fails; test is ARM/A32-only.
  - Installs `SIGBUS` handler with `SA_SIGINFO`.
  - Handler asserts `si_code == BUS_ADRALN` and `si_addr == expected`.
  - Inline asm creates misaligned target via `adr ... + 2`, stores to `expected`, then `bx`.
- **Dependencies**: POSIX signals (`sigaction`, `siginfo_t`, `SIGBUS`) and platform support for alignment fault reporting.
- **Integration role**: Validates architectural exception semantics and QEMU delivery of alignment faults to guest/userland-visible signals.
- **Risks/quirks**:
  - ARMv8 note in file: behavior is “CONSTRAINED UNPREDICTABLE” (implementation may align and fall through), so success criteria intentionally include both fault and fallthrough.
  - Signal-code/address behavior can vary across kernels/hosts; test assumes Linux-style `BUS_ADRALN`.
- **Study notes**:
  - This is partly a “no-crash correctness” test on newer ARM rules, not a strict must-fault test.

### `sources/virtualization-containers/qemu/tests/tcg/arm/semicall.h`
- **Purpose**: Tiny ARM semihosting helper to issue supervisor calls with arguments in fixed registers.
- **Important symbols/config**:
  - Function: `uintptr_t __semi_call(uintptr_t type, uintptr_t arg0)`.
  - Register binding: `type -> r0`, `arg0 -> r1`.
  - Immediate differs by ISA mode:
    - Thumb: `svc 0xab`
    - ARM: `svc 0x123456`
- **Dependencies**:
  - Requires `uintptr_t` definition from includer (`<stdint.h>`/`<inttypes.h>` context).
  - Depends on toolchain support for GNU register asm constraints.
- **Integration role**: Shared helper for semihosting-oriented ARM TCG tests; centralizes ABI details of trap invocation.
- **Risks/quirks**:
  - Non-`static` function in a header can cause multiple-definition link errors if included in multiple translation units.
  - Register-fixed inline asm is compiler/ABI-sensitive.
- **Study notes**:
  - Key point is not the C signature but the exact `r0/r1 + svc-immediate` contract used by semihosting monitors/emulators.


# Research: sources/gaming/wine/libs/compiler-rt/lib/builtins/arm/aeabi_uidivmod.S

Source group: `group-020032-7e9489fa1d0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/compiler-rt/lib/builtins/arm/aeabi_idivmod.S`
- **Purpose**: ARM EABI wrapper for signed 32-bit division+remainder, returning quotient in `r0` and remainder in `r1` (struct return ABI form).
- **Important symbols/config**:
  - Entry: `__aeabi_idivmod` (aliased to `__rt_sdiv` on `_WIN32`).
  - Paths gated by `USE_THUMB_1`.
  - Uses `DEFINE_COMPILERRT_FUNCTION`, `DEFINE_CODE_STATE`, `SYMBOL_NAME`, `JMP`.
- **Dependencies**:
  - Thumb1 path calls `__divsi3`, recomputes remainder as `num - quot*denom`.
  - Non-Thumb1 path calls `__divmodsi4` with stack slot for remainder.
- **Integration role**: ABI-facing shim between compiler-generated EABI calls and compiler-rt internal divide routines.
- **Risks**:
  - Thumb1 path depends on multiply/subtract remainder reconstruction correctness.
  - Windows path swaps args before internal call; ABI mismatch risk if modified.
- **Study notes**: Compare with unsigned variant to see consistent ABI/stack contract patterns.

---

### `sources/gaming/wine/libs/compiler-rt/lib/builtins/arm/aeabi_ldivmod.S`
- **Purpose**: ARM EABI wrapper for signed 64-bit division+remainder.
- **Important symbols/config**:
  - Entry: `__aeabi_ldivmod` (aliased to `__rt_sdiv64` on `_WIN32`).
  - Saves `r6,lr`; allocates 16-byte stack frame; writes remainder pointer at `[sp]`.
- **Dependencies**:
  - Calls `__divmoddi4`.
  - Loads remainder low/high from `[sp,#8]` and `[sp,#12]` into `r2/r3`.
- **Integration role**: Presents EABI-required return register layout for `{quot64, rem64}` around internal helper.
- **Risks**:
  - Register shuffling under `_WIN32` is easy to break.
  - Stack layout is implicit and tightly coupled to callee expectations.
- **Study notes**: Mirrors `aeabi_uldivmod.S`; only signed/unsigned callee differs.

---

### `sources/gaming/wine/libs/compiler-rt/lib/builtins/arm/aeabi_uidivmod.S`
- **Purpose**: ARM EABI wrapper for unsigned 32-bit division+remainder.
- **Important symbols/config**:
  - Entry: `__aeabi_uidivmod` (aliased to `__rt_udiv` on `_WIN32`).
  - `USE_THUMB_1` has special fast path for `numerator < denominator`.
- **Dependencies**:
  - Thumb1: calls `__aeabi_uidiv`, computes remainder manually.
  - Non-Thumb1: calls `__udivmodsi4` with stack remainder outparam.
- **Integration role**: Front-door ABI function used by generated ARM EABI code for unsigned div/mod.
- **Risks**:
  - Thumb1 branch logic (`bcc`) and manual remainder arithmetic must stay aligned with quotient routine behavior.
  - Windows argument swap path is fragile.
- **Study notes**: Useful contrast with signed file: same wrapper shape, different divide primitive.

---

### `sources/gaming/wine/libs/compiler-rt/lib/builtins/arm/aeabi_uldivmod.S`
- **Purpose**: ARM EABI wrapper for unsigned 64-bit division+remainder.
- **Important symbols/config**:
  - Entry: `__aeabi_uldivmod` (aliased to `__rt_udiv64` on `_WIN32`).
  - Stack frame and `r6` usage match signed 64-bit wrapper.
- **Dependencies**:
  - Calls `__udivmoddi4`.
  - Remainder reloaded into `r2/r3` from local stack.
- **Integration role**: EABI adapter exposing unsigned 64-bit div/mod in expected calling/return convention.
- **Risks**:
  - Tight coupling to exact stack offsets and register conventions.
  - Mixed tabs/spaces and near-duplicate code increase maintenance error risk.
- **Study notes**: Nearly template-identical with `aeabi_ldivmod.S`; good candidate for paired review when changing ABI glue.

---

### `sources/gaming/wine/libs/compiler-rt/lib/builtins/arm/divmodsi4.S`
- **Purpose**: Core signed 32-bit divide+mod implementation (`__divmodsi4`).
- **Important symbols/config**:
  - Fast HW path under `__ARM_ARCH_EXT_IDIV__` uses `sdiv` + `mls`.
  - Software path computes signs, takes absolute values via bit tricks, calls unsigned core, reapplies signs.
  - Frame macros: `ESTABLISH_FRAME`, `CLEAR_FRAME_AND_RETURN`.
- **Dependencies**:
  - Software path depends on `__udivmodsi4`.
  - Uses `assembly.h` ABI/helper macros.
- **Integration role**: Fundamental arithmetic runtime primitive used by AEABI wrappers and potentially compiler-generated helper calls.
- **Risks**:
  - Divide-by-zero behavior differs by path: IDIV path returns `0` directly; software path inherits `__udivmodsi4` handling (`__aeabi_idiv0` on EABI).
  - Correctness around sign restoration and edge cases (`INT_MIN / -1`) relies on two’s-complement bit logic and downstream unsigned behavior.
- **Study notes**: This is the signed policy layer; unsigned implementation carries most long-division complexity.

---

### `sources/gaming/wine/libs/compiler-rt/lib/builtins/arm/udivmodsi4.S`
- **Purpose**: Core unsigned 32-bit divide+mod implementation (`__udivmodsi4`), with HW and software algorithms.
- **Important symbols/config**:
  - `__ARM_ARCH_EXT_IDIV__` fast path: `udiv` + `mls`.
  - Software path includes early exits (`divisor<1`, `==1`, `numerator<divisor`).
  - CLZ-accelerated alignment path under `__ARM_FEATURE_CLZ`.
  - `USE_THUMB_2` requires CLZ or UDIV (`#error` otherwise).
  - Macro-unrolled `block(31..0)` long-division core.
- **Dependencies**:
  - May branch to `__aeabi_idiv0` when `__ARM_EABI__` and divisor is zero.
  - Relies on fixed block instruction size assumptions (ARM vs THUMB) for computed jump target.
- **Integration role**: Base unsigned divider used directly and by signed wrapper (`__divmodsi4`), thus central to integer division runtime behavior.
- **Risks**:
  - Computed-branch offset math is architecture-mode sensitive; instruction-size changes can silently break flow.
  - Zero-divisor handling path is ABI-conditional; behavior differs outside EABI.
  - Highly tuned assembly is hard to modify safely without multi-mode testing.
- **Study notes**: Most critical file for correctness/perf; any refactor should preserve block size or redesign dispatch to avoid size-coupled jumps.


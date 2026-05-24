# Research: sources/base-system/glibc/sysdeps/m68k/coldfire/nofpu/sfp-machine.h

Source group: `group-002775-802e70342025`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/m68k/coldfire/nofpu/Implies`

**Purpose**
- Declares that this sysdeps variant depends on `ieee754/soft-fp`, i.e., software floating-point support is required for ColdFire `nofpu`.

**Important symbols/configuration**
- Single line: `ieee754/soft-fp` (sysdeps resolution input, not C code).

**Dependencies**
- Pulls in glibc soft-fp machinery (macro-based IEEE-754 emulation paths).

**Integration role**
- Ensures the `m68k/coldfire/nofpu` target composes with soft-fp implementations instead of hardware-FPU-specific paths.

**Risks**
- Build/behavior coupling to soft-fp conventions; if soft-fp internals change, this target inherits those changes directly.

**Study notes**
- Trace sysdeps selection order for ColdFire to confirm where this implication is applied relative to generic `m68k` and `ieee754` layers.

---

### `sources/base-system/glibc/sysdeps/m68k/coldfire/nofpu/sfp-machine.h`

**Purpose**
- Machine configuration header for glibc soft-fp on m68k ColdFire without FPU.
- Defines word sizes/types and selects macro “meat” implementations for mul/div/NAN behavior.

**Important symbols/configuration**
- Core word model:
  - `_FP_W_TYPE_SIZE 32`
  - `_FP_W_TYPE unsigned long`, `_FP_WS_TYPE signed long`, `_FP_I_TYPE long`
- Arithmetic backend selection:
  - `_FP_MUL_MEAT_{S,D,Q}` and `_FP_MUL_MEAT_DW_{S,D,Q}` use `_wide` helpers + `umul_ppmm`
  - `_FP_DIV_MEAT_S` uses loop variant; `D/Q` use `_udiv` variants
- NaN policy:
  - `_FP_NANFRAC_{S,D,Q}`, `_FP_NANSIGN_{S,D,Q}`
  - `_FP_KEEPNANFRACP 1`, `_FP_QNANNEGATEDP 0`
  - `_FP_CHOOSENAN(...)` custom chooser (comment says borrowed from PowerPC)
- Tininess mode:
  - `_FP_TININESS_AFTER_ROUNDING 0` (selects one soft-fp tininess-detection mode)

**Dependencies**
- Relies on soft-fp macro framework (`_FP_*` helpers/types/classes).
- Requires low-level integer multiply/divide helper macros like `umul_ppmm` and udiv-capable paths from glibc/GCC support headers.

**Integration role**
- Acts as the arch hook layer that binds generic soft-fp algorithms to ColdFire integer capabilities and ABI word layout.
- Directly controls correctness/perf characteristics of software float ops for `float/double/quad`.

**Risks**
- Type-width assumptions (`unsigned long == 32-bit`) are critical; ABI mismatch would corrupt FP emulation.
- NaN selection logic is explicitly “arbitrary”/borrowed; could diverge from preferred IEEE payload/signaling behavior expectations.
- Mixed div strategy (loop for S, udiv for D/Q) may create precision/performance asymmetries.

**Study notes**
- Verify `umul_ppmm`/udiv macro providers for this target and whether they map to efficient ColdFire sequences.
- Compare with nearby `m68k/*/sfp-machine.h` variants to understand intentional NaN/tininess policy differences.
- Confirm soft-fp’s interpretation of `_FP_TININESS_AFTER_ROUNDING` in the corresponding generic headers.


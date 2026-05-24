# Research: sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/s_nearbyintf.S

Source group: `group-003035-949ff949b5ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `s_fabs.S`
- **Purpose:** SPARC32+V9 assembly implementation of `fabs` for `double` (`__fabs`), returning absolute value via FPU.
- **Important symbols/config:** `ENTRY/END (__fabs)`, `libm_alias_double (__fabs, fabs)`.
- **Dependencies:** `sysdep.h` (ABI/macros), `math_ldbl_opt.h` (long-double compatibility hooks), `libm-alias-double.h` (public aliasing/versioned symbol plumbing).
- **Integration role:** Architecture-specific fast path under glibc `sysdeps`; feeds the exported `fabs` symbol for this target.
- **Risks:** Relies on stack slot offsets (`%sp+72/%sp+76`) and SPARC calling convention correctness; very low algorithmic risk (`fabsd` is direct hardware op).
- **Study notes:** Integer arg regs `%o0/%o1` are staged to memory then loaded as `%f0` (`ldd`), then `fabsd` in delay slot of `retl`.

### `s_isnan.S`
- **Purpose:** SPARC32 V9 `isnan` for `double` (`__isnan`) using integer bit-manipulation instead of FP compare.
- **Important symbols/config:** `hidden_def (__isnan)`, `weak_alias (__isnan, isnan)`, optional `compat_symbol` exports for `__isnanl/isnanl` under `LONG_DOUBLE_COMPAT`.
- **Dependencies:** `sysdep.h`, `math_ldbl_opt.h`; libc/libm symbol-version infrastructure.
- **Integration role:** Core NaN predicate implementation used by libc/libm symbol layers on this arch.
- **Risks:** Bit-twiddling is compact but non-obvious; correctness depends on IEEE-754 layout assumptions and SPARC register packing.
- **Study notes:** Builds `0x7ff00000<<32` threshold, normalizes sign away, subtracts from encoded value, then shifts sign bit of result to yield boolean.

### `s_llrint.S`
- **Purpose:** `llrint(double)` implementation (`__llrint`) using “add/subtract large constant” rounding trick and FP-to-int64 conversion.
- **Important symbols/config:** `TWO_FIFTYTWO` (`2^52`), `ZERO`, `SIGN_BIT`; uses VIS-era ops (`for`, `fand`, conditional FP moves).
- **Dependencies:** `sysdep.h`, `math_ldbl_opt.h`, `libm-alias-double.h`; SPARC FPU instructions (`fdtox`).
- **Integration role:** Arch-optimized libm integer-round conversion respecting current FP rounding mode.
- **Risks:** Corner-case behavior for NaN/Inf/out-of-range depends on FPU exception/status semantics; highly ABI- and ISA-specific.
- **Study notes:** Synthesizes signed bias (`±2^52`) based on sign, performs bias add/sub to round, restores sign bit, then `fdtox` to 64-bit integer.

### `s_llrintf.S`
- **Purpose:** `llrintf(float)` (`__llrintf`) using single-precision variant of the same rounding strategy.
- **Important symbols/config:** `TWO_TWENTYTHREE` (`2^23`), `ZERO`, `SIGN_BIT`; final conversion via `fstox`.
- **Dependencies:** `sysdep.h`, `libm-alias-float.h`; SPARC single-precision FPU ops.
- **Integration role:** Float-path optimized conversion to `long long` on sparc32/v9.
- **Risks:** Same exception/range sensitivity as double variant; macro aliasing style (`libm_alias_float (__llrint, llrint)`) is convention-heavy and easy to misread.
- **Study notes:** Uses stack temp for literal injection (avoids PIC/register-window overhead), then rounds in FP domain before integer conversion.

### `s_lrintf.S`
- **Purpose:** `lrintf(float)` (`__lrintf`) rounding to `long` via FP rounding trick plus `fstoi`.
- **Important symbols/config:** `TWO_TWENTYTHREE`, `ZERO`, `SIGN_BIT`; output staged through `%f3` then stack -> `%o0`.
- **Dependencies:** `sysdep.h`, `libm-alias-float.h`.
- **Integration role:** Float-to-`long` rounding primitive for this architecture’s libm path.
- **Risks:** Width/overflow behavior tied to target `long` size and FPU invalid exceptions; assembly assumes exact stack layout.
- **Study notes:** Nearly identical pipeline to `llrintf`, differing primarily in final conversion instruction and return width.

### `s_nearbyint.S`
- **Purpose:** `nearbyint(double)` (`__nearbyint`) that rounds according to current mode **without raising inexact**.
- **Important symbols/config:** Saves/restores `%fsr`; masks with `0xf8003e0` via `andn` to suppress exception enables/flags during operation; `TWO_FIFTYTWO`, `ZERO`, `SIGN_BIT`.
- **Dependencies:** `sysdep.h`, `math_ldbl_opt.h`, `libm-alias-double.h`; FSR control semantics.
- **Integration role:** IEEE-754-compliant nearby rounding helper for double in libm.
- **Risks:** FSR bitmask is magic-constant driven and architecture-fragile; incorrect mask would break exception behavior.
- **Study notes:** Explicit `fcmpd %f0,%f0` pre-check forces signaling-NaN handling before temporary FSR modifications.

### `s_nearbyintf.S`
- **Purpose:** `nearbyintf(float)` (`__nearbyintf`) single-precision equivalent with inexact suppression.
- **Important symbols/config:** Same FSR save/mask/restore pattern as double version; uses `TWO_TWENTYTHREE`.
- **Dependencies:** `sysdep.h`, `libm-alias-float.h`.
- **Integration role:** Float nearby rounding backend on sparc32/v9.
- **Risks:** Same FSR-mask maintenance hazard; subtle NaN/exception behavior is easy to regress.
- **Study notes:** Starts with `fcmps %f1,%f1` for sNaN check, then applies add/sub bias rounding under masked FSR.

### `s_rint.S`
- **Purpose:** `rint(double)` (`__rint`) rounding to integral-valued double using current rounding mode (inexact may be raised).
- **Important symbols/config:** `TWO_FIFTYTWO`, `ZERO`, `SIGN_BIT`; no FSR masking unlike nearbyint.
- **Dependencies:** `sysdep.h`, `math_ldbl_opt.h`, `libm-alias-double.h`.
- **Integration role:** Core rounding primitive used where IEEE `rint` semantics are required.
- **Risks:** Depends on runtime rounding mode and FPU exception handling; same ISA-specific fragility as sibling files.
- **Study notes:** Identical bias-add/sub strategy as `llrint`/`nearbyint` family but returns floating result directly.

### `s_rintf.S`
- **Purpose:** `rintf(float)` (`__rintf`) single-precision integral-value rounding.
- **Important symbols/config:** `TWO_TWENTYTHREE`, `ZERO`, `SIGN_BIT`; returns rounded float in `%f0`.
- **Dependencies:** `sysdep.h`, `libm-alias-float.h`.
- **Integration role:** Float `rint` implementation for SPARC32 V9 libm dispatch.
- **Risks:** Exception behavior (including inexact) is intentional but easy to mis-handle if refactored; alias macro convention can be misinterpreted during maintenance.
- **Study notes:** Same structural template as other float variants; only semantic distinction from `nearbyintf` is no FSR masking.


# Research: sources/base-system/glibc/sysdeps/hppa/fpu/bits/fenv.h

Source group: `group-002698-a70708c85505`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/hppa/fpu/bits/fenv.h`

### Purpose
Architecture-specific `<bits/fenv.h>` for glibc on HPPA (PA-RISC) FPU.  
Defines the low-level constants and types used by `<fenv.h>` APIs (exception flags, rounding modes, environment/control-mode object types, and special default-environment pointers).

### Important symbols / configuration
- Include guard enforcement:
  - Errors if included directly (`#ifndef _FENV_H`), so public entry is `<fenv.h>`.
- Exception macros (`FE_*`):
  - `FE_INVALID`, `FE_DIVBYZERO`, `FE_OVERFLOW`, `FE_UNDERFLOW`, `FE_INEXACT`.
  - Bit layout uses FPU status-word enable-bit encoding (documented as matching flag bits shifted by 27).
  - `FE_ALL_EXCEPT` ORs all five.
- Rounding macros:
  - `FE_TONEAREST`, `FE_TOWARDZERO`, `FE_UPWARD`, `FE_DOWNWARD`.
  - Encoded as `(n << 9)` matching HPPA RM field.
- Types:
  - `fexcept_t` = `unsigned int`.
  - `fenv_t` struct:
    - `__status_word`
    - `__exception[7]`
- Special environment pointers:
  - `FE_DFL_ENV` = `(const fenv_t *) -1`
  - GNU extension: `FE_NOMASK_ENV` = `(const fenv_t *) -2` under `__USE_GNU`.
- C23 IEC 60559 extension gate:
  - Under `__GLIBC_USE (IEC_60559_BFP_EXT_C23)`: defines `femode_t` and `FE_DFL_MODE`.

### Dependencies
- Consumed via glibc’s public `<fenv.h>` layer.
- Relies on feature-test/config macros:
  - `__USE_GNU`
  - `__GLIBC_USE(IEC_60559_BFP_EXT_C23)`
- ABI/ISA coupling:
  - Encodings depend on HPPA FPU status/control register layout.

### Integration role
- Serves as the ABI contract for HPPA floating-point environment handling in glibc.
- Provides constants/types used by runtime functions like exception flag get/set, rounding control, and environment save/restore.
- Sentinel pointers (`-1`, `-2`) are part of conventional glibc fenv API behavior for default and no-mask environments.

### Risks / pitfalls
- ABI caveat explicitly documented:
  - `fenv_t` is historically misaligned due to ABI error (missing `__aligned(8)`), forcing runtime alignment handling and assembly fallback.
  - Performance impact and potential fragility in low-level implementations.
- Architecture lock-in:
  - Bit encodings are HPPA-specific; reusing assumptions on other architectures would be incorrect.
- Sentinel pointer values require careful handling:
  - Must be treated as special tokens, not dereferenced like normal pointers.

### Study notes
- Compare with `fenv` implementation files in HPPA sysdeps to see how unaligned `fenv_t` inputs are normalized before touching FPU registers.
- Check cross-arch `bits/fenv.h` variants to understand which semantics are standardized vs arch-defined.
- For C23 mode support, trace where `femode_t`/`FE_DFL_MODE` are consumed to verify behavior parity with legacy `fenv_t` APIs.


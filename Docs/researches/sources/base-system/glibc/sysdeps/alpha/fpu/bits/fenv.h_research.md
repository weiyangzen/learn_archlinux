# Research: sources/base-system/glibc/sysdeps/alpha/fpu/bits/fenv.h

Source group: `group-002642-2526825e197d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/alpha/fpu/bits/fenv.h`

### Purpose
Architecture-specific `bits/fenv.h` for Alpha in glibc, defining floating-point exception bits, rounding modes, environment/mode types, and special environment constants used by `<fenv.h>` APIs and kernel FP-control syscalls.

### Important Symbols / Configuration
- Inclusion guard policy:
  - Errors if included directly (`#ifndef _FENV_H`), enforcing inclusion through `<fenv.h>`.
- Exception flags (OSF/1 `ieee_{get,set}_control_word` bit layout, not raw hardware FPCR):
  - `FE_INEXACT`, `FE_UNDERFLOW`, `FE_OVERFLOW`, `FE_DIVBYZERO`, `FE_INVALID`
  - GNU extension: `FE_DENORMAL` under `__USE_GNU`
  - Aggregate: `FE_ALL_EXCEPT` (`0x3f << 17`)
- Rounding modes:
  - `FE_TOWARDZERO`, `FE_DOWNWARD`, `FE_TONEAREST`, `FE_UPWARD`
  - Comment notes runtime effect requires dynamic-rounding instruction mode at compile time.
- GNU non-IEEE-ish denormal mapping controls:
  - `FE_MAP_DMZ`, `FE_MAP_UMZ` (`__USE_GNU`)
- Types:
  - `fexcept_t`, `fenv_t` as `unsigned long int`
  - C23 IEC 60559 extension gate: `femode_t` when `__GLIBC_USE (IEC_60559_BFP_EXT_C23)`
- Special environment/mode constants encoded as tagged pointer values:
  - `FE_DFL_ENV`
  - GNU: `FE_NOMASK_ENV`, `FE_NONIEEE_ENV`
  - C23 mode: `FE_DFL_MODE`

### Dependencies
- Depends on glibc feature-test/internal macros:
  - `_FENV_H`, `__USE_GNU`, `__GLIBC_USE(...)`, `__THROW`
- Declares Alpha-specific kernel interface hooks:
  - `__ieee_get_fp_control()`
  - `__ieee_set_fp_control(unsigned long)`

### Integration Role
- Serves as Alpha backend contract for generic `<fenv.h>` functionality.
- Bridges user-space fenv API semantics to kernel-maintained FP control state, explicitly accounting for Alpha trap-shadow behavior and OS ABI bit conventions.

### Risks / Caveats
- Bit definitions intentionally differ from hardware FPCR layout; misuse with raw FPCR expectations can cause incorrect behavior.
- Rounding-mode changes may appear ineffective unless code is compiled for dynamic rounding instructions.
- Special constants are pointer-encoded sentinels; treating them as ordinary memory addresses would be invalid.
- GNU-only flags/environments are conditional and non-portable across strict standards modes.

### Study Notes
- Key architectural nuance: IEEE exception tracking relies on software/kernel cooperation due to trap shadows.
- This file is a good example of glibc’s pattern of:
  - exposing standardized macros/types,
  - gating extensions via feature macros,
  - and mapping architecture quirks behind libc-internal syscall shims.


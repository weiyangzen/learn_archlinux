# Research: sources/base-system/glibc/sysdeps/s390/fpu/bits/fenv.h

Source group: `group-003007-52c64442d664`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/s390/fpu/bits/fenv.h`

**Purpose**
- Provides the s390 architecture-specific `<fenv.h>` low-level definitions for floating-point exception flags, rounding modes, and environment/control-mode types used by glibc.
- Defines ABI-visible constants/types that higher-level `fenv` APIs (`fegetenv`, `fesetenv`, `feholdenv`, `feupdatenv`, etc.) depend on.

**Important symbols / configuration**
- Exception macros/enums:
- `FE_INVALID = 0x80`
- `FE_DIVBYZERO = 0x40`
- `FE_OVERFLOW = 0x20`
- `FE_UNDERFLOW = 0x10`
- `FE_INEXACT = 0x08`
- Aggregate mask: `FE_ALL_EXCEPT` ORs the five flags.
- Rounding macros/enums:
- `FE_TONEAREST = 0`
- `FE_DOWNWARD = 0x3`
- `FE_UPWARD = 0x2`
- `FE_TOWARDZERO = 0x1`
- Types:
- `fexcept_t` is `unsigned int` (documented as FPC-sized).
- `fenv_t` struct contains `__fpc` plus `__glibc_reserved` (legacy/relict field retained in layout).
- Special environment constants:
- `FE_DFL_ENV` as `(const fenv_t *) -1`
- `FE_NOMASK_ENV` as `(const fenv_t *) -2` under `__USE_GNU`
- C23 IEC 60559 extension gate:
- Under `__GLIBC_USE (IEC_60559_BFP_EXT_C23)`, defines `femode_t` and `FE_DFL_MODE`.

**Dependencies**
- Intended only via `<fenv.h>` (`#error` guard forbids direct inclusion).
- Depends on glibc feature-test/config macros:
- `_FENV_H`
- `__USE_GNU`
- `__GLIBC_USE (IEC_60559_BFP_EXT_C23)`

**Integration role**
- Acts as the s390 `bits/` backend for portable libc floating-point environment interfaces.
- Encodes architecture-specific FPU control-word bit positions into standard C `fenv` names.
- Keeps `fenv_t` layout compatibility while preserving a no-longer-used reserved slot.

**Risks / caveats**
- Bit values are architecture-specific; misuse across architectures would be incorrect.
- Sentinel pointer constants (`-1`, `-2`) require strict API discipline and should not be dereferenced.
- `fenv_t` layout is ABI-sensitive; changing/removing reserved fields can break binary compatibility.
- Comment notes glibc does not encode certain DXC “y bit” inexact subcases; behavior coverage is intentionally limited to current FE encodings.

**Study notes**
- This header is mostly contract/ABI definition, not algorithmic logic.
- Useful follow-up files for behavior details are s390 `fe*` implementation sources that read/write FPC and interpret these masks.
- The comment about sticky FPC flags and HP manpage semantics is key context for `feholdenv`/`feupdatenv` behavior assumptions.


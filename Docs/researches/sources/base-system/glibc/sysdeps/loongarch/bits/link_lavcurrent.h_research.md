# Research: sources/base-system/glibc/sysdeps/loongarch/bits/link_lavcurrent.h

Source group: `group-002762-3c6376f1aaea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/loongarch/bits/endianness.h`

- **Purpose**: LoongArch-specific endianness declaration used by glibc’s `<endian.h>` plumbing.
- **Important symbols/configuration**:
  - Include guard `_BITS_ENDIANNESS_H`.
  - Enforces include path via `_BITS_ENDIAN_H` check (`#error` if included directly).
  - Defines `__BYTE_ORDER` as `__LITTLE_ENDIAN`.
- **Dependencies**:
  - Relies on higher-level `<endian.h>` and macros like `__LITTLE_ENDIAN` from glibc endian headers.
- **Integration role**:
  - Provides architecture truth for byte-order-sensitive libc and user code paths.
- **Risks**:
  - Hard-coded little-endian assumption; incorrect only if future variant differs (not indicated here).
  - Direct inclusion is blocked, so out-of-tree misuse fails at compile time.
- **Study notes**:
  - Very small but ABI-significant: affects serialization, networking helpers, and conditional compilation across libc.

---

### `sources/base-system/glibc/sysdeps/loongarch/bits/fenv.h`

- **Purpose**: Defines LoongArch floating-point environment constants/types for `<fenv.h>`.
- **Important symbols/configuration**:
  - Exception flags: `FE_INEXACT`, `FE_UNDERFLOW`, `FE_OVERFLOW`, `FE_DIVBYZERO`, `FE_INVALID`; combined as `FE_ALL_EXCEPT`.
  - Rounding modes: `FE_TONEAREST`, `FE_TOWARDZERO`, `FE_UPWARD`, `FE_DOWNWARD`.
  - Types: `fexcept_t` (`unsigned int`), `fenv_t` with `__fp_control_register`.
  - Special env pointers: `FE_DFL_ENV`; GNU extension `FE_NOMASK_ENV` under `__USE_GNU`.
  - C23 IEC 60559 extension gate: `__GLIBC_USE (IEC_60559_BFP_EXT_C23)` adds `femode_t` and `FE_DFL_MODE`.
- **Dependencies**:
  - Requires `<fenv.h>` include chain (`_FENV_H` check).
  - Depends on glibc feature-test machinery (`__USE_GNU`, `__GLIBC_USE(...)`).
- **Integration role**:
  - Maps C floating-point API to LoongArch FPU control-word bit layout.
  - Used by `fe*` APIs (`fesetround`, `fetestexcept`, etc.) and language runtime numerics.
- **Risks**:
  - Numeric macro values are ABI/interface critical; mismatch with kernel/FPU semantics would break exception/rounding behavior.
  - Sentinel pointer macros (`(const fenv_t*)-1`, `-257`) are conventional but easy to misuse in non-glibc contexts.
- **Study notes**:
  - Enum + macro pattern ensures both preprocessor constants and typed enum members exist.
  - Soft-float handling is not in this file; this header assumes FPU-facing model definitions.

---

### `sources/base-system/glibc/sysdeps/loongarch/bits/link.h`

- **Purpose**: LoongArch machine-specific ABI for dynamic linker auditing hooks (`la_pltenter`/`la_pltexit`) via `<link.h>`.
- **Important symbols/configuration**:
  - Enforces include via `_LINK_H`.
  - Under `!__loongarch_soft_float`:
    - Vector typedefs: `La_loongarch_vr` (16-byte vector), `La_loongarch_xr` (32-byte vector).
    - `La_loongarch_vector` union of `double fpreg[4]`, `vr[2]`, `xr[1]`.
  - `La_loongarch_regs`: argument regs `lr_reg[8]` (`a0-a7`), optional vector/fp regs `lr_vec[8]`, plus `lr_ra`, `lr_sp`.
  - `La_loongarch_retval`: return regs `lrv_a0`, `lrv_a1`, optional vector returns.
  - Declares `la_loongarch_gnu_pltenter` and `la_loongarch_gnu_pltexit`.
- **Dependencies**:
  - Uses ELF/glibc types/macros: `ElfW`, `Addr`, `Sym`, `uintptr_t`, `__BEGIN_DECLS`.
  - Conditional ABI surface based on `__loongarch_soft_float`.
- **Integration role**:
  - Contract between runtime linker (`ld.so`) and audit modules (`LD_AUDIT`) for call interception on LoongArch.
- **Risks**:
  - Struct layout/alignment is ABI-critical; any drift breaks audit module compatibility.
  - Soft-float vs hard-float build mismatch can cause incorrect register interpretation.
  - Vector union interpretation needs careful handling by auditors to avoid type/representation errors.
- **Study notes**:
  - Comment documents multiplexed meaning of `lr_vec` (`fa*` or `vr*` or `xr*`) depending on calling convention usage.

---

### `sources/base-system/glibc/sysdeps/loongarch/bits/link_lavcurrent.h`

- **Purpose**: Defines current audit interface version for LoongArch `<link.h>` integration.
- **Important symbols/configuration**:
  - Include enforcement via `_LINK_H`.
  - `#define LAV_CURRENT 3`.
- **Dependencies**:
  - Consumed by dynamic linker auditing version handshake (`la_version`).
- **Integration role**:
  - Version gate for compatibility between audit modules and glibc runtime linker.
- **Risks**:
  - Version mismatch causes audit module negotiation failure or disabled auditing behavior.
- **Study notes**:
  - Tiny file, high compatibility impact; ties directly to the audit ABI evolution lifecycle.

---

### `sources/base-system/glibc/sysdeps/loongarch/bits/setjmp.h`

- **Purpose**: Defines machine-dependent `__jmp_buf` storage layout for LoongArch `setjmp`/`longjmp`.
- **Important symbols/configuration**:
  - Guard `_LOONGARCH_BITS_SETJMP_H`.
  - `__jmp_buf_internal_tag` fields:
    - `__pc`, `__sp`, reserved `__x`, `__fp`, callee-saved `__regs[9]`.
    - `__fpregs[8]` only when `!__loongarch_soft_float`.
  - Typedef form: `__jmp_buf[1]` (array-of-one struct idiom).
- **Dependencies**:
  - Used by glibc `setjmp` implementation and ABI-specific assembly/runtime code.
  - Conditional on soft-float macro for saved FP register set.
- **Integration role**:
  - Defines exact saved execution context across non-local jumps.
- **Risks**:
  - Layout must stay synchronized with assembly save/restore code; any mismatch corrupts control flow.
  - Soft-float conditional changes buffer shape; cross-object inconsistencies are dangerous.
- **Study notes**:
  - `long int` field sizes make LP64 data model assumptions visible; architecture ABI governs correctness.


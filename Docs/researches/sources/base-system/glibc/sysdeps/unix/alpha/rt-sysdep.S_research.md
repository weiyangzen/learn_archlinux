# Research: sources/base-system/glibc/sysdeps/unix/alpha/rt-sysdep.S

Source group: `group-003046-f12cf0f937c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/alpha/Makefile`

- **Purpose**: Adds Alpha-specific `rt` syscall support object(s) into `librt` build when `subdir == rt`.
- **Important symbols/configuration**:
  - `ifeq ($(subdir),rt)`: scope gate so rules apply only while building realtime library subtree.
  - `librt-sysdep_routines += rt-sysdep`: includes `rt-sysdep` in architecture-dependent routines.
  - `librt-shared-only-routines += rt-sysdep`: also marks it required for shared-library build path.
- **Dependencies**:
  - Relies on glibc build system variables (`subdir`, `librt-*` lists).
  - Implies matching source `rt-sysdep.S` exists and assembles for Alpha.
- **Integration role**: Connects Alpha assembly shim into `librt`, ensuring runtime syscall-error path support is linked for shared `librt`.
- **Risks**:
  - Mis-scoping `subdir` or list names could silently drop the object from one variant (static/shared).
  - Build-system refactors around routine-list variables could break inclusion.
- **Study notes**:
  - Verify how `librt-sysdep_routines` vs `librt-shared-only-routines` are consumed in current glibc make fragments.
  - Confirm whether `rt-sysdep` is intentionally duplicated across both lists for Alpha ABI/link semantics.

## FILE: `sources/base-system/glibc/sysdeps/unix/alpha/rt-sysdep.S`

- **Purpose**: Thin wrapper assembly source for `librt` that reuses common Alpha syscall-dependent assembly logic.
- **Important symbols/configuration**:
  - `#include <sysdep.S>`: entire content is delegated to shared Alpha `sysdep.S`.
- **Dependencies**:
  - Requires assembler include path resolving `sysdep.S` in this sysdeps hierarchy.
- **Integration role**: Produces a `rt-sysdep` object with the same low-level syscall error routine implementation as the shared Alpha sysdep code, but packaged for `librt` per Makefile rules.
- **Risks**:
  - Include-resolution issues can fail build or accidentally include wrong variant if paths change.
- **Study notes**:
  - Track preprocessor/assembler include search order in glibc build to ensure deterministic inclusion.

## FILE: `sources/base-system/glibc/sysdeps/unix/alpha/sysdep.S`

- **Purpose**: Defines Alpha assembly syscall error handler `__syscall_error`, including PIC/non-PIC placement and thread-local errno storage path.
- **Important symbols/configuration**:
  - Includes: `<sysdep.h>`, `<features.h>`.
  - `#if defined(PIC)` places code in `.text.last` (comment explains branch prediction/layout intent for forward branches from syscall stubs).
  - `#if IS_IN (libc)` selects errno symbol:
    - `SYSCALL_ERROR_ERRNO __libc_errno` inside libc.
    - `SYSCALL_ERROR_ERRNO errno` otherwise.
  - Exported symbol: `__syscall_error` (`.globl`, `.ent`, `.end`).
  - Uses Alpha-specific sequence:
    - preserves syscall return/error code from `v0` into `t0`.
    - computes GP-relative addressing via `!gpdisp`.
    - `call_pal PAL_rduniq` to obtain thread-unique base (for TLS access pattern).
    - loads TLS relocation `!gottprel` for `SYSCALL_ERROR_ERRNO`.
    - stores error value and returns `-1` in `v0`.
- **Dependencies**:
  - Alpha ABI/register conventions (`v0`, `t0`, `t1`, `gp` behavior).
  - PAL interface (`PAL_rduniq`).
  - TLS/relocation support (`!gottprel`, `!gpdisp`).
  - libc/librt context via `IS_IN(libc)`.
- **Integration role**: Central low-level errno-setting tail path for syscall wrappers on Alpha, designed to work for shared and static linking constraints without clobbering caller GP assumptions.
- **Risks**:
  - Highly ABI-sensitive: register or prologue changes can break caller/callee assumptions.
  - TLS relocation/`PAL_rduniq` behavior is architecture-toolchain dependent; linker/assembler changes may regress.
  - Incorrect symbol choice (`__libc_errno` vs `errno`) could break namespace/visibility semantics between libc and non-libc objects.
- **Study notes**:
  - Compare this flow with Alpha syscall wrapper macros in `sysdep.h` to see exact call sites into `__syscall_error`.
  - Validate rationale in comments by checking static-relaxation and shared-library GP setup docs for Alpha in glibc/binutils.



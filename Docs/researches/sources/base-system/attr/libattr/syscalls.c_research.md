# Research: sources/base-system/attr/libattr/syscalls.c

## Purpose
Provides legacy symbol-versioned wrappers for xattr operations that call raw syscalls for backwards compatibility (`ATTR_1.0` symbols).

## Important symbols/config
- `SYMVER` macro family:
  - prefers `__symver__` attribute when available,
  - falls back to `.symver` asm directives,
  - includes `__no_reorder__` workaround path for older GCC/LTO cases.
- Exported compat wrappers:
  - setters: `libattr_setxattr`, `libattr_lsetxattr`, `libattr_fsetxattr`
  - getters: `libattr_getxattr`, `libattr_lgetxattr`, `libattr_fgetxattr`
  - listers: `libattr_listxattr`, `libattr_llistxattr`, `libattr_flistxattr`
  - removers: `libattr_removexattr`, `libattr_lremovexattr`, `libattr_fremovexattr`
- Each wrapper is bound to historical symbol name, e.g. `setxattr@ATTR_1.0`.
- Optional visibility pragmas around declarations.

## Dependencies
- Kernel syscall numbers from `<sys/syscall.h>` and runtime `syscall(2)`.
- Linux xattr constants/types from `<sys/xattr.h>`.
- Build config feature macros (`HAVE_SYMVER_ATTRIBUTE`, visibility attribute checks).

## Integration role
Retains ABI continuity for older binaries expecting versioned `ATTR_1.0` symbols, while newer code typically uses libc-provided wrappers directly.

## Risks
- Tightly Linux-specific (`__NR_*` syscall numbers); portability outside Linux is limited.
- Symbol-versioning machinery can be toolchain-sensitive (noted LTO partition caveat in source comments).
- Direct syscall path bypasses libc wrappers’ potential behavioral fixes.

## Study notes
- File explicitly documents that these wrappers are "dumb" and kept only for compatibility, signaling low feature-development priority.

# Research: sources/base-system/attr/libattr/attr_copy_fd.c

## Purpose
Copies extended attributes from one open file descriptor to another using `flistxattr`/`fgetxattr`/`fsetxattr`.

## Important symbols/config
- `attr_copy_fd(src_path, src_fd, dst_path, dst_fd, check, ctx)`:
  - enumerates names from `src_fd`,
  - applies `check(name, ctx)` policy,
  - reads each value and writes to destination.
- Compile guard:
  - active only when `HAVE_FLISTXATTR`, `HAVE_FGETXATTR`, `HAVE_FSETXATTR` are defined.
  - otherwise returns `0` (no-op fallback).
- Dynamic buffer growth for names and values on `ERANGE`.
- Tracks `setxattr_ENOTSUP` to emit a final destination-level "setting attributes" error.

## Dependencies
- Linux xattr APIs from `<sys/xattr.h>`.
- i18n messages via `nls.h` and `_()`.
- project logging/context via `error_context.h`.
- default filter callback `attr_copy_check_permissions` when `check == NULL`.

## Integration role
Operational copy path used by higher-level tools that already hold FDs (safer against path races). It is the FD counterpart to `attr_copy_file.c` and shares policy integration and error semantics.

## Risks
- Partial-copy behavior: function may continue after per-attribute failures and return `-1`; callers must handle non-atomic outcomes.
- `ENOTSUP` aggregation can hide which specific attribute failed on unsupported destinations.
- For very large attribute sets/values, repeated realloc loops can be expensive.

## Study notes
- Includes defensive workaround appending an explicit `\0` to listed-name buffer in case syscall output is malformed.
- Treats `ENOSYS` as terminal during set phase (breaks loop), acknowledging no forward progress possible.

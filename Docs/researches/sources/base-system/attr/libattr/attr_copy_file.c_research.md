# Research: sources/base-system/attr/libattr/attr_copy_file.c

## Purpose
Copies extended attributes from source path to destination path using link-aware xattr syscalls (`llistxattr`, `lgetxattr`, `lsetxattr`).

## Important symbols/config
- `attr_copy_file(src_path, dst_path, check, ctx)` mirrors `attr_copy_fd` logic for pathname workflows.
- Compile guard requires `HAVE_LISTXATTR`, `HAVE_GETXATTR`, `HAVE_SETXATTR`; otherwise returns `0`.
- Defaults `check` to `attr_copy_check_permissions`.
- Uses growth strategy for name/value buffers on `ERANGE`.
- Emits contextual errors per attribute and for destination-wide `ENOTSUP` cases.

## Dependencies
- `<sys/xattr.h>` path-based API.
- `nls.h` for translated diagnostics.
- `error_context.h` and quoted-path formatting.
- `attr/libattr.h` callback/action interface (indirect).

## Integration role
Primary path-based attribute propagation routine for file copy/install flows where only file paths are available. Complements the FD-specific implementation.

## Risks
- Symlink semantics rely on `l*` functions; behavior differs from following symlinks and must match caller intent.
- Like FD variant, operations are best-effort per attribute and can leave partial state on destination.
- Silent success on platforms without required xattr calls (compile-time fallback) may mask missing capability.

## Study notes
- Code is intentionally parallel to `attr_copy_fd.c`; maintenance should keep both in sync.
- Defensive empty-name checks handle hypothetical kernel/list corruption scenarios.

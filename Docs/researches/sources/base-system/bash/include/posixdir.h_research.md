# Research: sources/base-system/bash/include/posixdir.h

## Purpose
Portable wrapper for directory-entry headers and fields, normalizing `dirent` APIs and inode/file-number availability.

## Important Symbols / Config
- Include guard: `_POSIXDIR_H_`.
- Header selection between `<dirent.h>` and legacy `<sys/ndir.h>`, `<sys/dir.h>`, `<ndir.h>`.
- Defines `dirent` alias to `direct` when required.
- `D_NAMLEN(d)` abstraction.
- Field compatibility:
  - `d_fileno` mapped to `d_ino` when needed.
  - `REAL_DIR_ENTRY(dp)` macro accounts for missing/broken inode fields.
- Feature flags exported:
  - `D_INO_AVAILABLE`
  - `D_FILENO_AVAILABLE`

## Dependencies
- Relies on configure probes: `HAVE_DIRENT_H`, `HAVE_STRUCT_DIRENT_*`, `BROKEN_DIRENT_D_INO`.
- Uses `strlen` when no `d_namlen` field.

## Integration Role
Supports globbing, completion, and filesystem traversal code with a stable directory-entry abstraction.

## Risks
- Legacy-header fallback paths are rarely exercised and can regress silently.
- `REAL_DIR_ENTRY` behavior may differ from filesystem expectations on unusual systems.

## Study Notes
- Important portability seam for old UNIX variants and edge libc implementations.

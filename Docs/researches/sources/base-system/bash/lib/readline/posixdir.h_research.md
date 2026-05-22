# Research: sources/base-system/bash/lib/readline/posixdir.h

## Purpose
Portability wrapper for directory entry APIs; normalizes `dirent` behavior and field availability across old/new Unix variants.

## Important Symbols / Config
- Include routing: `<dirent.h>` vs legacy `<sys/dir.h>/<ndir.h>`.
- `D_NAMLEN(d)`: portable filename-length accessor.
- `REAL_DIR_ENTRY(dp)`: entry-validity predicate when `d_ino` is unreliable.
- Aliases: `d_fileno` fallback to `d_ino`, `D_FILENO_AVAILABLE`, `D_INO_AVAILABLE`.

## Dependencies
- Requires compile-time probes (`HAVE_DIRENT_H`, `HAVE_STRUCT_DIRENT_*`, `BROKEN_DIRENT_D_INO`).

## Integration Role
Used by completion/path scanning code so directory traversal logic can be mostly platform-agnostic.

## Risks
- Legacy assumptions (`direct`, `d_namlen`) can diverge on niche platforms.
- `REAL_DIR_ENTRY` behavior varies by platform macros, affecting hidden/invalid entry filtering.

## Study Notes
- This is a compatibility façade; modern Linux/macOS normally take the `dirent.h` branch.

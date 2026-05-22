# Research: sources/base-system/bash/lib/readline/posixstat.h

## Purpose
Compatibility layer for missing/broken `stat` type/mode macros on non-conforming systems.

## Important Symbols / Config
- Rebuilds `S_IF*` and `S_IS*` sets when absent.
- Normalizes permission bits (`S_IRUSR`, `S_IRWXU`, etc.) and group/other derivations.
- Adds non-standard convenience aggregates: `S_IRUGO`, `S_IWUGO`, `S_IXUGO`.
- Handles `STAT_MACROS_BROKEN` cleanup path.

## Dependencies
- Relies on `<sys/stat.h>` and platform feature macros.

## Integration Role
Used by file classification paths (completion display, visible stats, shell utility behavior) to avoid scattered platform ifdefs.

## Risks
- Backfilled constants may not perfectly match all historical OS semantics.
- MinGW/legacy branches require careful maintenance to avoid permission misclassification.

## Study Notes
- High-value portability shim; modern systems usually bypass most fallback branches.

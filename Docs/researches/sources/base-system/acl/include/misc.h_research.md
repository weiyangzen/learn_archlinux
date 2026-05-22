# Research: sources/base-system/acl/include/misc.h

## Purpose
Internal utility header for allocation helpers, string quoting/parsing, UID/GID token resolution, line reading, symbol visibility, and NLS macros.

## Important symbols/config
- Visibility macro:
- `hidden` maps to `__attribute__((visibility("hidden")))` when available, otherwise no-op.
- Internal helper prototypes:
- `__acl_high_water_alloc`
- `__acl_quote`, `__acl_unquote`
- `__acl_next_line`
- `__acl_get_uid`, `__acl_get_gid`
- i18n glue:
- If `ENABLE_NLS`: includes `<libintl.h>`, defines `_()` as `gettext`.
- Otherwise: `_()` passthrough and no-op `textdomain`/`bindtextdomain`.
- Includes `<locale.h>` unconditionally.

## Dependencies
- Standard C + POSIX types: `<stdio.h>`, `<sys/types.h>`, `<locale.h>`.
- Build-time feature macros: `HAVE_VISIBILITY_ATTRIBUTE`, `ENABLE_NLS`.

## Integration role
Provides shared internal primitives used across libacl sources while minimizing exported symbol surface.

## Risks
- If hidden visibility toggles differ across objects/compilers, symbol exposure can become inconsistent.
- UID/GID parse behavior is centralized here; bugs cascade into ACL text parsing and file operations.
- No-op localization macros in non-NLS builds can hide missing translation domain setup during testing.

## Study notes
- Clear signal that this file is internal support API, not intended for installed/public use.
- High-water allocation helper suggests repeated buffer growth patterns in parsing/formatting code paths.

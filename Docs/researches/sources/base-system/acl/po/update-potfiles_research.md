# Research: sources/base-system/acl/po/update-potfiles

## Purpose
Shell helper script to regenerate `po/POTFILES.in` from source directories.

## Important Symbols / Config
- Shebang: `#!/bin/sh -e` (fail fast on command errors).
- Emits header `# updated automatically by $0`.
- Scans `include`, `libacl`, `libmisc`, `tools` for `*.[ch]` files.
- Excludes `include/config.h`.
- Uses `LC_ALL=C sort` for deterministic order.

## Dependencies
- POSIX shell tools: `find`, `grep`, `sort`.
- Expected project structure containing listed directories.

## Integration Role
Maintains canonical source-file list for gettext extraction; this directly controls which code files contribute msgids.

## Risks
- Hardcoded directory list can miss future source roots unless manually updated.
- Exclusion pattern is narrow; other generated headers could accidentally enter POTFILES.

## Study Notes
Small but critical script: any breakage here silently impacts localization completeness by altering msgid extraction coverage.

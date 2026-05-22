# Research: sources/base-system/bash/lib/sh/rename.c

## Purpose
Fallback `rename` implementation for systems lacking native `rename(2)`.

## Important symbols/config
- Enabled when `!HAVE_RENAME`.
- Algorithm:
  1. `stat(from)`; fail if missing.
  2. `stat(to)`; if same inode+device, succeed.
  3. remove existing `to` if needed.
  4. `link(from, to)` then `unlink(from)`.
  5. rollback `unlink(to)` on source-unlink failure.

## Dependencies
- `stat`, `link`, `unlink`, errno semantics.

## Integration role
Provides rename-like behavior for shell file operations on legacy platforms.

## Risks
- Not atomic across filesystems; may differ from native `rename` semantics.
- Hard-link strategy can fail where links disallowed.

## Study notes
Implements best-effort compatibility, not full POSIX rename guarantees.

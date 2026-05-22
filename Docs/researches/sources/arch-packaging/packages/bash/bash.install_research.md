# Research: sources/arch-packaging/packages/bash/bash.install

## Purpose
Pacman install hook script ensuring common shell executable paths are present in `/etc/shells` after upgrade.

## Important symbols/config
- Function: `post_upgrade()`
- Idempotent `grep ... || echo ... >> etc/shells` lines for:
  - `/bin/bash`, `/usr/bin/bash`
  - `/bin/rbash`, `/usr/bin/rbash`
  - `/bin/sh`, `/usr/bin/sh`

## Dependencies
- Executed by pacman packaging lifecycle because `PKGBUILD` sets `install=bash.install`.
- Depends on writable `etc/shells` in target root.

## Integration role
Maintains login-shell registry consistency for account management and tools validating allowed shells.

## Risks
- Appends without file locking; concurrent modifications are unlikely but possible.
- Assumes expected path aliases remain valid for system layout.

## Study notes
- Hook only defines `post_upgrade`; no explicit `post_install`, implying upgrade path is the managed case.

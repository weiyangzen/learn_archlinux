# Research: sources/arch-packaging/pacman/scripts/pacman-db-upgrade.sh.in

## Purpose
One-shot migration utility to upgrade the local pacman database layout to newer formats and mark target ALPM DB version.

## Important symbols/config
- `myver=@PACKAGE_VERSION@`; library path default `@libmakepkgdir@`.
- Imports `util/message.sh` and `util/parseopts.sh` from libmakepkg.
- CLI options: `--dbpath`, `--root`, `--config`, `--nocolor`, plus help/version.
- Locking:
  - Uses `${dbroot}/db.lck` to prevent concurrent pacman activity.
- Upgrade logic highlights:
  - Pre-3.5: merges legacy `depends` file content into `desc` in each local package DB entry.
  - Pre-4.2: rewrites `files` lists to remove directory symlink assumptions by resolving symlink targets under pacman root and updating tracked paths.
- Finalizes with `ALPM_DB_VERSION` set to `9`.

## Dependencies
- `pacman-conf` for discovering `rootdir`/`dbpath` defaults.
- Shell tools: `find`, `grep`, `sort`, `awk`, `mv`, etc.

## Integration role
- Bridges on-disk DB schema changes between pacman generations without requiring full DB recreation.
- Designed to be safe under explicit lock and root/db path checks.

## Risks
- File rewrite operations on `local/*/files` are sensitive; interrupted runs may leave partial state (mitigated by lock, but no transactional rollback).
- Symlinks pointing outside root are skipped with warnings and require manual operator intervention.

## Study notes
- Script is defensive about DB validity and writable permissions before mutation.
- `resolve_dir()` canonicalization is central to safe symlink migration checks.

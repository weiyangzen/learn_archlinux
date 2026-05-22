# Research: sources/arch-packaging/pacman/scripts/repo-add.sh.in

## Purpose
Repository database manager for pacman package repos:
- `repo-add`: add/update package entries in `.db`/`.files` archives.
- `repo-remove`: remove package entries (optionally package artifacts).
- `repo-elephant`: hidden easter-egg command path.

## Important symbols/config
- Build substitutions: `myver=@PACKAGE_VERSION@`, `confdir=@sysconfdir@`, `MAKEPKG_LIBRARY` default.
- Imports libmakepkg modules: `compress.sh`, `message.sh`, `parseopts.sh`.
- Key options/flags:
  - mutation behavior: `--new`, `--prevent-downgrade`, `--remove`, `--include-sigs`
  - security: `--sign`, `--key`, `--verify`
  - concurrency: `--wait-for-lock`
- DB handling functions:
  - `prepare_repo_db`: validates DB extensions, acquires lockfile, extracts existing db/files archives.
  - `db_write_entry`: reads `.PKGINFO` from package tarball, writes `%FIELD%` metadata (`desc`) and `%FILES%` listing.
  - `db_remove_entry`: removes matching package entries from db/files trees.
  - `create_db` + `rotate_db`: repacks temp DBs atomically-ish and rotates `.old` backups/symlink aliases.
- Signature handling:
  - Optional detached signatures for DB archives.
  - Optional repo DB signature verification before modification.
  - Optional package signature embedding (`PGPSIG`) when `--include-sigs` and valid binary sig present.

## Dependencies
- External tools: `bsdtar`, `gpg`, `sha256sum`, `vercmp`, compression helpers from libmakepkg.
- Uses lockfile adjacent to DB target (`<repo>.lck`).

## Integration role
- Primary publisher-side mechanism for generating pacman-consumable repository metadata.
- Maintains both package description DB and file-list DB in sync.

## Risks
- Concurrent writers require correct lockfile handling; stale lockfiles can block operation.
- Repo integrity depends on successful full cycle (extract -> mutate -> repack -> rotate); partial failures can leave temporary artifacts.
- Signature policy is operator-configurable; misconfiguration may produce unsigned or unverified repos.

## Study notes
- Script behavior branches by executable name; `repo-remove` and `repo-elephant` are typically symlinks to this same implementation.
- Uses temporary directory on same filesystem for safer moves during rotation.

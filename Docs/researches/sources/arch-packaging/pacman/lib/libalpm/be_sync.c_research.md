# Research: sources/arch-packaging/pacman/lib/libalpm/be_sync.c

## Purpose
Backend for sync repositories: download/update DB archives, validate signatures, parse sync DB entries, and populate remote package caches.

## Important Symbols / Config
- `alpm_db_update`: orchestrates sync DB downloads with lock handling, payload setup, event emission, and post-download validation.
- `sync_db_validate`: verifies existence/signature status and updates DB status flags.
- `sync_db_populate`: reads archive entries into package cache and sorts results.
- `sync_db_read`: parser for `desc/depends/files` entry formats.
- `load_pkg_for_entry`: package object lookup/create per DB entry path.
- `_alpm_validate_filename`: rejects unsafe `%FILENAME%` values (dot-prefix, slash, overlong).
- `_alpm_db_register_sync`: allocates and registers sync DB with ops and siglevel.

## Dependencies
- Download subsystem (`dload.h`, payload structs, `_alpm_download`).
- Signature verification + key processing helpers.
- libarchive for database tar parsing.
- Package/dependency/filelist helpers.

## Integration Role
- Supplies remote metadata universe for search, upgrade planning, and download candidate resolution.
- Connects network retrieval to consistent local cache state and validation outcomes.

## Risks
- Parsing failures can invalidate entire DB cache population.
- Signature policy misconfiguration may allow weaker trust modes than intended.
- Uses size heuristics for package count estimation; only affects allocation efficiency, but heuristic drift can affect memory/perf.

## Study Notes
- Download payload imposes hard max DB size (128 MiB).
- Explicit database-missing event path supports frontend diagnostics when repositories are registered but absent.

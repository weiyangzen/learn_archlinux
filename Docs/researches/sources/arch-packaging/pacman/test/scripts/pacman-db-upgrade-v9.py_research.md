# Research: `pacman-db-upgrade-v9.py`

## Purpose
Python test scenario definition for validating `pacman-db-upgrade` migration behavior from DB version 8 to version 9, focused on symlink support removal and path normalization.

## Important Symbols and Config
- `self.description`: scenario label, explicitly documenting symlink support removal theme.
- `self.filesystem = [...]`: pre-test filesystem layout with symlinked directories (`mnt -> ...`, `bar -> ./`).
- `fpkg = pmpkg("filesystem")`:
  - `fpkg.files` includes both real and symlinked-path entries (`mnt/`, `bar/`, etc.).
  - `fpkg.backup = ["mnt/foo"]` sets backup metadata to be migrated.
- `self.addpkg2db("local", fpkg)`, `self.dbver = 8`: seeds old-format local DB.
- `self.cmd = ["pacman-db-upgrade", "--root", ..., "--dbpath", ..., "--config", ...]`: command under test.
- Postconditions via `self.addrule(...)`:
  - success code and ALPM DB version file existence.
  - backup path rewritten to real directory.
  - symlink-based file entries removed/replaced (`!PKG_FILES ... mnt/`, `!PKG_FILES ... bar/`).

## Dependencies
- Test harness primitives from pacman Python test framework (`pmpkg`, `self.addpkg2db`, rules engine, root/db/config helpers).
- External executable under test: `pacman-db-upgrade`.

## Integration Role
Acts as a regression test fixture in pacman’s scripted test suite, verifying migration correctness when historical package file lists include symlink-derived paths.

## Risks and Edge Cases
- Assertions encode specific normalized paths; behavioral changes in canonicalization logic can fail test even if migration remains safe.
- Depends on fixture symlink semantics; platform/filesystem differences could affect assumptions if run outside expected CI environment.

## Study Notes
- Test is declarative: setup + expected rules, no custom control flow.
- Negative rules (`!PKG_FILES`) are crucial to prove old symlink-path artifacts are removed, not merely supplemented.

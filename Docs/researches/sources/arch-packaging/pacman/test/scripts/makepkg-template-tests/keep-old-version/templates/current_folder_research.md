# Folder Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-bla-1.2.template`

- Status: `OK`
- Tiny nested template payload for `perl-bla` version `1.2` used by makepkg template tests. It provides a deterministic single-line insertion body.
- - File content: `bla bla`

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-module-1.0.template`

- Status: `OK`
- Baseline `perl-module` build-fragment template at version `1.0` used to verify keep-old-version behavior in makepkg template expansion.
- - Key commands in order:

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-module-1.1.template`

- Status: `OK`
- Newer `perl-module` template revision (`1.1`) used as the active symlink target during setup, enabling regression checks that older pinned versions are not auto-upgraded.
- - Adds top-line marker: `echo "perl-module version 1.1"`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

# Folder Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/templates

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/templates/perl-bla-1.2.template`

- Status: `OK`
- Minimal nested template payload used by pacman `makepkg` template-expansion tests. It provides deterministic content (`bla bla`) when the parent `perl-module` template invokes `# template input; name=perl-bla`.
- - Literal body: `bla bla` (single line, 8-byte ASCII file including newline).

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/templates/perl-module-1.0.template`

- Status: `OK`
- Baseline parent template for `perl-module` version `1.0` in `makepkg` template tests. It defines a simple build sequence and a nested include point for `perl-bla`.
- - Ordered shell lines:

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/templates/perl-module-1.1.template`

- Status: `OK`
- Newer parent template variant (`1.1`) used to validate `makepkg` `--newest` (`-n`) behavior. It should replace `1.0` content during template refresh.
- - Added version-identifying line: `echo "perl-module version 1.1"`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

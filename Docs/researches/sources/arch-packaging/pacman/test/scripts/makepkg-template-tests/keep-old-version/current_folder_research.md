# Folder Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 5
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates`

## Direct File Signals

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/PKGBUILD`

- Status: `OK`
- Defines the fixture `PKGBUILD` for the `keep-old-version` makepkg-template test. It exercises behavior where template markers already pin explicit versions and should not be upgraded to newer template symlink targets.
- - `pkgname=foo`, `pkgver=1`: minimal package metadata so the file parses as a PKGBUILD-style input.

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/testcase-config`

- Status: `OK`
- Defines harness behavior for the `keep-old-version` scenario, asserting successful execution and no mutation of the version-pinned template blocks.
- - `arguments+=()`: no extra CLI arguments; validates default template expansion path.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

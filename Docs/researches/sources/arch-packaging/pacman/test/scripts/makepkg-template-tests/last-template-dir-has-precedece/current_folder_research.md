# Folder Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 5
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/templates`

## Direct File Signals

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/PKGBUILD`

- Status: `OK`
- Minimal makepkg test fixture input used to validate template expansion behavior. It defines base package metadata and includes a template directive comment for `perl-module`.
- - `pkgname=foo`: test package identifier.

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/PKGBUILD.expanded`

- Status: `OK`
- Defines the expected post-expansion PKGBUILD output for the testcase. Used as oracle content for asserting template selection precedence.
- - Preserves base lines:

### `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/testcase-config`

- Status: `OK`
- Shell-style testcase definition for the makepkg template test harness. Configures execution arguments, expected exit code, and expected textual result.
- - `arguments+=(--template-dir $testdir/$testcase/templates/first)`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

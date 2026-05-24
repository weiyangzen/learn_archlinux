# Folder Research: sources/arch-packaging/aurweb/templates/testing

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/testing/PKGBUILD.j2`

- Status: `OK`
- Jinja2 template used by aurweb test utilities to generate a minimal `PKGBUILD` file for package git-commit simulation in test repositories.
- - `pkgname={{ pkg.PackageBase.Name }}`: package base name used as `pkgname`.

### `sources/arch-packaging/aurweb/templates/testing/SRCINFO.j2`

- Status: `OK`
- Jinja2 template for generating `.SRCINFO` metadata during test commits, representing package base/package fields in a simplified AUR-like structure.
- - `pkgbase = {{ pkg.PackageBase.name }}` and `pkgname = {{ pkg.Name }}`: base/package identity split.

### `sources/arch-packaging/aurweb/templates/testing/alpm_package.j2`

- Status: `OK`
- Jinja2 template for fake ALPM package `desc` records used to build a mock pacman repository database in tests.
- - `%FILENAME%`: `{{ pkgname }}-{{ pkgver }}-{{ arch }}.pkg.tar.xz` file naming pattern.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

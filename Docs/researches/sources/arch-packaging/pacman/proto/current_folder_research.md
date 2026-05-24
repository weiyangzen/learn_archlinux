# Folder Research: sources/arch-packaging/pacman/proto

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/proto/PKGBUILD-split.proto`

- Status: `OK`
- Template PKGBUILD showing how to produce multiple binary packages (`pkg1`, `pkg2`) from a single source tree (`pkgbase`). It is a teaching scaffold for split packaging in Arch `makepkg` workflows.
- - Global metadata: `pkgname` array, `pkgbase`, `pkgver`, `pkgrel`, `epoch`, `arch`, `license`, `source`, checksums/signing keys.

### `sources/arch-packaging/pacman/proto/PKGBUILD-vcs.proto`

- Status: `OK`
- Template PKGBUILD for version-control-source packages (`-git`, `-hg`, `-svn`, `-bzr`) where source is fetched from VCS and version is computed dynamically.
- - Naming convention: `pkgname=NAME-VCS` with comments indicating suffix substitutions.

### `sources/arch-packaging/pacman/proto/PKGBUILD.proto`

- Status: `OK`
- Baseline PKGBUILD template for packaging a single, versioned source release into one Arch package.
- - Core identity and release fields: `pkgname`, `pkgver`, `pkgrel`, optional `epoch`.

### `sources/arch-packaging/pacman/proto/proto.install`

- Status: `OK`
- Skeleton `.install` scriptlet template for package lifecycle hooks executed by pacman during install, upgrade, and removal.
- - Hook function stubs (commented): `pre_install`, `post_install`, `pre_upgrade`, `post_upgrade`, `pre_remove`, `post_remove`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

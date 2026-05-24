# Folder Research: sources/arch-packaging/packages/pacman

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 12
- Recursive files: 16
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/pacman/LICENSES`
- `sources/arch-packaging/packages/pacman/keys`

## Direct File Signals

### `sources/arch-packaging/packages/pacman/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata generated from `PKGBUILD`. It is used by Arch tooling and CI to inspect package attributes without evaluating shell logic.
- - `pkgbase=pacman`, `pkgname=pacman`, `pkgver=7.1.0.r9.g54d9411`, `pkgrel=2`.

### `sources/arch-packaging/packages/pacman/.git`

- Status: `OK`
- Git submodule pointer file. Declares where this package directory’s git metadata is stored in the superproject.
- - Single directive: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/pacman`.

### `sources/arch-packaging/packages/pacman/.nvchecker.toml`

- Status: `OK`
- Version-tracking config for nvchecker, used to detect new upstream pacman releases automatically.
- - Section `[pacman]`.

### `sources/arch-packaging/packages/pacman/0001-libalpm-invalidate-curl-data-in-child.patch`

- Status: `OK`
- Downstream patch for pacman/libalpm to prevent child-process crashes by invalidating curl multi-handle state after fork/chroot flow.
- - Commit metadata date: 2026-04-30.

### `sources/arch-packaging/packages/pacman/LICENSE`

- Status: `OK`
- Repository-level license text for packaging assets in this directory.
- - Copyright holder: Arch Linux Contributors.

### `sources/arch-packaging/packages/pacman/PKGBUILD`

- Status: `OK`
- Canonical Arch packaging script for building, testing, patching, and installing pacman with Arch-specific defaults.
- - Versioning: `pkgver=7.1.0.r9.g54d9411`, `pkgrel=2`, `_git_tag=7.1.0`, `_git_patch_level_commit=54d9411...`.

### `sources/arch-packaging/packages/pacman/REUSE.toml`

- Status: `OK`
- REUSE compliance mapping file assigning SPDX copyright and license metadata to packaging files.
- - `version = 1`.

### `sources/arch-packaging/packages/pacman/alpm.sysusers`

- Status: `OK`
- Systemd-sysusers declaration for the `alpm` account used by pacman download sandboxing.
- - Entry: `u! alpm - "Arch Linux Package Management" -`.

### `sources/arch-packaging/packages/pacman/fortran.conf`

- Status: `OK`
- Language-specific makepkg drop-in that defines default Fortran compilation and debug flags for Arch package builds.
- - `FFLAGS` includes hardening/perf defaults: `-O2`, `-D_FORTIFY_SOURCE=3`, stack/clash and control-flow protections, frame-pointer retention.

### `sources/arch-packaging/packages/pacman/makepkg.conf`

- Status: `OK`
- Default system-wide makepkg configuration shipped by pacman package for source retrieval, compile flags, packaging options, integrity checks, and compression/output behavior.
- - Source agents (`DLAGENTS`) primarily use `curl` with resume/retry semantics; VCS protocols map to package prerequisites via `VCSCLIENTS`.

### `sources/arch-packaging/packages/pacman/pacman.conf`

- Status: `OK`
- Default pacman runtime configuration installed to `/etc/pacman.conf`, defining package manager behavior and official repository stanzas.
- - `[options]` sets `HoldPkg = pacman glibc`, `Architecture = auto`, `CheckSpace`, `ParallelDownloads = 5`, `DownloadUser = alpm`.

### `sources/arch-packaging/packages/pacman/rust.conf`

- Status: `OK`
- Language-specific makepkg drop-in defining baseline Rust compiler and debug flags for Arch packaging.
- - `RUSTFLAGS="-C force-frame-pointers=yes"` enforces frame pointers for profiling/debugability.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

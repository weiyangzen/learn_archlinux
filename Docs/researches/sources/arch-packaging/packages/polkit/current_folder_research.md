# Folder Research: sources/arch-packaging/packages/polkit

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 13
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/packages/polkit/LICENSES`

## Direct File Signals

### `sources/arch-packaging/packages/polkit/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata generated from `PKGBUILD` for Arch tooling (`makepkg`, repo automation, indexers).
- - `pkgbase/pkgname`: `polkit`.

### `sources/arch-packaging/packages/polkit/.git`

- Status: `OK`
- Git submodule/worktree pointer file indicating this package directory is backed by a nested git module.
- - Content: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/polkit`.

### `sources/arch-packaging/packages/polkit/.nvchecker.toml`

- Status: `OK`
- Version-checker configuration for tracking upstream polkit releases via git.
- - Table `[polkit]` defines a single monitored project.

### `sources/arch-packaging/packages/polkit/0001-meson-Support-explicit-GID.patch`

- Status: `OK`
- Adds explicit `polkitd_gid` support to upstream Meson build/post-install flow so packaging can use numeric ownership without requiring pre-existing `polkitd` user/group.
- - New Meson option: `polkitd_gid` in `meson_options.txt`.

### `sources/arch-packaging/packages/polkit/0002-meson-Detect-Arch-Linux-and-set-the-UID-and-GID.patch`

- Status: `OK`
- Teaches Meson logic to detect Arch Linux and default `polkitd` UID/GID to `102`, while keeping other distributions on dynamic/default behavior.
- - Adds `/etc/arch-release` detection path (`os_type = 'arch'`).

### `sources/arch-packaging/packages/polkit/0003-meson-Enable-socket-activated-agent-helper-by-defaul.patch`

- Status: `OK`
- Makes socket activation for `polkit-agent-helper` enabled by default and removes post-install setuid ownership logic.
- - `data/meson.build`: installs symlink in `sockets.target.wants` pointing to `polkit-agent-helper.socket`.

### `sources/arch-packaging/packages/polkit/0004-agent-helper-Send-standard-error-to-journal.patch`

- Status: `OK`
- Routes `polkit-agent-helper` stderr to journald to avoid authentication session breakage caused by stderr inheriting the socket peer.
- - Modifies `data/polkit-agent-helper@.service.in`.

### `sources/arch-packaging/packages/polkit/LICENSE`

- Status: `OK`
- Repository-local license text for Arch packaging artifacts in this directory.
- - Copyright: `Arch Linux Contributors`.

### `sources/arch-packaging/packages/polkit/PKGBUILD`

- Status: `OK`
- Primary Arch package recipe for building, testing, and installing `polkit` version `127-3` with Arch-specific patch set.
- - Core metadata: `pkgname=polkit`, `pkgver=127`, `pkgrel=3`, `arch=(x86_64)`.

### `sources/arch-packaging/packages/polkit/REUSE.toml`

- Status: `OK`
- Defines SPDX licensing annotations for files in this package directory under REUSE compliance.
- - `version = 1`.

### `sources/arch-packaging/packages/polkit/polkit.install`

- Status: `OK`
- Package lifecycle script handling pre-upgrade transitions for directory setup and systemd socket state migrations.
- - `pre_upgrade()` uses `vercmp` against previous package version (`$2`).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

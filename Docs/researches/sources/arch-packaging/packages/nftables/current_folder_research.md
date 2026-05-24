# Folder Research: sources/arch-packaging/packages/nftables

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 12
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/nftables/LICENSES`
- `sources/arch-packaging/packages/nftables/keys`

## Direct File Signals

### `sources/arch-packaging/packages/nftables/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata for Arch tooling (`makepkg`, repo automation) derived from `PKGBUILD`.
- - `pkgbase/pkgname`: `nftables`.

### `sources/arch-packaging/packages/nftables/.git`

- Status: `OK`
- Git submodule/worktree pointer file declaring where this package directory’s real git metadata lives.
- - Single directive: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/nftables`.

### `sources/arch-packaging/packages/nftables/.nvchecker.toml`

- Status: `OK`
- Version-tracking config for `nvchecker` to detect new upstream nftables releases.
- - Table: `[nftables]`.

### `sources/arch-packaging/packages/nftables/LICENSE`

- Status: `OK`
- Repository-side license text for packaging-layer files in this directory.
- - Copyright: `Arch Linux Contributors`.

### `sources/arch-packaging/packages/nftables/PKGBUILD`

- Status: `OK`
- Primary Arch package recipe for building/installing `nftables` userspace tooling, service unit, and Python wheel.
- - Identity/version: `pkgname=nftables`, `epoch=1`, `pkgver=1.1.6`, `pkgrel=3`.

### `sources/arch-packaging/packages/nftables/REUSE.toml`

- Status: `OK`
- REUSE compliance mapping that assigns copyright and SPDX license metadata to packaging files.
- - `version = 1`.

### `sources/arch-packaging/packages/nftables/nftables.conf`

- Status: `OK`
- Default nftables ruleset shipped as a conservative baseline firewall configuration.
- - Shebang executes via nft interpreter: `#!/usr/bin/nft -f`.

### `sources/arch-packaging/packages/nftables/nftables.install`

- Status: `OK`
- Pacman install-script hook used to display post-upgrade operator guidance for behavior changes.
- - Defines `post_upgrade()` with `vercmp` gate against `1:0.9.9-1`.

### `sources/arch-packaging/packages/nftables/nftables.service`

- Status: `OK`
- Systemd unit that applies nftables rules from `/etc/nftables.conf` during boot/service start.
- - Unit ordering: `Wants=network-pre.target`, `Before=network-pre.target`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

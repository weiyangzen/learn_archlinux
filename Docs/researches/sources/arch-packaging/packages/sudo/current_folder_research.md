# Folder Research: sources/arch-packaging/packages/sudo

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 11
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/sudo/LICENSES`
- `sources/arch-packaging/packages/sudo/keys`

## Direct File Signals

### `sources/arch-packaging/packages/sudo/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata generated from `PKGBUILD` for Arch tooling (`makepkg`, repo automation, reviewers).
- - `pkgbase = sudo`, `pkgname = sudo`

### `sources/arch-packaging/packages/sudo/.git`

- Status: `OK`
- Git submodule pointer file declaring that this directory is a linked Git worktree/submodule checkout.
- - Content: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/sudo`

### `sources/arch-packaging/packages/sudo/.nvchecker.toml`

- Status: `OK`
- Configures `nvchecker` to detect new upstream sudo stable releases.
- - Section: `[sudo]`

### `sources/arch-packaging/packages/sudo/LICENSE`

- Status: `OK`
- Declares licensing terms for packaging repository contributions in this directory.
- - Copyright holder: `Arch Linux Contributors`

### `sources/arch-packaging/packages/sudo/PKGBUILD`

- Status: `OK`
- Primary Arch build recipe for compiling, testing, and packaging `sudo` with distro-specific defaults.
- - Core vars: `pkgname=sudo`, `_sudover=1.9.17p2`, `pkgrel=2`, `pkgver=${_sudover/p/.p}`

### `sources/arch-packaging/packages/sudo/REUSE.toml`

- Status: `OK`
- REUSE compliance metadata assigning SPDX copyright and license annotations to packaging files.
- - `version = 1`

### `sources/arch-packaging/packages/sudo/sudo.install`

- Status: `OK`
- Pacman install script hook handling pre-upgrade migration for historical sudo directory permissions.
- - Defines `pre_upgrade()` only.

### `sources/arch-packaging/packages/sudo/sudo.pam`

- Status: `OK`
- PAM policy for sudo authentication/account/session handling via system-wide auth stack.
- - PAM header: `#%PAM-1.0`

### `sources/arch-packaging/packages/sudo/sudo_logsrvd.service`

- Status: `OK`
- Systemd unit for running sudo central log server daemon (`sudo_logsrvd`).
- - Unit metadata:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

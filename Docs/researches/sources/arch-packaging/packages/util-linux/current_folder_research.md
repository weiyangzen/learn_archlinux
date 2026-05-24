# Folder Research: sources/arch-packaging/packages/util-linux

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 15
- Recursive files: 17
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/util-linux/LICENSES`
- `sources/arch-packaging/packages/util-linux/keys`

## Direct File Signals

### `sources/arch-packaging/packages/util-linux/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata snapshot generated from `PKGBUILD` for Arch tooling (`makepkg`, repo infra, CI checks).
- - `pkgbase=util-linux`, `pkgname=(util-linux util-linux-libs)` split package model.

### `sources/arch-packaging/packages/util-linux/.git`

- Status: `OK`
- Git submodule pointer file indicating this directory is tracked as a submodule checkout.
- - Single directive: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/util-linux`.

### `sources/arch-packaging/packages/util-linux/.nvchecker.toml`

- Status: `OK`
- Version-tracking configuration for automated new-version checks.
- - `[util-linux]` watch target.

### `sources/arch-packaging/packages/util-linux/60-rfkill.rules`

- Status: `OK`
- Udev rule setting ownership/permissions for rfkill device nodes.
- - Rule: `KERNEL=="rfkill", GROUP="rfkill", MODE="0664"`.

### `sources/arch-packaging/packages/util-linux/LICENSE`

- Status: `OK`
- Repository-level license text for Arch packaging scripts/metadata in this directory.
- - Copyright: Arch Linux Contributors.

### `sources/arch-packaging/packages/util-linux/PKGBUILD`

- Status: `OK`
- Primary Arch build recipe defining fetch, patch/prepare, compile, test, split-package install, and file ownership for util-linux.
- - Split packages: `pkgname=(util-linux util-linux-libs)` with shared `pkgbase=util-linux`.

### `sources/arch-packaging/packages/util-linux/REUSE.toml`

- Status: `OK`
- REUSE compliance annotation mapping licensing metadata over packaging files.
- - `version = 1` REUSE schema.

### `sources/arch-packaging/packages/util-linux/common.pam`

- Status: `OK`
- Shared PAM policy template used for util-linux account-management commands (`chfn`, `chsh`).
- - `pam_rootok.so` as `auth sufficient` allows root bypass.

### `sources/arch-packaging/packages/util-linux/login.pam`

- Status: `OK`
- PAM service policy for util-linux `login` command path.
- - Early gate: `pam_nologin.so` (`auth requisite`) denies non-root logins during maintenance lockouts.

### `sources/arch-packaging/packages/util-linux/remote.pam`

- Status: `OK`
- PAM policy for remote login style access paths tied to util-linux tooling.
- - `pam_securetty.so` required for secure TTY enforcement.

### `sources/arch-packaging/packages/util-linux/rfkill-block_.service`

- Status: `OK`
- Templated systemd oneshot service to block RF devices via `rfkill`.
- - Unit description template uses `%I` instance token.

### `sources/arch-packaging/packages/util-linux/rfkill-unblock_.service`

- Status: `OK`
- Templated systemd oneshot service to unblock RF devices via `rfkill`.
- - Description uses `%I` instance identifier.

### `sources/arch-packaging/packages/util-linux/runuser.pam`

- Status: `OK`
- PAM policy for `runuser`/`runuser-l` service entries.
- - `auth sufficient pam_rootok.so` permits root-authenticated fast path.

### `sources/arch-packaging/packages/util-linux/su.pam`

- Status: `OK`
- PAM policy for `su` and `su-l` services.
- - `pam_rootok.so` shortcut for root invocations.

### `sources/arch-packaging/packages/util-linux/util-linux.sysusers`

- Status: `OK`
- Systemd-sysusers declaration creating the `rfkill` group at install/boot provisioning time.
- - Entry: `g rfkill - - -`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

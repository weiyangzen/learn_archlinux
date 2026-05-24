# Folder Research: sources/arch-packaging/packages/filesystem

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 35
- Recursive files: 36
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/packages/filesystem/LICENSES`

## Direct File Signals

### `sources/arch-packaging/packages/filesystem/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata for Arch build tooling (`makepkg`, repo automation). Mirrors `PKGBUILD` fields.
- - `pkgbase/filesystem`, `pkgver=2025.10.12`, `pkgrel=1`, `arch=any`, `depends=iana-etc`.

### `sources/arch-packaging/packages/filesystem/.git`

- Status: `OK`
- Git submodule/worktree pointer file; not a directory. Points this package folder to its module Git dir.
- - Single line: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/filesystem`.

### `sources/arch-packaging/packages/filesystem/.nvchecker.toml`

- Status: `OK`
- Version-checker configuration for release automation.
- - `[filesystem]`

### `sources/arch-packaging/packages/filesystem/LICENSE`

- Status: `OK`
- Package-local license text (0BSD terms).
- - Copyright holder: Arch Linux Contributors.

### `sources/arch-packaging/packages/filesystem/PKGBUILD`

- Status: `OK`
- Primary build/install recipe for the `filesystem` package (base Arch directory skeleton + foundational config files).
- - Metadata: `pkgver=2025.10.12`, `pkgrel=1`, `arch=('any')`, `depends=('iana-etc')`, `license=('0BSD')`.

### `sources/arch-packaging/packages/filesystem/REUSE.toml`

- Status: `OK`
- SPDX/REUSE compliance mapping for licensing metadata across package files.
- - `version = 1`.

### `sources/arch-packaging/packages/filesystem/arch-release`

- Status: `OK`
- Release marker file installed as `/etc/arch-release` and factory copy.
- - File is 1 byte (newline-only placeholder).

### `sources/arch-packaging/packages/filesystem/archlinux-logo-text-dark.svg`

- Status: `OK`
- Dark-background variant of Arch Linux wordmark + symbol in SVG format.
- - SVG vector paths sized to `viewBox="0 0 256 85.085"`.

### `sources/arch-packaging/packages/filesystem/archlinux-logo-text.svg`

- Status: `OK`
- Light-background/default Arch Linux wordmark + symbol SVG.
- - `viewBox="0 0 256 85.085"`.

### `sources/arch-packaging/packages/filesystem/archlinux-logo.png`

- Status: `OK`
- Raster Arch Linux logo icon for software expecting PNG pixmap assets.
- - Path: `sources/arch-packaging/packages/filesystem/archlinux-logo.png`

### `sources/arch-packaging/packages/filesystem/archlinux-logo.svg`

- Status: `OK`
- Primary icon-only Arch Linux logo in SVG.
- - `viewBox="0 0 256 256"`.

### `sources/arch-packaging/packages/filesystem/crypttab`

- Status: `OK`
- Template `/etc/crypttab` with guidance for encrypted block-device mappings.
- - Commented schema: `<name> <device> <password> <options>`.

### `sources/arch-packaging/packages/filesystem/env-generator`

- Status: `OK`
- Systemd environment generator that defines baseline system `PATH`.
- - POSIX shell script emits one line:

### `sources/arch-packaging/packages/filesystem/fstab`

- Status: `OK`
- Minimal default `/etc/fstab` template with usage comments only.
- - Contains header and column format hint; no active mount entries.

### `sources/arch-packaging/packages/filesystem/group`

- Status: `OK`
- Baseline `/etc/group` seed file.
- - Single entry: `root:x:0:`.

### `sources/arch-packaging/packages/filesystem/gshadow`

- Status: `OK`
- Baseline `/etc/gshadow` seed file for secure group data.
- - Single entry: `root:::`.

### `sources/arch-packaging/packages/filesystem/host.conf`

- Status: `OK`
- Legacy resolver behavior config (`/etc/host.conf`).
- - Sets `multi on` with explanatory comments.

### `sources/arch-packaging/packages/filesystem/hosts`

- Status: `OK`
- Default static hostname mapping file.
- - Maps `127.0.0.1` and `::1` to `localhost`.

### `sources/arch-packaging/packages/filesystem/issue`

- Status: `OK`
- Pre-login banner template shown by getty on virtual terminals.
- - Content: `\S{PRETTY_NAME} \r (\l)` using escape expansion.

### `sources/arch-packaging/packages/filesystem/ld.so.conf`

- Status: `OK`
- Dynamic linker include configuration.
- - Includes two directories:

### `sources/arch-packaging/packages/filesystem/locale.sh`

- Status: `OK`
- Profile snippet that initializes locale environment variables for login shells.
- - Conditional sourcing priority when `LANG` is unset:

### `sources/arch-packaging/packages/filesystem/mklogos.sh`

- Status: `OK`
- Asset regeneration script for Arch logo SVG/PNG files from pinned upstream web assets.
- - `baseurl` pinned to specific `archweb` commit path.

### `sources/arch-packaging/packages/filesystem/nsswitch.conf`

- Status: `OK`
- Name Service Switch policy for account, host, and service database lookups.
- - `passwd/shadow/gshadow`: `files systemd`.

### `sources/arch-packaging/packages/filesystem/os-release`

- Status: `OK`
- OS identity descriptor installed at `/usr/lib/os-release`.
- - `NAME`, `PRETTY_NAME`, `ID=arch`, `BUILD_ID=rolling`.

### `sources/arch-packaging/packages/filesystem/passwd`

- Status: `OK`
- Minimal baseline `/etc/passwd` file.
- - Single root account entry:

### `sources/arch-packaging/packages/filesystem/profile`

- Status: `OK`
- System-wide Bourne-compatible login profile (`/etc/profile`).
- - Defines `append_path()` helper to idempotently extend `PATH`.

### `sources/arch-packaging/packages/filesystem/resolv.conf`

- Status: `OK`
- Placeholder resolver config file with documentation comments.
- - No active `nameserver` entries by default.

### `sources/arch-packaging/packages/filesystem/securetty`

- Status: `OK`
- Root TTY allowlist for direct login (`/etc/securetty`).
- - Permits `console`, `tty1`-`tty6`, `ttyS0`, `hvc0`.

### `sources/arch-packaging/packages/filesystem/shadow`

- Status: `OK`
- Minimal shadow password database seed.
- - Entry: `root:*:14871::::::` (`*` indicates locked password hash by default).

### `sources/arch-packaging/packages/filesystem/shells`

- Status: `OK`
- Whitelist of valid login shells (`/etc/shells`).
- - Lists `/bin/sh`, `/bin/bash`, `/bin/rbash`, plus merged-usr equivalents under `/usr/bin`.

### `sources/arch-packaging/packages/filesystem/subgid`

- Status: `OK`
- Seed file for subordinate group ID allocations (user namespaces).
- - Empty file (0 bytes).

### `sources/arch-packaging/packages/filesystem/subuid`

- Status: `OK`
- Seed file for subordinate user ID allocations (user namespaces).
- - Empty file (0 bytes).

### `sources/arch-packaging/packages/filesystem/sysctl`

- Status: `OK`
- Arch default kernel tunables installed as `/usr/lib/sysctl.d/10-arch.conf`.
- - `fs.inotify.max_user_instances = 1024`

### `sources/arch-packaging/packages/filesystem/sysusers`

- Status: `OK`
- Systemd-sysusers declaration for default system groups/users and memberships.
- - Group definitions (`g`) for canonical IDs: `root`, `sys`, `mem`, `ftp`, `mail`, etc.

### `sources/arch-packaging/packages/filesystem/tmpfiles`

- Status: `OK`
- Systemd-tmpfiles policy for restoring core `/etc` files from factory templates and creating runtime lock dir.
- - `C /etc/...` copy-if-missing rules for foundational configs (passwd/group/hosts/etc).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

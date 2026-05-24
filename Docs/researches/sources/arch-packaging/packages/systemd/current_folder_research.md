# Folder Research: sources/arch-packaging/packages/systemd

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 24
- Recursive files: 30
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/systemd/LICENSES`
- `sources/arch-packaging/packages/systemd/keys`

## Direct File Signals

### `sources/arch-packaging/packages/systemd/.SRCINFO`

- Status: `OK`
- Machine-readable metadata exported from `PKGBUILD` for Arch tooling (`makepkg`, AUR/web indexers, automation).
- - `pkgbase=systemd`, `pkgver=260.1`, `pkgrel=2`, `arch=x86_64`.

### `sources/arch-packaging/packages/systemd/.git`

- Status: `OK`
- Git submodule pointer file, not a repository directory.
- - Single entry: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/systemd`.

### `sources/arch-packaging/packages/systemd/.nvchecker.toml`

- Status: `OK`
- Version-check configuration for automated release tracking.
- - `[systemd]` entry uses `source = "git"`.

### `sources/arch-packaging/packages/systemd/0001-Use-Arch-Linux-device-access-groups.patch`

- Status: `OK`
- Arch-specific downstream patch to align systemd default device-access groups with Arch conventions.
- - Renames group semantics: `cdrom -> optical`, `dialout -> uucp`, `tape -> storage`.

### `sources/arch-packaging/packages/systemd/20-systemd-sysusers.hook`

- Status: `OK`
- Pacman ALPM hook to create/update system users and groups after transactions affecting sysusers definitions.
- - Trigger: `Type=Path`, `Operation=Install|Upgrade`, `Target=usr/lib/sysusers.d/*.conf`.

### `sources/arch-packaging/packages/systemd/21-systemd-tmpfiles.hook`

- Status: `OK`
- ALPM hook for applying tmpfiles definitions after package operations.
- - Trigger on `usr/lib/tmpfiles.d/*.conf` for install/upgrade.

### `sources/arch-packaging/packages/systemd/25-systemd-binfmt.hook`

- Status: `OK`
- ALPM hook to register kernel binary format handlers after binfmt configuration changes.
- - Trigger path: `usr/lib/binfmt.d/*.conf` on install/upgrade.

### `sources/arch-packaging/packages/systemd/25-systemd-catalog.hook`

- Status: `OK`
- ALPM hook to rebuild journal message catalog when catalog entries change.
- - Trigger path: `usr/lib/systemd/catalog/*` for install/upgrade/remove.

### `sources/arch-packaging/packages/systemd/25-systemd-hwdb.hook`

- Status: `OK`
- ALPM hook for updating udev hardware database after hwdb file changes.
- - Trigger: install/upgrade/remove on `usr/lib/udev/hwdb.d/*`.

### `sources/arch-packaging/packages/systemd/25-systemd-sysctl.hook`

- Status: `OK`
- ALPM hook for reapplying kernel sysctl settings after sysctl config updates.
- - Trigger path `usr/lib/sysctl.d/*.conf` on install/upgrade.

### `sources/arch-packaging/packages/systemd/30-systemd-daemon-reload-system.hook`

- Status: `OK`
- ALPM hook to reload system manager unit metadata when system unit files change.
- - Trigger on `usr/lib/systemd/system/*` for install/upgrade/remove.

### `sources/arch-packaging/packages/systemd/30-systemd-daemon-reload-user.hook`

- Status: `OK`
- ALPM hook to reload user manager instances when user unit files change.
- - Trigger path `usr/lib/systemd/user/*` for install/upgrade/remove.

### `sources/arch-packaging/packages/systemd/35-systemd-enqueue-marked.hook`

- Status: `OK`
- ALPM hook to enqueue restarts for services marked `needs-restart` during upgrade.
- - Trigger: upgrade of `usr/lib/systemd/system/*`.

### `sources/arch-packaging/packages/systemd/35-systemd-udev-reload.hook`

- Status: `OK`
- ALPM hook to reload udev rules and optionally retrigger devices after rule updates.
- - Trigger on `usr/lib/udev/rules.d/*` for install/upgrade/remove.

### `sources/arch-packaging/packages/systemd/35-systemd-update.hook`

- Status: `OK`
- ALPM hook to arm `ConditionNeedsUpdate` via timestamp touch after filesystem changes.
- - Broad trigger target `usr/` on install/upgrade/remove.

### `sources/arch-packaging/packages/systemd/LICENSE`

- Status: `OK`
- Local license text for Arch-maintained packaging files in this directory.
- - Copyright: `Arch Linux Contributors`.

### `sources/arch-packaging/packages/systemd/PKGBUILD`

- Status: `OK`
- Primary Arch packaging recipe for systemd split packages, build flags, source acquisition, patching, and install layout.
- - Core identifiers: `pkgbase=systemd`, `pkgver=260.1`, `pkgrel=2`, split `pkgname` array of six packages.

### `sources/arch-packaging/packages/systemd/REUSE.toml`

- Status: `OK`
- REUSE compliance mapping for SPDX copyright/license metadata across packaging files.
- - First annotation applies `SPDX-License-Identifier = "0BSD"` to broad packaging file globs and named files.

### `sources/arch-packaging/packages/systemd/arch.conf`

- Status: `OK`
- Sample systemd-boot entry configuration shipped as reference (`bootctl` example asset).
- - Defines `title`, `linux`, `initrd`, and kernel `options` template with placeholder `PARTUUID` and filesystem type.

### `sources/arch-packaging/packages/systemd/loader.conf`

- Status: `OK`
- Minimal sample `loader.conf` for systemd-boot examples.
- - Single directive: `default arch.conf`.

### `sources/arch-packaging/packages/systemd/splash-arch.bmp`

- Status: `OUT_OF_SCOPE`
- Excluded from the active research scope.

### `sources/arch-packaging/packages/systemd/systemd-hook`

- Status: `OK`
- Shared ALPM post-transaction dispatcher script used by multiple `.hook` files.
- - Guard helpers: `skip_chrooted`, `systemd_live`, `udevd_live` prevent unsafe operations in chroots or non-booted roots.

### `sources/arch-packaging/packages/systemd/systemd-user.pam`

- Status: `OK`
- PAM policy for `systemd --user` service manager sessions.
- - Includes `system-login` for account and `system-auth` for session stack.

### `sources/arch-packaging/packages/systemd/systemd.install`

- Status: `OK`
- Pacman install scriptlet implementing post-install, post-upgrade, and post-remove lifecycle actions.
- - `post_common()`: runs `systemd-sysusers`, `journalctl --update-catalog`, ensures `/usr/bin/systemd-home-fallback-shell` exists in `etc/shells`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

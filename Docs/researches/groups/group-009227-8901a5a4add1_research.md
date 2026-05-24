### `sources/base-system/util-linux/Documentation/releases/v2.22-ReleaseNotes`
- **Purpose:** Captures the 2.22 transition release: libmount-first `mount/umount`, broad tag-based device addressing, and many command merges/new tools.
- **Important symbols/config:** `PARTUUID=`/`PARTLABEL=` tags; deprecated cryptoloop options (`mount encryption=`, `losetup -e/-E`); new `mount --source/--target`; `swapon --show`; `dmesg --follow --reltime`; build flags like `--disable-login`, `--disable-partx`, `--disable-kill`, `--enable-deprecated-mount`.
- **Dependencies:** Kernel 3.5 features for `/dev/kmsg` + `dmesg --follow`; PAM split (`/etc/pam.d/su-l` for `su -`); systemd socket activation support in `uuidd`; `libmount/libblkid/libuuid` refactors.
- **Integration role:** Establishes modern plumbing used by later releases (libmount behavior, tag resolution, shared utility helpers, non-recursive build system).
- **Risks:** CLI/output compatibility breaks (`partx` default output changed, fdisk geometry output changes), deprecations that become removals later, and behavior drift in mount/swap tooling.
- **Study notes:** Treat 2.22 as the baseline for “old-to-new” mount stack migration and for tracking when deprecated encryption and legacy output paths started sunset.

### `sources/base-system/util-linux/Documentation/releases/v2.23-ReleaseNotes`
- **Purpose:** Documents hard removals and namespace-era expansion (notably `nsenter`, updated `unshare`, recursive/all-target unmount semantics).
- **Important symbols/config:** Removed cryptoloop support; removed `arch`, `chkdupexe`, `ddate`; debug env moved to `LIBBLKID_DEBUG` (old `BLKID_DEBUG` dropped); new `umount --recursive --all-targets`, `mount x-mount.mkdir`, `kill` long-option/procps-compat path.
- **Dependencies:** Heavy Linux namespace/syscall coupling (`setns`, user/pid namespaces), stronger `/proc` and sysfs use, optional `libuser` path for `chfn/chsh`.
- **Integration role:** Bridges util-linux from “legacy compatibility” toward modern kernel/container workflows and pushes fdisk/libfdisk split further (GPT still marked experimental here).
- **Risks:** Script breakage from removed commands/flags, changed defaults (e.g., `swapon`/`losetup` overview output), and semantic changes in unmount behavior across namespaces.
- **Study notes:** Key milestone for deprecation-to-removal enforcement and for first-class namespace tooling in base-system utilities.

### `sources/base-system/util-linux/Documentation/releases/v2.24-ReleaseNotes`
- **Purpose:** Consolidates the libfdisk/libmount direction and introduces Python bindings (`pylibmount`) while keeping one final cycle of deprecated old mount implementation support.
- **Important symbols/config:** `--with-python[=2|3]`; fdisk/libfdisk UI unification with GPT UUID/name editing; new `last/lastb` implementation switch via `--enable-deprecated-last`; `dmesg --time-format` with ISO-8601; `wipefs --backup`; `swapon discard=`.
- **Dependencies:** Python runtime for bindings, `/etc/os-release` parsing (`agetty \S`), mount/libmount APIs, and file-backed backup behavior (`$HOME/wipefs-...bak`).
- **Integration role:** Prepares for full removal of old mount path and broadens util-linux from CLI-only to library/binding ecosystem.
- **Risks:** Dual-implementation period (`last`, mount stack) increases packaging/test matrix complexity; interface/output shifts across login/history and partition tooling.
- **Study notes:** The stable-release block contains date/text anomalies (e.g., “Jun 31”, version label mismatch), so treat this file as historical intent, not strict authoritative metadata.

### `sources/base-system/util-linux/Documentation/releases/v2.25-ReleaseNotes`
- **Purpose:** Finalizes removals (old mount implementation, `cytune`) and introduces `libsmartcols` as a core shared formatting layer across many commands.
- **Important symbols/config:** New stable `libsmartcols` API; `swapon --summary` deprecated in favor of `--show`; new `lslogins`; `terminal-colors.d(5)` customization (e.g., `/etc/terminal-colors.d/dmesg.scheme`); `logger --journald`; `findmnt/lsblk/...` migrations to smartcols.
- **Dependencies:** Stronger linkage among `libfdisk`, `libmount`, `libsmartcols`; systemd/journald integration paths; build-system granularity (`--disable-all-programs` + selective `--enable-*`).
- **Integration role:** Marks architectural shift to reusable libraries + consistent tabular/color output, with significant downstream impact on parsing and UI assumptions.
- **Risks:** Backward-compat issues from removed legacy commands and output model changes; parser fragility if consumers depended on pre-smartcols formatting.
- **Study notes:** Use this release as the “modern util-linux baseline”: lib-driven CLI behavior, configurable color policy, and more explicit build feature gating.

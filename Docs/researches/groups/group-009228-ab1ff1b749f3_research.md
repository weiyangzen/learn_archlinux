### `sources/base-system/util-linux/Documentation/releases/v2.26-ReleaseNotes`
- **Purpose:** Major transition release documenting broad refactors across partitioning, clock handling, logging, and library APIs.
- **Important symbols/configuration:** New `sfdisk` (libfdisk-based), `zramctl`, `--output <list>` in `fdisk/sfdisk`, `hwclock --update-drift`, `swapon -o`, `logger --id/--rfc3164/--rfc5424`, debug envs like `LIBMOUNT_DEBUG=all`.
- **Dependencies:** Tight coupling to kernel namespace behavior (`nsenter`, `unshare`), `/dev/zramN`, filesystem probing (`libblkid` UDF behavior), and shared libs (`libfdisk`, `libmount`, `libsmartcols`).
- **Integration role:** Establishes shared partitioning infrastructure (`libfdisk`) and script compatibility across `fdisk/cfdisk/sfdisk`; starts modernized debug and monitor APIs.
- **Risks:** Backward incompatibility for legacy `sfdisk` scripts/options/CHS assumptions; changed UDF LABEL interpretation; changed `hwclock` drift semantics can alter automation behavior.
- **Study notes:** Treat this as the baseline for later partition-tool behavior; verify automation that relied on old `sfdisk`/`hwclock` defaults.

### `sources/base-system/util-linux/Documentation/releases/v2.27-ReleaseNotes`
- **Purpose:** Consolidates namespace, JSON-output, and robustness work; introduces stronger defaults and large internal cleanup.
- **Important symbols/configuration:** `unshare --propagation=...` defaulting to `private`, persistent namespaces, `findmnt/lsblk/losetup/lslocks/sfdisk/lsipc --json`, `fdisk/sfdisk` readline build option, `--disable-colors-default`, `--disable-assert`.
- **Dependencies:** Kernel namespace support, signalfd/poll path for `script`, optional ncurses/python/readline in build.
- **Integration role:** Moves util-linux toward machine-readable output and safer namespace semantics; improves portability knobs in build system.
- **Risks:** Non-atomic `mount` `bind,ro`; tailf deprecation impact; color-by-default can affect scripts/tests expecting plain output.
- **Study notes:** For downstream packaging, review build flags introduced here and default behavior changes in namespace and color handling.

### `sources/base-system/util-linux/Documentation/releases/v2.28-ReleaseNotes`
- **Purpose:** Adds destructive-data-safety controls and namespace visibility tooling while expanding scheduling/logging/storage capabilities.
- **Important symbols/configuration:** Signature wiping on new labels (`--wipe=auto|never|always`), new `lsns`, `sfdisk --delete/--move-data/--reorder`, `blkdiscard --zeroout`, `chrt` deadline options, `losetup --direct-io`, `nsenter/unshare --cgroup`.
- **Dependencies:** Kernel cgroup namespace support, block-layer ioctls (`BLKZEROOUT`), enhanced libsmartcols formatting engine.
- **Integration role:** Strengthens disk/partition lifecycle tooling and introduces richer namespace inspection.
- **Risks:** Interactive default wiping can surprise users and destroy expected signatures; CVE-2016-2779 explicitly unresolved in this file.
- **Study notes:** Track wipe behavior carefully in scripted/non-interactive partition flows; validate namespace tooling expectations across kernels.

### `sources/base-system/util-linux/Documentation/releases/v2.29-ReleaseNotes`
- **Purpose:** Stabilization and verification-focused release with loop-device safety, GPT sizing control, and validation subcommands.
- **Important symbols/configuration:** `fdisk/sfdisk` GPT resize support and `--wipe-partitions=...`, `findmnt --verify`, `flock` no-fork mode, `losetup --nooverlap`, `libmount` shifting away from `/etc/mtab` default.
- **Dependencies:** Loop device semantics in kernel/userspace, mount table parsing assumptions, libsmartcols JSON/wrap behavior.
- **Integration role:** Hardens mount/loop interactions and adds stronger verification paths for fstab/swap/source checks.
- **Risks:** Security section still marks CVE-2016-2779 as unresolved; behavior differences from mtab handling can affect legacy environments.
- **Study notes:** Good checkpoint for mount/loop regression analysis; note this file includes duplicated trailing `write` bullets (doc hygiene concern for parsers).

### `sources/base-system/util-linux/Documentation/releases/v2.30-ReleaseNotes`
- **Purpose:** Feature-heavy release adding new tools and retiring deprecated ones, while deepening libsmartcols/libmount integration.
- **Important symbols/configuration:** New `blkzone`, `fincore`, `lsmem`, `chmem`; `tailf` removed; `column --table` reimplemented on libsmartcols; `fallocate` insert-range; libmount exit-code/message API.
- **Dependencies:** Zoned block command support (ZBC/ZAC), memory-hotplug/sysfs contexts for `lsmem/chmem`, tighter Linux-specific paths for some tools.
- **Integration role:** Expands util-linux from core admin utilities into richer observability and storage-control tools.
- **Risks:** `libblkid` hybrid media label source switch may regress unusual ISO/UDF mismatches; `hwclock` internal permission checks removed (policy now delegated to system permissions).
- **Study notes:** Treat as migration point for scripts still calling `tailf` and for consumers relying on old `column` behavior.

### `sources/base-system/util-linux/Documentation/releases/v2.31-ReleaseNotes`
- **Purpose:** Security-motivated terminal/session isolation work plus UUID and partitioning API expansion.
- **Important symbols/configuration:** `su --pty` (experimental), new `rfkill`, new `uuidparse`, libuuid UUID v3/v5 + templates, libfdisk BLKPG-based kernel notifications, `column --table-header-repeat`, build switch to `--runstatedir`.
- **Dependencies:** PTY/session control semantics, kernel BLKPG support, UUID hashing support paths.
- **Integration role:** Bridges CLI behavior and library-level kernel notification improvements, especially for safer in-use partition operations.
- **Risks:** CVE-2016-2779 mitigation is opt-in (`--pty`), not default; build-system `--runstatedir` change may break distro packaging assumptions.
- **Study notes:** Downstream integrators should explicitly audit `su/runuser` policy and runtime-dir packaging paths here.

### `sources/base-system/util-linux/Documentation/releases/v2.32-ReleaseNotes`
- **Purpose:** Refines calendar/math/time behavior, expands filesystem probing, and improves namespace/memory tooling.
- **Important symbols/configuration:** `cal --reform/--iso` + width-aware output, `dmesg --force-prefix`, `unshare --kill-child`, `lsns` netnsid/nsfs columns, libblkid LUKS2/mpool/VDO/Atari support, rfkill path move to `/usr/sbin`.
- **Dependencies:** Kernel namespace/netns metadata exposure, filesystem signature evolution, terminal width and multibyte handling.
- **Integration role:** Continues machine-readable and robustness trends while improving cross-platform and sanitizer-oriented build/test support.
- **Risks:** Path move for `rfkill` can break hardcoded automation; behavior changes in `cal` and multiline `dmesg` formatting can affect text comparisons.
- **Study notes:** Useful reference for compatibility when updating scripts that parse `cal`, `dmesg`, `lsns`, or assume rfkill location.

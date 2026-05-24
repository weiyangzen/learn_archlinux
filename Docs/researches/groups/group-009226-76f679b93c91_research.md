### [v2.13-ReleaseNotes](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/Documentation/releases/v2.13-ReleaseNotes)
- **Purpose:** First major `util-linux-ng` release snapshot (2007) showing architectural split-outs and build-system modernization.
- **Important symbols/config:** `--with-fsprobe={blkid,volume_id}`, `--with-audit`, `--with-selinux`, `SUID_CFLAGS/SUID_LDFLAGS`, `--enable-arch`; security fixes `CVE-2007-0822` (mount) and `CVE-2006-7108` (login).
- **Dependencies:** Externalized NFS helpers (`nfs-utils >=1.1.0`), fs detection via `libblkid` (e2fsprogs) or `libvolume_id` (udev), PAM/audit/SELinux optional build deps.
- **Integration role:** Establishes long-term direction: mount no longer bundles NFS/fs-detection internals; stronger autotools packaging knobs; broad regression-test expansion.
- **Risks:** Packaging breakage if helper binaries/libraries are missing; behavior shifts around mount option parsing/mtab; deprecated `arch(1)` handling can surprise scripts.
- **Study notes:** Treat as baseline for later migrations from e2fsprogs/udev libs into util-linux itself; track early mount/loop/fsprobe churn.

### [v2.14-ReleaseNotes](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/Documentation/releases/v2.14-ReleaseNotes)
- **Purpose:** Incremental stabilization and feature growth (2008), especially loop/mount usability and static-link support.
- **Important symbols/config:** `--enable-static-programs`; new options like mount `nofail`, losetup `--sizelimit/--associated`; deprecates losetup short `-s`; `CVE-2008-1926` audit-log injection fix.
- **Dependencies:** Static builds rely on correct `pkg-config` resolution; portability/non-Linux cleanups appear across many tools.
- **Integration role:** Bridges 2.13 to a cleaner tooling surface (tailf inotify rewrite, scriptreplay in C, improved fdisk math/labels).
- **Risks:** Short-option collisions (`-s`) and behavior differences in loop tooling; static-link environments may expose missing transitive deps.
- **Study notes:** Use this as the “deprecation warning” stage before larger internal library shifts in 2.15+.

### [v2.15-ReleaseNotes](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/Documentation/releases/v2.15-ReleaseNotes)
- **Purpose:** Major storage/ID stack transition point (2009): libblkid and fsck move toward util-linux ownership.
- **Important symbols/config:** `--with-fsprobe=builtin`; mkswap drops v0 format and adds destructive-safety checks; swapon `-f/--fixpgsz`; new `ipcmk`, `lscpu`; login `-h` now tied to PAM service expectations.
- **Dependencies:** Choice of probing backend (builtin libblkid vs e2fsprogs blkid vs deprecated volume_id); kernel-era assumptions around swap/page size.
- **Integration role:** Starts consolidating block identification and fsck into util-linux, reducing external coupling over time.
- **Risks:** Swap tooling behavior changes can break old automation; probing backend mismatch can alter LABEL/UUID resolution outcomes.
- **Study notes:** Key release for understanding why later versions remove external blkid/volume_id compatibility.

### [v2.16-ReleaseNotes](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/Documentation/releases/v2.16-ReleaseNotes)
- **Purpose:** Continues consolidation by importing `libuuid/uuidgen/uuidd`; introduces `switch_root`.
- **Important symbols/config:** `--disable-libblkid`, `--disable-switch_root`, `--disable-uuidd`, `--disable-libuuid`; explicit removal of `libvolume_id` linking for mount/umount/fsck.
- **Dependencies:** uuid stack now internal; stronger Linux syscall requirements for switch_root implementation (`openat` checks).
- **Integration role:** Reduces dependence on e2fsprogs/udev libraries and prepares consistent internal ABI/versioning.
- **Risks:** Builders relying on old external libs face compile/link failures; runtime path/state changes for `uuidd` files may affect service scripts.
- **Study notes:** Pair with 2.15 to map full blkid/uuid migration path and packaging implications.

### [v2.17-ReleaseNotes](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/Documentation/releases/v2.17-ReleaseNotes)
- **Purpose:** Big functional expansion (2010): new commands (`fallocate`, `unshare`, `wipefs`) and much deeper libblkid capabilities.
- **Important symbols/config:** New libblkid topology and partition-table APIs; many tools start using shared `c.h`; mount adds `--no-canonicalize`.
- **Dependencies:** Topology features depend on newer kernel ioctls/sysfs (2.6.31+ / 2.6.32+), with explicit fallbacks for older DM/MD/LVM paths.
- **Integration role:** Moves util-linux from “command bundle” toward reusable storage/kernel-introspection platform.
- **Risks:** Canonicalization and probing behavior changes can impact scripts expecting old path normalization or signature precedence.
- **Study notes:** Critical for understanding later fdisk alignment defaults and libblkid-centric ecosystem tooling.

### [v2.18-ReleaseNotes](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/Documentation/releases/v2.18-ReleaseNotes)
- **Purpose:** Introduces `libmount` and `findmnt`, plus admin tools `fsfreeze` and `swaplabel`.
- **Important symbols/config:** libmount marked unstable here; fdisk defaults shift away from DOS cylinder mode; new parse/size-suffix behavior (`MiB/GiB`, hex) across fallocate/losetup/mount.
- **Dependencies:** libmount parser model for `fstab/mtab/mountinfo`; continued reliance on libblkid for probing/PT metadata.
- **Integration role:** Establishes future replacement path for legacy mount option/state handling.
- **Risks:** fdisk default UX/units change can confuse legacy operators and automation; early libmount instability implies API churn.
- **Study notes:** Treat as “pre-adoption” phase for libmount-before-mount rewrite.

### [v2.19-ReleaseNotes](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/Documentation/releases/v2.19-ReleaseNotes)
- **Purpose:** Project renames back to `util-linux`; introduces `lsblk`; partx rewrite lands on libblkid.
- **Important symbols/config:** `--enable-libmount-mount` (experimental mount/umount integration), fsck `-l` whole-disk flock, swapon `discard`/`nofail`, fstrim new.
- **Dependencies:** Kernel/sysfs dependency for loop backing-file discovery (`/sys/dev/block/...`, kernel >=2.6.37 noted); libmount header rename to `libmount/libmount.h`.
- **Integration role:** First serious bridge from legacy mount code to libmount-driven behavior; expands block-device observability (`lsblk`).
- **Risks:** Experimental mount/libmount path may diverge from old semantics; kernel-feature assumptions can degrade behavior on older systems.
- **Study notes:** Good pivot point for tracking when tree output/structured output tools become central in scripts.

### [v2.20-ReleaseNotes](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/Documentation/releases/v2.20-ReleaseNotes)
- **Purpose:** API and UX maturation release: libmount declared stable; broad CLI modernization with long options and structured output.
- **Important symbols/config:** ddate default-off via `--enable-ddate`; dmesg major option expansion; `--pairs` output in findmnt/partx/lsblk; new `mountpoint`; simpleinit removed.
- **Dependencies:** External libblkid/libuuid linking removed entirely; stronger internal library requirement.
- **Integration role:** Consolidates utilities around shared parsing/output helpers (`tt`, `xalloc`, `strutils`) and stable libmount contract.
- **Risks:** Build/packaging setups expecting external e2fsprogs libs will fail; removed/deprecated utilities and changed default builds can break distro assumptions.
- **Study notes:** Important release for “stable interface” expectations around libmount and machine-readable outputs.

### [v2.21-ReleaseNotes](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/Documentation/releases/v2.21-ReleaseNotes)
- **Purpose:** Large operational rewrite cycle: new `chcpu` and `prlimit`; rewritten `login` and `losetup`; optional pure-libmount mount/umount.
- **Important symbols/config:** `--enable-new-mount`, `--enable-most-builds`; login becomes PAM-only with `/etc/login.defs` integration; losetup adds `--partscan` and loop-control API usage; blkid `-o udev` deprecation noted.
- **Dependencies:** losetup now assumes modern loop kernel APIs (`/dev/loop-control`, 64-bit ioctls, newer kernels); mount/umount behavior increasingly tied to libmount internals and `/run` state.
- **Integration role:** Marks transition from compatibility-focused code to modernized, analyzer-hardened, library-driven architecture.
- **Risks:** PAM-only login and rewritten losetup can break legacy environments/configs; experimental new mount path may differ in edge-case semantics.
- **Study notes:** Use as entry point when auditing modern util-linux behavior changes in auth, loop devices, and mount stack migration.

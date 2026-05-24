# Research: sources/base-system/systemd/src/include/override/linux/bpf_insn.h

Source group: `group-008666-e27907aec5b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/include/override/linux/audit.h`
- **Purpose:** Compatibility shim over kernel `linux/audit.h`, with optional `libaudit` exposure and backfilled constants for mixed kernel/userspace header versions.
- **Important symbols/config:**
  - `#if HAVE_AUDIT` gates `#include <libaudit.h>`.
  - Backfills + ABI guards: `AUDIT_SERVICE_START`=`1130`, `AUDIT_SERVICE_STOP`=`1131`, `MAX_AUDIT_MESSAGE_LENGTH`=`8970`.
  - `static_assert(...)` enforces value stability if already defined upstream.
- **Dependencies:** `linux/audit.h`, optional `libaudit.h`, `assert.h`.
- **Integration role:** Lets systemd code consume audit constants uniformly regardless of distro kernel header age, while detecting silent value drift at compile time.
- **Risks:** Build break if upstream changes numeric values intentionally; `HAVE_AUDIT` mismatch can cause missing declarations or unused integration paths.
- **Study notes:** Pattern here is “define-if-missing, assert-if-present”; this is a recurring strategy across override headers.

### `sources/base-system/systemd/src/include/override/linux/bpf_insn.h`
- **Purpose:** Adds missing helper macro `BPF_JMP_A(OFF)` on top of kernel `linux/bpf_insn.h`.
- **Important symbols/config:**
  - `BPF_JMP_A(OFF)` constructs `struct bpf_insn` for unconditional jump (`BPF_JMP | BPF_JA`).
- **Dependencies:** `linux/bpf_insn.h`; relies on symbols historically from `linux/filter.h`.
- **Integration role:** Normalizes BPF instruction construction in userland code when some libc/kernel header combos omit this macro.
- **Risks:** If struct layout/macros evolve, this local macro could diverge semantically.
- **Study notes:** Check call sites for assumptions on signedness/range of `off` (`off16` semantics).

### `sources/base-system/systemd/src/include/override/linux/fs.h`
- **Purpose:** Supplies filesystem constants missing from some exported UAPI headers.
- **Important symbols/config:**
  - `EXT4_IOC_RESIZE_FS` ioctl definition.
  - `FILEID_KERNFS` file handle type tag.
- **Dependencies:** `linux/fs.h`, ioctl macro availability via included chain.
- **Integration role:** Enables features like ext4 resize ioctl use and fsid/fileid handling without depending on newest kernel header exports.
- **Risks:** ioctl/type value mismatch would be critical; compile-time guard only checks presence, not behavior.
- **Study notes:** Comments include kernel commit provenance, useful for minimum-kernel/header archaeology.

### `sources/base-system/systemd/src/include/override/linux/keyctl.h`
- **Purpose:** Backfills keyring permission constants/types when `linux/key.h` pieces are absent from visible headers.
- **Important symbols/config:**
  - `typedef int32_t key_serial_t`.
  - Permission masks for `POS/USR/GRP/OTH` domains (`*_VIEW`, `*_READ`, etc., plus `*_ALL`).
  - `static_assert(KEY_OTH_ALL == 0x0000003f)` when already defined.
- **Dependencies:** `linux/keyctl.h`, `stdint.h`.
- **Integration role:** Allows consistent keyctl-related permission manipulation in user space across header variants.
- **Risks:** Partial-definition scenarios can be tricky if only some macros exist; this header keys off `KEY_POS_VIEW` presence.
- **Study notes:** Bit layout reflects Linux key permission encoding; useful when decoding permission integers in logs/tests.

### `sources/base-system/systemd/src/include/override/linux/magic.h`
- **Purpose:** Large compatibility layer for filesystem/superblock magic constants not exported (or removed) in various kernel versions/distros.
- **Important symbols/config:**
  - Backfills many magic values (e.g., `MQUEUE_MAGIC`, `SHIFTFS_MAGIC`, `NTFS3_SUPER_MAGIC`, `CONFIGFS_MAGIC`, etc.).
  - Uses `static_assert` to detect conflicting upstream definitions.
  - Comments track introduction/removal commits and non-mainline variants.
- **Dependencies:** `linux/magic.h`, `assert.h`.
- **Integration role:** Supports runtime filesystem type identification logic in systemd code across diverse kernels.
- **Risks:** High maintenance surface; any stale constant causes mis-detection at runtime or compile asserts on header updates.
- **Study notes:** This file encodes kernel history assumptions; review periodically against current upstream and distro patchsets.

### `sources/base-system/systemd/src/include/override/linux/nsfs.h`
- **Purpose:** Extends `linux/nsfs.h` with namespace root inode constants and missing `FILEID_NSFS`.
- **Important symbols/config:**
  - `PROC_*_INIT_INO` constants for IPC/UTS/USER/PID/CGROUP/TIME namespaces.
  - `FILEID_NSFS`=`0xf1` if absent.
- **Dependencies:** `linux/nsfs.h`; uses `ino_t` and `UINT32_C` via transitive includes.
- **Integration role:** Helps identify “initial namespace” objects and nsfs file handle typing in namespace-aware logic.
- **Risks:** Assumes stable kernel internal inode assignments; if kernel internals shift, detection heuristics may break.
- **Study notes:** Constants are from kernel-internal sources, not strict UAPI; treat as pragmatic compatibility data.

### `sources/base-system/systemd/src/include/override/linux/sctp.h`
- **Purpose:** Include-order fix wrapper for SCTP UAPI header.
- **Important symbols/config:**
  - Forces `#include <arpa/inet.h>` before `#include_next <linux/sctp.h>`.
- **Dependencies:** `arpa/inet.h`, `linux/sctp.h`.
- **Integration role:** Prevents compile issues where kernel SCTP header assumes network types/macros are predeclared.
- **Risks:** Low; primarily guards against fragile include dependencies.
- **Study notes:** Signals historical header hygiene issue; include this wrapper instead of raw `linux/sctp.h` in project code.

### `sources/base-system/systemd/src/include/override/linux/xfs.h`
- **Purpose:** Defines missing XFS ioctl interfaces and structs when not exported by kernel public headers.
- **Important symbols/config:**
  - `XFS_IOC_FSGEOMETRY` + `struct xfs_fsop_geom` (`xfs_fsop_geom_t`).
  - `XFS_IOC_FSGROWFSDATA` + `struct xfs_growfs_data` (`xfs_growfs_data_t`).
- **Dependencies:** `linux/ioctl.h`, `stdint.h`; relies on ABI conventions used by `xfsprogs/libxfs`.
- **Integration role:** Enables querying/growing XFS filesystems from user space even with incomplete kernel header exports.
- **Risks:** ABI drift risk if kernel/xfsprogs definitions change; struct packing/layout must stay exact for ioctl correctness.
- **Study notes:** This is an ABI-sensitive shim; validate against target distro’s xfsprogs/kernel pair during upgrades.


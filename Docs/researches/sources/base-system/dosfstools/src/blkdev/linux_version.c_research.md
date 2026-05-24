# Research: sources/base-system/dosfstools/src/blkdev/linux_version.c

Source group: `group-001485-040d14345ab7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dosfstools/src/blkdev/README`
- **Purpose:** Provenance note: `blkdev.[ch]` and `linux_version.[ch]` were imported from `util-linux` at git revision `42f536ee8`.
- **Important symbols/config:** None; this is metadata only.
- **Dependencies:** Human/maintenance dependency on upstream `util-linux` history for diffs and bug tracking.
- **Integration role:** Establishes where this compatibility layer came from, useful for rebasing or auditing behavior.
- **Risks:** Code drift from upstream fixes if local copy is not periodically synced.
- **Study notes:** When investigating bugs, compare local files against util-linux at the pinned revision and newer upstream versions.

## `sources/base-system/dosfstools/src/blkdev/blkdev.c`
- **Purpose:** Cross-platform block-device helpers: detect block devices, derive size/sectors, query logical/physical sector size, alignment, geometry, partition start, CD-ROM capability, and SCSI type names.
- **Important symbols/configuration:** `is_blkdev`, `blkdev_find_size`, `blkdev_get_size`, `blkdev_get_sector_size`, `blkdev_get_physector_size`, `blkdev_is_misaligned`, `blkdev_get_geometry`, `blkdev_get_start`, `blkdev_scsi_type_to_name`; behavior is heavily gated by `#ifdef` ioctl/platform macros (`BLKGETSIZE64`, `DIOCGMEDIASIZE`, `FDGETPRM`, `HDIO_GETGEO`, etc.).
- **Dependencies:** POSIX (`fstat`, `lseek`, `read`, `ioctl`), OS headers (`linux/hdreg.h`, `linux/fd.h`, BSD disk headers), local `blkdev.h` and `linux_version.h`.
- **Integration role:** Provides low-level device introspection likely consumed by dosfstools utilities before filesystem operations (size/layout decisions, compatibility checks).
- **Risks:**
  - `blkdev_get_physector_size`: `ioctl(fd, BLKPBSZGET, &sector_size)` appears to pass `int **` instead of `int *` (likely bug).
  - `blkdev_get_size`: if `fstat` fails, subsequent `S_ISBLK(st.st_mode)` uses uninitialized `st`.
  - Fallback `blkdev_find_size` probes by `lseek/read`; can be slow or unsuitable on some special devices, and mutates file offset.
  - `blkdev_find_size` returns `off_t`; assigning `-1` to `unsigned long long *bytes` can yield huge wrapped value.
  - Legacy geometry APIs (`HDIO_GETGEO`) are deprecated and may be unreliable on modern storage.
- **Study notes:** Track which `#ifdef` path is active on target OS/kernel; many behaviors depend on compile-time headers and runtime ioctl availability.

## `sources/base-system/dosfstools/src/blkdev/blkdev.h`
- **Purpose:** Public interface and portability shim for block-device operations, including fallback ioctl macro definitions.
- **Important symbols/configuration:** `DEFAULT_SECTOR_SIZE`, Linux ioctl fallback defines (`BLKGETSIZE64`, `BLKSSZGET`, `BLKPBSZGET`, `BLKALIGNOFF`, etc.), `HDIO_GETGEO` + `struct hd_geometry` fallback, SCSI type constants, function prototypes.
- **Dependencies:** System ioctl/type headers; optional Solaris/macOS compatibility headers; compile-time feature macros (`HAVE_SYS_IOCCOM_H`, `HAVE_SYS_MKDEV_H`, `__linux__`, `APPLE_DARWIN`).
- **Integration role:** Central contract used by callers in dosfstools; also normalizes missing kernel/userland definitions for older platforms.
- **Risks:** Locally defined ioctl constants can diverge from platform headers; correctness depends on architecture/ABI assumptions in `_IO/_IOR/_IOW` usage.
- **Study notes:** Treat this as the API boundary; verify callers respect return conventions (`0` success, `-1` failure) and output pointer semantics.

## `sources/base-system/dosfstools/src/blkdev/linux_version.c`
- **Purpose:** Runtime kernel-version detection for Linux-specific behavior gating.
- **Important symbols/configuration:** `get_linux_version()` caches result in static `kver`; uses `uname()` + `sscanf("%d.%d.%d", ...)`; encodes via `KERNEL_VERSION`.
- **Dependencies:** `sys/utsname.h`, local `linux_version.h`.
- **Integration role:** Used in `blkdev_get_size` to avoid known broken `BLKGETSIZE64` behavior on specific old kernel ranges.
- **Risks:** Parsing assumes numeric `major.minor.patch` prefix; unexpected release formats collapse to `0` (conservative fallback).
- **Study notes:** Cache avoids repeated `uname` calls; version `0` should be interpreted as “unknown/unparseable,” not necessarily ancient kernel.

## `sources/base-system/dosfstools/src/blkdev/linux_version.h`
- **Purpose:** Header for kernel-version helpers and portable `KERNEL_VERSION` macro fallback.
- **Important symbols/configuration:** Conditional include of `<linux/version.h>`; fallback `#define KERNEL_VERSION(a,b,c)`.
- **Dependencies:** Build macro `HAVE_LINUX_VERSION_H`.
- **Integration role:** Decouples callers from direct kernel-header availability while preserving version-comparison logic.
- **Risks:** If external headers define differing semantics (unlikely), mixed usage could cause subtle comparison inconsistencies.
- **Study notes:** Small but critical for compatibility logic in `blkdev.c`; keep synchronized with expectations of callers comparing encoded versions.


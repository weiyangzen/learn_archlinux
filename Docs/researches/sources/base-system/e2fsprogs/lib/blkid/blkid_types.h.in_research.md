# Research: sources/base-system/e2fsprogs/lib/blkid/blkid_types.h.in

Source group: `group-001525-88ade8f3ab2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/lib/blkid/Android.bp`
- **Purpose:** Soong build definition for Android `libext2_blkid` shared/static-capable C library.
- **Important symbols/config:** `name: "libext2_blkid"`, broad target availability (`host`, `vendor`, `ramdisk`, `recovery`), `unique_host_soname`, source list mirrors core blkid modules.
- **Dependencies:** `shared_libs: ["libext2_uuid"]`, `header_libs: ["libext2-headers"]`, defaults from `e2fsprogs-defaults`.
- **Integration role:** Android-side counterpart of autotools build; enables cross-platform host/device builds (including `darwin`/`windows` toggles).
- **Risks/study notes:** Source list must stay in sync with upstream Makefile; split between Android and autotools can drift.

### `sources/base-system/e2fsprogs/lib/blkid/Makefile.in`
- **Purpose:** Autotools-era build/test/install orchestration for `libblkid`.
- **Important symbols/config:** `OBJS`, `SRCS`, ELF/BSD library version vars, generated headers (`blkid_types.h`, `blkid.h`), `blkid.pc`, test targets (`tst_*`, `test_probe`, `tst_types`).
- **Dependencies:** Links with static `libblkid` + `libuuid`; uses top-level make fragments (`@MAKEFILE_*@`) and `config.status`.
- **Integration role:** Produces library, CLI test binaries, man page, pkg-config metadata, install/uninstall flows.
- **Risks/study notes:** Legacy rules and many generated artifacts; test coverage exists but mostly module-level executables, not modern unit framework.

### `sources/base-system/e2fsprogs/lib/blkid/blkid.h.in`
- **Purpose:** Public libblkid API contract.
- **Important symbols/config:** opaque handles (`blkid_dev`, `blkid_cache`), flags (`BLKID_DEV_*`), lookup/probe/iterate/tag/version function prototypes.
- **Dependencies:** Includes `<blkid/blkid_types.h>` for integer typedefs.
- **Integration role:** Stable external API used by callers and by `misc/blkid.c`.
- **Risks/study notes:** API is cache-centric and mutable; caller must manage returned heap strings and cache lifecycle correctly.

### `sources/base-system/e2fsprogs/lib/blkid/blkid.pc.in`
- **Purpose:** `pkg-config` metadata for downstream compile/link.
- **Important symbols/config:** `Requires.private: uuid`, include paths for both `${includedir}/blkid` and `${includedir}`, `Libs: -lblkid`.
- **Dependencies:** version templated from `@E2FSPROGS_VERSION@`.
- **Integration role:** Primary integration surface for external builds.
- **Risks/study notes:** Private dependency on `uuid` means static linkers depend on correct pkg-config usage.

### `sources/base-system/e2fsprogs/lib/blkid/blkidP.h`
- **Purpose:** Internal data model and private APIs.
- **Important symbols/config:** core structs (`blkid_struct_dev`, `blkid_struct_tag`, `blkid_struct_cache`), flags (`BLKID_BID_FL_*`, `BLKID_BIC_FL_*`), probe timing constants, debug masks, internal helper prototypes.
- **Dependencies:** public `blkid.h` + internal `list.h`.
- **Integration role:** Shared internal contract across all implementation C files.
- **Risks/study notes:** Central mutable state with intrusive lists; misuse can corrupt global cache/tag indices.

### `sources/base-system/e2fsprogs/lib/blkid/blkid_types.h.in`
- **Purpose:** Portable fixed-width type shim (`__u8`/`__s64` etc.) generated from configure checks.
- **Important symbols/config:** `@ASM_TYPES_HEADER@`, `@SIZEOF_*@` conditionals, fallback typedefs, include guards keyed to Linux/ext2 type headers.
- **Dependencies:** configure-time substitution.
- **Integration role:** foundational type definitions used by public and probe structure layouts.
- **Risks/study notes:** Legacy compatibility layer; correctness depends on configure results and platform headers.

### `sources/base-system/e2fsprogs/lib/blkid/cache.c`
- **Purpose:** Cache object lifecycle (`blkid_get_cache`, `blkid_put_cache`, `blkid_gc_cache`).
- **Important symbols/config:** `safe_getenv()` hardening for `BLKID_FILE`, global `blkid_debug_mask`, default cache path fallback.
- **Dependencies:** `read.c` (`blkid_read_cache`), `save.c` (`blkid_flush_cache`), list/tag/dev cleanup helpers.
- **Integration role:** entry point for most workflows; owns in-memory cache and persistence boundaries.
- **Risks/study notes:** Environment handling is security-sensitive; cleanup paths rely on list integrity to avoid leaks/dangling entries.

### `sources/base-system/e2fsprogs/lib/blkid/dev.c`
- **Purpose:** Device object allocation/free and public device iteration API.
- **Important symbols/config:** `blkid_new_dev`, `blkid_free_dev`, iterator magic `DEV_ITERATE_MAGIC`, search filtering via `blkid_dev_set_search`.
- **Dependencies:** tag subsystem (`blkid_free_tag`, `blkid_dev_has_tag`), cache list fields.
- **Integration role:** exposes controlled traversal without leaking internal list representation.
- **Risks/study notes:** Iterator struct stores raw pointers into mutable lists; concurrent mutation is unsafe.

### `sources/base-system/e2fsprogs/lib/blkid/devname.c`
- **Purpose:** Device discovery by pathname and system-wide probing (`blkid_get_dev`, `blkid_probe_all`, `blkid_probe_all_new`).
- **Important symbols/config:** `probe_one`, `/proc/partitions` scanning, DM/LVM/EVMS priority heuristics (`BLKID_PRI_*`), stale duplicate cleanup logic.
- **Dependencies:** `devno.c` reverse lookup, `probe.c` verification, filesystem/proc/sysfs interfaces.
- **Integration role:** populates cache with real block devices and assigns priority for ambiguous tags.
- **Risks/study notes:** Heavy Linux-specific assumptions and legacy subsystem hooks; probing heuristics can miss edge naming schemes.

### `sources/base-system/e2fsprogs/lib/blkid/devno.c`
- **Purpose:** Resolve major/minor `dev_t` to device path; string helper allocation wrappers.
- **Important symbols/config:** `blkid_strndup`, BFS-like directory traversal via `dir_list`, `blkid__scan_dir`, default roots (`/devices`, `/devfs`, `/dev`).
- **Dependencies:** `stat/lstat/opendir/readdir`, internal disk-device predicate.
- **Integration role:** fallback path resolver used during probing and cache repair.
- **Risks/study notes:** Recursive directory exploration can be expensive; depends on filesystem visibility and permissions.

### `sources/base-system/e2fsprogs/lib/blkid/getsize.c`
- **Purpose:** Determine byte size of block device/regular file.
- **Important symbols/config:** multi-path ioctl strategy (`BLKGETSIZE64`, `BLKGETSIZE`, `DIOCGMEDIASIZE`, etc.), final binary-search fallback using `valid_offset`.
- **Dependencies:** platform ioctls, `blkid_llseek`.
- **Integration role:** needed for probes like MD RAID metadata at device tail.
- **Risks/study notes:** Legacy kernel/version checks and many conditional paths; fallback probing can be slow on unusual devices.

### `sources/base-system/e2fsprogs/lib/blkid/libblkid.3.in`
- **Purpose:** User-facing manpage template for library behavior and usage.
- **Important symbols/config:** documents cache file (`/etc/blkid.tab`), `BLKID_FILE` override, linking instructions.
- **Dependencies:** substituted by build version/date.
- **Integration role:** operational guidance for admins/developers.
- **Risks/study notes:** Historical statements may lag implementation details (e.g., supported filesystems or current default behavior).

### `sources/base-system/e2fsprogs/lib/blkid/list.h`
- **Purpose:** Minimal intrusive doubly-linked-list implementation (Linux-kernel style).
- **Important symbols/config:** `list_head`, `list_add(_tail)`, `list_del`, `list_for_each(_safe)`, `list_entry`.
- **Dependencies:** `stddef.h`/offset math only.
- **Integration role:** core container primitive for device/tag/cache indexing.
- **Risks/study notes:** No type safety; misuse causes memory corruption silently.

### `sources/base-system/e2fsprogs/lib/blkid/llseek.c`
- **Purpose:** 64-bit seek abstraction across kernels/libc/platforms.
- **Important symbols/config:** Linux compatibility path (`my_llseek`, syscall fallback), `do_compat` handling for `ENOSYS`, overflow guarding.
- **Dependencies:** platform `lseek` variants/syscalls.
- **Integration role:** enables large-offset reads in probe/getsize code.
- **Risks/study notes:** Legacy syscall branches are brittle and hard to test on modern systems.

### `sources/base-system/e2fsprogs/lib/blkid/probe.c`
- **Purpose:** Filesystem/volume signature detection and metadata extraction (TYPE/LABEL/UUID/etc.).
- **Important symbols/config:** huge `type_array` magic table; per-FS probe functions; `blkid_verify`; special MD RAID handling; cache revalidation timing logic.
- **Dependencies:** `probe.h` on-disk structs, `uuid` library, low-level I/O helpers, many OS files (`/proc/filesystems`, modules.dep).
- **Integration role:** functional core that turns raw device data into searchable tags and trusted cache entries.
- **Risks/study notes:** Very large legacy codepath with many format-specific parsers; parsing robustness and false positives/negatives are key audit areas.

### `sources/base-system/e2fsprogs/lib/blkid/probe.h`
- **Purpose:** Probe engine schema: superblock structs, magic definitions, endian helpers, probe context types.
- **Important symbols/config:** `struct blkid_probe`, `struct blkid_magic`, extensive packed on-disk structures for ext*, FAT, NTFS, HFS+, LVM2, Btrfs, exFAT, etc.
- **Dependencies:** `blkid_types.h`, compiler packing attributes.
- **Integration role:** binary layout contract consumed by `probe.c`.
- **Risks/study notes:** Struct packing/alignment/endian correctness is critical; any mismatch breaks detection.

### `sources/base-system/e2fsprogs/lib/blkid/read.c`
- **Purpose:** Parse on-disk blkid cache file into in-memory cache.
- **Important symbols/config:** line parser (`parse_dev`, `parse_tag`), token extraction `NAME="value"`, guarded reread using file mtime and `BLKID_BIC_FL_CHANGED`.
- **Dependencies:** device/tag setters, stdio + file metadata.
- **Integration role:** fast startup path avoiding full device scans.
- **Risks/study notes:** Parser is permissive/legacy and not full XML despite XML-like format; malformed cache handling is best-effort.

### `sources/base-system/e2fsprogs/lib/blkid/resolve.c`
- **Purpose:** High-level resolution APIs for tag-to-device and device-to-tag queries.
- **Important symbols/config:** `blkid_get_tag_value`, `blkid_get_devname`, optional internal cache creation/cleanup, token parsing fallback.
- **Dependencies:** cache API, tag lookup functions.
- **Integration role:** convenience layer commonly used by callers/CLI behavior.
- **Risks/study notes:** Returns heap-allocated strings; caller ownership and null-handling are easy error points.

### `sources/base-system/e2fsprogs/lib/blkid/save.c`
- **Purpose:** Serialize cache back to disk safely.
- **Important symbols/config:** `save_dev` formatting, temp-file strategy via `mkstemp`, backup `filename.old`, changed-flag gating.
- **Dependencies:** filesystem permissions/stat/link/rename semantics.
- **Integration role:** persistence endpoint for probe/cache updates.
- **Risks/study notes:** Write policy skips non-writable caches silently; cross-platform rename/link semantics can vary.

### `sources/base-system/e2fsprogs/lib/blkid/tag.c`
- **Purpose:** Tag object lifecycle, mutation, iteration, and indexed lookup by tag.
- **Important symbols/config:** `blkid_set_tag`, cache-wide tag heads (`bic_tags`), iterator API (`TAG_ITERATE_MAGIC`), `blkid_find_dev_with_tag` priority-based selection.
- **Dependencies:** list internals, cache probing (`blkid_probe_all(_new)`), verify path.
- **Integration role:** central metadata index enabling fast `LABEL=` / `UUID=` resolution.
- **Risks/study notes:** Coupled dual-list bookkeeping (`bit_tags` + `bit_names`) is subtle; corruption risk if free/set ordering is wrong.

### `sources/base-system/e2fsprogs/lib/blkid/test_probe.in`
- **Purpose:** Shell harness to regression-test probe output against fixture results.
- **Important symbols/config:** decompress `.img.bz2` fixtures, regenerate swap images for endian variance, compare `tst_probe` output to `.results`.
- **Dependencies:** `bunzip2`, `dd`, optional `mkswap`, `cmp`, `diff`.
- **Integration role:** practical compatibility check for filesystem signature detection.
- **Risks/study notes:** Environment/tool-version sensitive (especially `mkswap -U` handling).

### `sources/base-system/e2fsprogs/lib/blkid/tst_types.c`
- **Purpose:** Sanity test ensuring generated `blkid_types.h` sizes are correct.
- **Important symbols/config:** runtime `sizeof` assertions for `__u8`..`__s64`.
- **Dependencies:** generated header + standard runtime.
- **Integration role:** protects portability assumptions from configure/type regressions.
- **Risks/study notes:** Basic but important guard for ABI/layout-sensitive probe structs.

### `sources/base-system/e2fsprogs/lib/blkid/version.c`
- **Purpose:** Library version reporting helpers.
- **Important symbols/config:** `lib_version`/`lib_date` from top-level `version.h`, `blkid_parse_version_string`, `blkid_get_library_version`.
- **Dependencies:** build-time e2fsprogs version macros.
- **Integration role:** provides runtime version/date metadata to callers.
- **Risks/study notes:** Numeric parser strips dots and stops at first non-digit; suitable for simple comparison but not full semver semantics.


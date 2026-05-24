# Research: sources/base-system/util-linux/disk-utils/mkfs.cramfs.8.adoc

Source group: `group-009235-7a06e68ce91d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/disk-utils/fsck.c`
- **Purpose:** Generic `fsck` frontend that schedules filesystem checks (parallel when safe), resolves `fstab` entries, dispatches to `fsck.<type>`, aggregates statuses, and handles cancellation/progress/stats.
- **Important symbols/config:** `struct fsck_instance`, `struct fsck_fs_data`; globals like `doall`, `serialize`, `lockdisk`, `ignore_mounted`, `max_running`; env `FSTAB_FILE`, `FSCK_FORCE_ALL_PARALLEL`, `FSCK_MAX_INST`; lock dir `"/run/fsck"`.
- **Dependencies:** `libmount` (`mnt_table_*`, `mnt_fs_*`), `blkid` (`blkid_devno_to_wholedisk`, device resolution), util-linux helpers (`strutils`, `monotonic`, `exitcodes`, i18n).
- **Integration role:** Top-level orchestrator for per-FS checkers (`fsck.ext*`, `fsck.minix`, etc.); used by boot/runtime maintenance flows.
- **Risks:** Heavy global mutable state; many compatibility branches (`-t`, passno, mounted checks); lock/progress behavior depends on runtime `/sys` and signal timing.
- **Study notes:** Focus on `check_all()`, `disk_already_active()`, `execute()/wait_one()/wait_many()`, and `ignore()` filtering pipeline.

## `sources/base-system/util-linux/disk-utils/fsck.cramfs.8.adoc`
- **Purpose:** Man page for `fsck.cramfs`.
- **Important symbols/config:** Documents `-v`, `-b`, `--extract[=dir]`; notes `-a`/`-y` are ignored.
- **Dependencies:** Includes shared help/version/footer adoc fragments.
- **Integration role:** User-facing contract for the implementation in `fsck.cramfs.c`.
- **Risks:** Limited repair semantics; mostly validation/extraction behavior.
- **Study notes:** Exit status mapping (0/4/8/16) is key for frontend compatibility.

## `sources/base-system/util-linux/disk-utils/fsck.cramfs.c`
- **Purpose:** Validates cramfs images (superblock, CRC, inode/data layout) and optionally extracts contents.
- **Important symbols/config:** `test_super()`, `test_crc()`, `expand_fs()`; endianness handling via `cramfs_is_big_endian`; extraction controls `opt_extract`, `extract_dir`, `blksize`.
- **Dependencies:** `zlib` inflate/CRC32, `cramfs.h` helpers, `blkdev_get_size()` for block devices.
- **Integration role:** Filesystem-specific checker invoked directly or via generic `fsck`.
- **Risks:** Extraction path creation and metadata restoration are privileged operations; many hard-fail validations (`errx`) can abort early.
- **Study notes:** Data boundary invariants (`start_dir/end_dir/start_data/end_data`) and symlink/file decompression checks define correctness.

## `sources/base-system/util-linux/disk-utils/fsck.minix.8.adoc`
- **Purpose:** Man page for Minix filesystem checker.
- **Important symbols/config:** Modes `--repair`, `--auto`, `--force`, `--list`, `--super`, warnings about mounted filesystems.
- **Dependencies:** Shared man-page includes.
- **Integration role:** Operational semantics for `fsck.minix.c`.
- **Risks:** Explicitly warns mounted-FS checks are dangerous.
- **Study notes:** Exit code composition (3/4/7/8/16) matters for automation.

## `sources/base-system/util-linux/disk-utils/fsck.minix.c`
- **Purpose:** Consistency checker/repair tool for Minix v1/v2/v3 metadata, maps, inode link counts, and zone usage.
- **Important symbols/config:** `Inode/Inode2` overlays; `check()/check2()`, `recursive_check*()`, `check_counts*()`; interactive `ask()` with `rpmatch`; `repair`, `automatic`, `force`.
- **Dependencies:** `minix_programs.h`, `bitops`, `ismounted`, direct block I/O (`lseek/read/write`), termios signal-safe restoration.
- **Integration role:** Specialized checker used standalone or via generic `fsck`.
- **Risks:** In-place repair writes metadata/bitmaps; complex duplicated v1/v2 logic can diverge; interactive mode depends on TTY state.
- **Study notes:** Trace flow: `read_superblock()` → `read_tables()` → traversal/link/zone counting → optional writeback (`write_tables()`).

## `sources/base-system/util-linux/disk-utils/isosize.8.adoc`
- **Purpose:** Man page for reporting ISO9660 filesystem size.
- **Important symbols/config:** `-x` sector view, `-d` divisor scaling.
- **Dependencies:** Shared help/footer includes.
- **Integration role:** Documents script-friendly output semantics of `isosize`.
- **Risks:** Users may confuse image file size with filesystem payload size.
- **Study notes:** Exit codes include partial/all-failed multi-input handling.

## `sources/base-system/util-linux/disk-utils/isosize.c`
- **Purpose:** Reads ISO9660 primary volume descriptor fields and prints computed filesystem size.
- **Important symbols/config:** `is_iso()`, `isosize()`; reads offsets `0x8000`, `0x8050`, `0x8080`; options `-x`, `-d`.
- **Dependencies:** `iso9660.h` (`isonum_733`, `isonum_723`), util-linux i18n/arg helpers.
- **Integration role:** Lightweight inspection tool for scripts and diagnostics.
- **Risks:** Minimal validation (`warnx` if signature mismatch) but still computes values; uses `int` for sector counts.
- **Study notes:** Multi-file processing returns aggregate status (`32` all failed, `64` some failed).

## `sources/base-system/util-linux/disk-utils/meson.build`
- **Purpose:** Build manifest wiring disk-utils binaries, sources, and manpages.
- **Important symbols/config:** `*_sources`, `*_manadocs`; conditional additions (`selinux_utils_c`, `ismounted_c`, `monotonic_c`).
- **Dependencies:** Meson variables from parent build (`lib_selinux`, shared source fragments).
- **Integration role:** Defines compilation/link composition for all listed utilities.
- **Risks:** Source list drift can silently drop features/docs.
- **Study notes:** Cross-check this file when adding/removing options needing shared modules.

## `sources/base-system/util-linux/disk-utils/minix_programs.h`
- **Purpose:** Shared Minix superblock/inode accessor layer for mkfs/fsck implementations across FS versions.
- **Important symbols/config:** `fs_version`, `Super`/`Super3` macros; inline getters (`get_ninodes`, `get_nzones`, `first_zone_data`, etc.).
- **Dependencies:** `minix.h` structs/constants; expects globals defined by callers.
- **Integration role:** Centralizes version-dispatch logic to reduce duplication.
- **Risks:** Macro/global coupling is brittle; wrong `fs_version` corrupts interpretation.
- **Study notes:** Understand this header first before reviewing Minix mkfs/fsck codepaths.

## `sources/base-system/util-linux/disk-utils/mkfs.8.adoc`
- **Purpose:** Man page for deprecated generic `mkfs` frontend.
- **Important symbols/config:** `-t/--type`, `-V` verbosity/dry-run behavior, forwards FS-specific options.
- **Dependencies:** Shared man includes.
- **Integration role:** Compatibility shim documentation.
- **Risks:** Generic frontend option parsing limitations are called out in BUGS.
- **Study notes:** Emphasizes using `mkfs.<type>` directly.

## `sources/base-system/util-linux/disk-utils/mkfs.bfs.8.adoc`
- **Purpose:** Man page for creating SCO BFS filesystems.
- **Important symbols/config:** `--inodes`, `--vname`, `--fname`, `--lock`; `-c/-l` ignored.
- **Dependencies:** Shared includes plus lock environment docs.
- **Integration role:** User contract for `mkfs.bfs.c`.
- **Risks:** Label fields have unclear consumer semantics.
- **Study notes:** Locking defaults off but recommended.

## `sources/base-system/util-linux/disk-utils/mkfs.bfs.c`
- **Purpose:** Creates BFS superblock, inode table, and root directory entries on a device/file.
- **Important symbols/config:** BFS structs (`bfssb`, `bfsi`, `bfsde`), constants (`BFS_BLOCKSIZE`, `BFS_SUPER_MAGIC`), options for inode count and labels.
- **Dependencies:** `blkdev_*` size/lock helpers, endian conversion macros, util-linux parsing/i18n.
- **Integration role:** Filesystem-specific creator under disk-utils suite.
- **Risks:** Strict inode cap (512); assumes 512-byte block model; writes metadata directly.
- **Study notes:** Layout math (`ino_blocks`, `data_blocks`, root inode span) is the correctness core.

## `sources/base-system/util-linux/disk-utils/mkfs.c`
- **Purpose:** Deprecated frontend that resolves `mkfs.<type>` and `execvp`s it.
- **Important symbols/config:** `DEFAULT_FSTYPE` (`ext2`), `-t`, `-V` (single vs repeated behavior).
- **Dependencies:** PATH lookup via `execvp`; util-linux i18n/warn helpers.
- **Integration role:** Backward-compatible wrapper only.
- **Risks:** Minimal validation; mostly argument forwarding.
- **Study notes:** Option parsing intentionally stops early to pass FS-specific args through.

## `sources/base-system/util-linux/disk-utils/mkfs.cramfs.8.adoc`
- **Purpose:** Man page for building cramfs images.
- **Important symbols/config:** `-b`, `-e`, `-N`, `-i`, `-n`, `-p`, `-z`, `-E`, `-l`; notes `-s` ignored.
- **Dependencies:** Shared man includes.
- **Integration role:** Defines behavioral contract and limits (file/FS size constraints).
- **Risks:** Read-only FS limitations and truncation constraints are operationally significant.
- **Study notes:** Endianness and lock options should match runtime environment expectations.

## `sources/base-system/util-linux/disk-utils/mkfs.cramfs.c`
- **Purpose:** Builds compressed cramfs image from directory tree, optional inserted image, duplicate-file dedup, and CRC/superblock generation.
- **Important symbols/config:** `struct entry` tree; `parse_directory()`, `write_directory_structure()`, `write_data()`, `do_compress()`; flags `opt_holes`, `opt_pad`, `opt_errors`.
- **Dependencies:** `zlib` compression/CRC, `md5` for dedup candidate filtering, `cramfs.h` inode/super helpers, `blkdev_lock`.
- **Integration role:** Producer side complement to `fsck.cramfs`.
- **Risks:** Large anonymous mmap for whole image; truncation warnings for uid/gid/name/size/device fields; hard max image size bound.
- **Study notes:** Track offset accounting carefully (padding, inserted image, dir/data sections, 4-byte alignment).

## `sources/base-system/util-linux/disk-utils/mkfs.minix.8.adoc`
- **Purpose:** Man page for creating Minix filesystems.
- **Important symbols/config:** version selectors `-1/-2/-3`, `--namelength`, `--inodes`, `--check`, `--badblocks`, `--lock`.
- **Dependencies:** Shared includes plus lock environment docs.
- **Integration role:** User-facing interface for `mkfs.minix.c`.
- **Risks:** Backward-compatible `size-in-blocks` argument can be misused.
- **Study notes:** Version-dependent name length rules are strict.

## `sources/base-system/util-linux/disk-utils/mkfs.minix.c`
- **Purpose:** Creates Minix v1/v2/v3 filesystem structures, optional bad-block scan/import, root inode, `.badblocks` inode, maps/superblock writeout.
- **Important symbols/config:** `struct fs_control`; `setup_tables()`, `check_blocks()`, `make_root_inode()`, `make_bad_inode()`; shared accessors from `minix_programs.h`.
- **Dependencies:** `blkdev` sizing/lock, `ismounted`, `all-io`, `bitops`, direct block writes.
- **Integration role:** Main Minix filesystem constructor in util-linux.
- **Risks:** Complex version branches and map math; bad-block handling consumes data zones and can fail on sparse good blocks.
- **Study notes:** Verify sequence: parse options/version rules → determine size → init tables/maps → optional bad-block population → inode creation → persistent write.

## `sources/base-system/util-linux/disk-utils/mkswap.8.adoc`
- **Purpose:** Man page for initializing swap areas on devices or files.
- **Important symbols/config:** `--file/--size`, `--uuid`, `--label`, `--endianness`, `--offset`, `--check`, `--force`, `--lock`, `--verbose`.
- **Dependencies:** Shared includes; environment docs for blkid/locking.
- **Integration role:** Operational spec for `mkswap.c`.
- **Risks:** Warns about first-block erasure behavior and partition-table safety.
- **Study notes:** Notes section includes architecture limits and swapfile caveats.

## `sources/base-system/util-linux/disk-utils/mkswap.c`
- **Purpose:** Creates swap header/signature, manages UUID/label, checks blocks/extents, wipes conflicting signatures, and prepares swap files/devices.
- **Important symbols/config:** `struct mkswap_control`; `init_signature_page()`, `wipe_device()`, `write_header_to_device()`; endianness enum; constants like `SIGNATURE_OFFSET`.
- **Dependencies:** `blkdev`, `swapheader.h`, optional `libuuid`, `libblkid`, SELinux APIs, fiemap/ioctl support, file allocation APIs.
- **Integration role:** Core swap provisioning utility across block devices and files.
- **Risks:** Conditional feature matrix affects behavior by build/kernel; destructive wiping unless prevented by partition-table detection.
- **Study notes:** Understand ordering: size/page validation → open/lock → optional checks → wipe → fill header fields → write signature page.

## `sources/base-system/util-linux/disk-utils/partx.8.adoc`
- **Purpose:** Man page for listing/adding/deleting/updating kernel partition table entries.
- **Important symbols/config:** Actions `--add/--delete/--update/--show`; range `--nr`; formats `--raw/--pairs`; `--sector-size`, `--type`.
- **Dependencies:** Shared includes plus smartcols env docs.
- **Integration role:** Defines kernel-notification behavior distinct from partition editing.
- **Risks:** Clarifies it does not modify on-disk partition tables.
- **Study notes:** `-` whole-disk override and negative `--nr` ranges are important advanced semantics.

## `sources/base-system/util-linux/disk-utils/partx.c`
- **Purpose:** Parses partition tables via `libblkid`, prints formatted partition info, and issues add/delete/update ioctls to kernel.
- **Important symbols/config:** action enum (`ACT_*`), column model (`infos[]`, `-o`), range handling (`ul_parse_range`, recount helpers), loop-device association for regular files.
- **Dependencies:** `libblkid`, `libsmartcols`, util-linux `partx.h` ioctl wrappers, `sysfs`, `loopdev`.
- **Integration role:** Central partition-table introspection and kernel sync tool in disk-utils.
- **Risks:** Complex range semantics (including negatives); update path combines delete/add/resize fallback; loop-device behavior depends on kernel loop partscan support.
- **Study notes:** Key flows: argument normalization (`device` vs `wholedisk`) and action-specific functions (`add_parts`, `del_parts`, `upd_parts`, `show_parts`).

## `sources/base-system/util-linux/disk-utils/raw.8.adoc`
- **Purpose:** Man page for binding/querying Linux raw character devices.
- **Important symbols/config:** bind syntax, `-q`, `-a`, unbinding via major/minor `0`.
- **Dependencies:** Shared man includes.
- **Integration role:** Documents legacy raw-I/O interface.
- **Risks:** Cache coherency/alignment caveats and deprecation in favor of `O_DIRECT` patterns.
- **Study notes:** Behavior differences between raw and buffered block access are central.

## `sources/base-system/util-linux/disk-utils/raw.c`
- **Purpose:** Userland control utility for `RAW_SETBIND`/`RAW_GETBIND` ioctls.
- **Important symbols/config:** `open_raw_ctl()`, `query()`, `bind()`; constants `RAW_NR_MINORS`, exit codes `EXIT_RAW_ACCESS/EXIT_RAW_IOCTL`.
- **Dependencies:** Linux raw ioctl headers (`linux/raw.h`, `linux/major.h`), raw control device paths from `pathnames.h`.
- **Integration role:** Legacy admin tool for raw device mapping.
- **Risks:** Hard dependency on kernel raw interface/device nodes; parsing/validation around minor numbers is strict.
- **Study notes:** `-qa` iterates up to `8191`, with compatibility logic for kernels supporting fewer minors.

## `sources/base-system/util-linux/disk-utils/resizepart.8.adoc`
- **Purpose:** Man page for informing kernel of a partition’s new length.
- **Important symbols/config:** positional args `device partition length`; length in 512-byte sectors.
- **Dependencies:** Shared includes.
- **Integration role:** Thin wrapper contract around kernel resize ioctl behavior.
- **Risks:** Does not modify on-disk partition tables.
- **Study notes:** Intended to pair with external partition table modifications.

## `sources/base-system/util-linux/disk-utils/resizepart.c`
- **Purpose:** Resolves partition start from sysfs and invokes kernel resize ioctl via `partx_resize_partition`.
- **Important symbols/config:** `get_partition_start()`, main arg parsing and conversion with `strtou32_or_err`/`strtou64_or_err`.
- **Dependencies:** `sysfs` helpers (`ul_new_sysfs_path`, `sysfs_blkdev_partno_to_devno`), `partx.h`, util-linux common helpers.
- **Integration role:** Minimal utility bridging CLI arguments to partition-resize kernel call.
- **Risks:** Requires accurate sysfs metadata and block-device access; failures are fatal.
- **Study notes:** Length argument is passed as absolute sector count, not delta.


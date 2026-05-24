# Research: sources/base-system/util-linux/disk-utils/blockdev.8.adoc

Source group: `group-009234-223afbe72df4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/disk-utils/Makemodule.am`
- **Purpose:** Automake build manifest for `disk-utils` binaries, tests, and manpages.
- **Important symbols/config:** `BUILD_*` feature gates (e.g., `BUILD_FDISK`, `BUILD_PARTX`, `BUILD_CFDISK`), static variants via `HAVE_STATIC_*`, optional libs via `BUILD_LIBUUID`, `BUILD_LIBBLKID`, `HAVE_SELINUX`, `HAVE_SLANG`.
- **Dependencies:** Internal libs (`libcommon.la`, `libfdisk.la`, `libsmartcols.la`, `libtcolors.la`, `libmount.la`, `libblkid.la`, `libuuid.la`) plus system libs (`READLINE`, `NCURSES/SLANG`, `SELINUX`, `zlib`).
- **Integration role:** Central wiring point that decides which tools are built and which docs are installed.
- **Risks/study notes:** Build output is highly config-sensitive; static targets can diverge from dynamic ones if flags/libs differ.

## FILE: `sources/base-system/util-linux/disk-utils/addpart.8.adoc`
- **Purpose:** Man page for `addpart`, a kernel partition-table notification wrapper.
- **Important symbols/config:** Positional args `device partition start length` (start/length in 512-byte sectors).
- **Dependencies:** References related tools (`delpart`, `fdisk`, `partx`, `partprobe`); includes shared manpage snippets.
- **Integration role:** Documents behavior that complements, but does not modify, on-disk partition tables.
- **Risks/study notes:** Emphasizes ioctl-only behavior to avoid user confusion with partition editors.

## FILE: `sources/base-system/util-linux/disk-utils/addpart.c`
- **Purpose:** Minimal CLI that opens a disk and calls `partx_add_partition()`.
- **Important symbols/config:** `usage()`, `getopt_long` for `--help/--version`, strict `argc == 5`, parse helpers `strtou32_or_err`/`strtou64_or_err`.
- **Dependencies:** `partx.h`, `strutils.h`, util-linux common error/NLS helpers.
- **Integration role:** Script-friendly primitive used when users/tools need to notify kernel about a partition without rewriting disklabel.
- **Risks/study notes:** No explicit locking; wrong sector math can notify invalid ranges; operates directly on kernel view.

## FILE: `sources/base-system/util-linux/disk-utils/blockdev.8.adoc`
- **Purpose:** Man page for `blockdev`, exposing block-device ioctls via CLI.
- **Important symbols/config:** `--report`, many `--get*`/`--set*` commands, multi-command/multi-device semantics.
- **Dependencies:** Kernel ioctl support and `/proc/partitions` for global reporting.
- **Integration role:** Operational/diagnostic control surface for low-level block properties.
- **Risks/study notes:** Distinguishes ephemeral fd-scoped settings (e.g., `--setbsz`) from persistent device properties.

## FILE: `sources/base-system/util-linux/disk-utils/blockdev.c`
- **Purpose:** Command dispatcher for block ioctls and report mode.
- **Important symbols/config:** `struct bdc` command table (`name`, ioctl code, arg type, flags), `FL_NOPTR`, `FL_NORESULT`, custom `--getsz` via `blkdev_get_sectors`.
- **Dependencies:** `blkdev.h`, `sysfs.h`, `pathnames.h`, kernel ioctls (`BLK*`), `/proc/partitions`.
- **Integration role:** Provides a stable CLI mapping over many kernel ioctls without custom code per command path.
- **Risks/study notes:** Mixed command/device parsing is subtle; failures are fatal per run; report path relies on sysfs metadata and may show `N/A` start sector.

## FILE: `sources/base-system/util-linux/disk-utils/cfdisk.8.adoc`
- **Purpose:** Man page for interactive curses-based partition editor.
- **Important symbols/config:** Key commands (`n`, `d`, `r`, `t`, `W`, etc.), `--read-only`, `--zero`, `--sector-size`, `--lock`, color option.
- **Dependencies:** libfdisk/libsmartcols behavior is documented through user-level commands and script interoperability.
- **Integration role:** User-facing, safer interactive alternative with in-memory edits until explicit write.
- **Risks/study notes:** Warns about destructive write path and kernel reread limitations after write.

## FILE: `sources/base-system/util-linux/disk-utils/cfdisk.c`
- **Purpose:** Full-screen TUI partition editor built on libfdisk + curses/slang.
- **Important symbols/config:** `struct cfdisk` state machine, menu stack (`menu_push/pop`), `lines_refresh()`, `ui_run()`, `main_menu_action()`, ask callback bridge for `fdisk_ask`.
- **Dependencies:** `libfdisk`, `libsmartcols`, optional `libmount`, curses/slang backends, util-linux UI/debug/color/string helpers.
- **Integration role:** High-level interactive frontend that manipulates libfdisk context and writes via `fdisk_write_disklabel`.
- **Risks/study notes:** Complex signal/resize/input handling, many UI states, and destructive actions (`W`) require careful testing around edge cases, terminal variants, and read-only/device-in-use flows.

## FILE: `sources/base-system/util-linux/disk-utils/cramfs.h`
- **Purpose:** Shared on-disk structure definitions/utilities for cramfs tools.
- **Important symbols/config:** `CRAMFS_MAGIC`, `CRAMFS_SIGNATURE`, inode/superblock structs, flag constants, endianness conversion APIs, zlib decompression API declarations.
- **Dependencies:** Endianness macros and bitfield layout assumptions; zlib-backed implementation elsewhere.
- **Integration role:** ABI contract between cramfs checker/creator/common code.
- **Risks/study notes:** Bitfield portability is inherently fragile across compilers/architectures; this header is central to correctness.

## FILE: `sources/base-system/util-linux/disk-utils/cramfs_common.c`
- **Purpose:** Endianness conversion helpers for cramfs superblock/inode formats.
- **Important symbols/config:** `u32_toggle_endianness()`, `super_toggle_endianness()`, `inode_toggle_endianness()`, `inode_to_host()/inode_from_host()`.
- **Dependencies:** `swab32` from util-linux bitops; struct layout from `cramfs.h`.
- **Integration role:** Shared low-level transform layer used by cramfs read/write tools.
- **Risks/study notes:** Manual byte/bit reshuffling around packed bitfields is high-risk and hard to audit; tests across endian variants are critical.

## FILE: `sources/base-system/util-linux/disk-utils/delpart.8.adoc`
- **Purpose:** Man page for `delpart`, kernel partition removal notification wrapper.
- **Important symbols/config:** Positional args `device partition`; explicitly ioctl-only semantics.
- **Dependencies:** Cross-references partition tooling (`addpart`, `partx`, `fdisk`).
- **Integration role:** Complements `addpart` for kernel partition table updates.
- **Risks/study notes:** Clarifies that no on-disk partition editing occurs.

## FILE: `sources/base-system/util-linux/disk-utils/delpart.c`
- **Purpose:** Minimal CLI to call `partx_del_partition()`.
- **Important symbols/config:** `argc == 3`, `--help/--version`, numeric parse via `strtou32_or_err`.
- **Dependencies:** `partx.h`, util-linux common/NLS/error helpers.
- **Integration role:** Lightweight scripting utility to tell kernel to drop one partition entry.
- **Risks/study notes:** No explicit lock coordination; affects kernel view immediately on success.

## FILE: `sources/base-system/util-linux/disk-utils/fdformat.8.adoc`
- **Purpose:** Man page for low-level floppy formatting tool.
- **Important symbols/config:** Track range options (`--from`, `--to`), verification/repair controls (`--no-verify`, `--repair`).
- **Dependencies:** Linux floppy stack assumptions and legacy device naming.
- **Integration role:** Niche legacy utility in disk-utils set.
- **Risks/study notes:** Explicitly excludes USB floppy support; destructive low-level operation.

## FILE: `sources/base-system/util-linux/disk-utils/fdformat.c`
- **Purpose:** Implements low-level floppy format and optional verification loops via floppy ioctls.
- **Important symbols/config:** `FDFMTBEG/FDFMTTRK/FDFMTEND`, `FDGETPRM`, track/head iteration, repair retry loop checking `FD_FILL_BYTE`.
- **Dependencies:** `<linux/fd.h>`, block-device open helper, util-linux parse/error helpers.
- **Integration role:** Direct hardware/media maintenance path for classic floppy devices.
- **Risks/study notes:** Hardware/driver dependent behavior; verification failures exit hard; not applicable to modern USB floppy workflows.

## FILE: `sources/base-system/util-linux/disk-utils/fdisk-list.c`
- **Purpose:** Shared listing/reporting backend for `fdisk`/`sfdisk` style outputs.
- **Important symbols/config:** `list_disk_geometry()`, `list_disklabel()`, `list_freespace_get_table()`, `next_proc_partition()`, dynamic column selection via `init_fields()`.
- **Dependencies:** `libfdisk`, `libsmartcols`, `sysfs`, `/proc/partitions`, util-linux color/tty/string helpers.
- **Integration role:** Centralizes table rendering, free-space reporting, and device enumeration.
- **Risks/study notes:** Complex filtering for whole disks vs partitions; global static field-selection state can be tricky in repeated calls.

## FILE: `sources/base-system/util-linux/disk-utils/fdisk-list.h`
- **Purpose:** Public interface for fdisk listing helpers and shared wipe-mode enum.
- **Important symbols/config:** `WIPEMODE_AUTO/NEVER/ALWAYS`, `wipemode_from_string()` parser, function prototypes for listing and device iteration.
- **Dependencies:** `cctype.h` for case-insensitive comparison helper.
- **Integration role:** Contract header used by `fdisk.c` and related modules.
- **Risks/study notes:** Small but foundational; enum semantics must stay consistent with CLI option parsing.

## FILE: `sources/base-system/util-linux/disk-utils/fdisk-menu.c`
- **Purpose:** Command menu system and command dispatch layer for interactive `fdisk`.
- **Important symbols/config:** Menu descriptors (`menu_generic`, label-specific menus), `process_fdisk_menu()`, callbacks (`generic_menu_cb`, `gpt_menu_cb`, `dos_menu_cb`, etc.), script read/write helpers.
- **Dependencies:** `fdisk.h`, label-specific helpers (`pt-sun.h`, `pt-mbr.h`), global state from `fdisk.c` (`device_is_used`, `original_layout`, wipe mode).
- **Integration role:** Bridges keypress commands to libfdisk operations and nested-label context switching.
- **Risks/study notes:** Key collision/visibility logic is nontrivial; nested context transitions (GPT↔MBR, BSD-in-MBR) are high-complexity paths.

## FILE: `sources/base-system/util-linux/disk-utils/fdisk.8.adoc`
- **Purpose:** Main man page for `fdisk`, covering interactive and list modes.
- **Important symbols/config:** Extensive options (`-l`, `-x`, `-o`, `-w/-W`, `--lock`, geometry overrides), scripting notes, disklabel behavior, DOS compatibility caveats.
- **Dependencies:** Documents behavior tied to libfdisk/libblkid/libsmartcols and kernel block semantics.
- **Integration role:** Primary operator reference for disk partition table workflows.
- **Risks/study notes:** Clearly warns about legacy CHS guidance and destructive implications; output compatibility not guaranteed for scripts.

## FILE: `sources/base-system/util-linux/disk-utils/fdisk.c`
- **Purpose:** Main `fdisk` program entry, CLI parsing, interactive ask loop, and orchestration with libfdisk.
- **Important symbols/config:** Global modes (`wipemode`, `pwipemode`), `get_user_reply()`, ask handlers (`ask_number`, `ask_offset`, etc.), partition helpers (`resize_partition`, `change_partition_type`, discard paths), main action modes (`ACT_LIST`, `ACT_SHOWSIZE`, interactive).
- **Dependencies:** `libfdisk`, optional `readline`, `poll`, block ioctls, shared modules (`fdisk-menu`, `fdisk-list`).
- **Integration role:** Top-level control plane for listing, editing, writing, and reread behavior.
- **Risks/study notes:** High-stakes destructive tool; signal/input path and wipe-policy logic are subtle; behavior differs between interactive and noninteractive contexts.

## FILE: `sources/base-system/util-linux/disk-utils/fdisk.h`
- **Purpose:** Shared header for fdisk program modules.
- **Important symbols/config:** Debug masks/macros, exported globals (`pwipemode`, `original_layout`, `device_is_used`, `is_interactive`), cross-module prototypes.
- **Dependencies:** Pulls in libfdisk plus shared utility headers.
- **Integration role:** Keeps `fdisk.c`, `fdisk-menu.c`, and listing code synchronized on APIs and global process state.
- **Risks/study notes:** Global mutable state increases coupling; changes here ripple across multiple translation units.

## FILE: `sources/base-system/util-linux/disk-utils/fsck.8.adoc`
- **Purpose:** Man page for `fsck` frontend that dispatches to filesystem-specific checkers.
- **Important symbols/config:** Aggregated exit-code bitmask semantics, `-A` scheduling rules, locking (`-l`), parallelism controls (`FSCK_MAX_INST`, `FSCK_FORCE_ALL_PARALLEL`), pass-through option behavior after `--`.
- **Dependencies:** `/etc/fstab`, `PATH` lookup for `fsck.<fstype>`, environment variables, systemd boot note.
- **Integration role:** Defines orchestration policy and operator expectations for filesystem checks at boot and manually.
- **Risks/study notes:** Parallel vs serialized checking tradeoffs are operationally important; option pass-through is intentionally limited and can surprise script users.


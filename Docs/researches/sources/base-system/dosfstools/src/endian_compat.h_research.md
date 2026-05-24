# Research: sources/base-system/dosfstools/src/endian_compat.h

Source group: `group-001483-9aa6e7a3ac9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dosfstools/src/Makefile.am`
- **Purpose:** Automake build graph for `fsck.fat`, `mkfs.fat`, `fatlabel`, and helper `testdevinfo`.
- **Important symbols/config:** `AM_CFLAGS` (strict warnings), shared source groups (`charconv_common_sources`, `fscklabel_common_sources`, `devinfo_common_sources`), optional `COMPAT_SYMLINKS` install/uninstall hooks.
- **Dependencies:** Links char conversion via `$(LIBICONV)`; mkfs/testdevinfo include `blkdev/`.
- **Integration role:** Centralizes source composition so shared FAT logic is reused across binaries.
- **Risks:** Build/link behavior changes if `HAVE_ICONV`/`LIBICONV` or compat symlink option is misconfigured.
- **Study notes:** Good map for module ownership and which files are shared vs tool-specific.

### `sources/base-system/dosfstools/src/boot.c`
- **Purpose:** Boot-sector and label/serial handling for FAT12/16/32, including FSINFO and backup boot sector logic.
- **Important symbols/config:** `read_boot`, `alloc_rootdir_entry`, `check_backup_boot`, `read_fsinfo`, `write_label`, `remove_label`, `pretty_label`, FAT thresholds (`FAT12_THRESHOLD`, `FAT16_THRESHOLD`).
- **Dependencies:** Uses I/O layer (`fs_read/fs_write/fs_test`), FAT traversal (`next_cluster`, `set_fat`, `cluster_start`), globals/options (`atari_format`, `verbose`, `n_files`), char conversion (`dos_char_to_printable`).
- **Integration role:** Initializes `DOS_FS` geometry/state used by fsck and fatlabel; also performs label persistence in both boot sector and directory entry.
- **Risks:** Many mutation paths are interactive and write directly to disk metadata; incorrect cluster/root handling can corrupt root directory chains.
- **Study notes:** Key entrypoint for filesystem interpretation; verify assumptions around logical sector size, FAT32 root handling, and backup/FSINFO synchronization.

### `sources/base-system/dosfstools/src/boot.h`
- **Purpose:** Public interface for boot/label operations.
- **Important symbols/config:** Prototypes for `read_boot`, label/serial writers, volume-entry find/allocation.
- **Dependencies:** Relies on `DOS_FS`, `DIR_ENT`, and `off_t` definitions from shared headers.
- **Integration role:** Contract between boot logic and callers (`fsck.fat`, `fatlabel`, FAT recovery code).
- **Risks:** `alloc_rootdir_entry` requires strict caller contract (`pattern` with `%d`, exactly 11 chars when expanded).
- **Study notes:** Header comments document behavioral expectations better than many call sites.

### `sources/base-system/dosfstools/src/charconv.c`
- **Purpose:** DOS codepage ↔ locale/wchar conversion layer, with iconv path and CP850 fallback.
- **Important symbols/config:** `set_dos_codepage`, `local_string_to_dos_string`, `dos_string_to_wchar_string`, `wchar_string_to_dos_string`, internal CP850 tables/transliteration.
- **Dependencies:** `iconv` when available, locale (`setlocale`, `nl_langinfo`), wide-char functions.
- **Integration role:** Used by fsck/fatlabel/mkfs for safe label and filename display/validation across encodings.
- **Risks:** Static one-time initialization and global converter state; conversion failures surface as stderr + false return and must be checked by callers.
- **Study notes:** Fallback behavior is limited to CP850 without iconv; portability and UX depend on this module.

### `sources/base-system/dosfstools/src/charconv.h`
- **Purpose:** API surface for DOS codepage conversion.
- **Important symbols/config:** `DEFAULT_DOS_CODEPAGE 850`, conversion function prototypes.
- **Dependencies:** Requires `wchar_t` in consumers (indirectly through prototypes).
- **Integration role:** Shared boundary used by label validation and name formatting modules.
- **Risks:** Caller must pass correct buffer sizes and check boolean returns.
- **Study notes:** Minimal but central abstraction point for encoding policy.

### `sources/base-system/dosfstools/src/check.c`
- **Purpose:** Core fsck traversal/repair engine for directory entries, cluster chains, dirty bits, and label consistency.
- **Important symbols/config:** `scan_root`, `check_file`, `check_dir`, `test_file`, `handle_dot`, `check_dirty_bits`, `check_label`; macros `FSTART`, `MODIFY`, `MODIFY_START`.
- **Dependencies:** FAT ops, boot ops, LFN parser, file-attribute directives, I/O writes, char conversion and label validation.
- **Integration role:** Main integrity pass invoked by `fsck.fat`; orchestrates detection + interactive/noninteractive fixes.
- **Risks:** Heavy in-place metadata rewriting; recursive scans and restart paths can be complex; interactive branching affects determinism.
- **Study notes:** Most repair policy lives here; follow call flow `scan_root -> subdirs -> check_*` when auditing behavior.

### `sources/base-system/dosfstools/src/check.h`
- **Purpose:** Exposes fsck high-level checks to callers.
- **Important symbols/config:** `check_dirty_bits`, `scan_root`, `check_label`.
- **Dependencies:** `DOS_FS`.
- **Integration role:** Narrow facade from CLI (`fsck.fat.c`) into repair engine.
- **Risks:** None in header itself; semantics depend on global mode flags.
- **Study notes:** Useful to identify phase boundaries in fsck pipeline.

### `sources/base-system/dosfstools/src/common.c`
- **Purpose:** Shared runtime utilities: fatal error paths, allocation helpers, interactive prompts, Atari detection, volume ID generation, label validation.
- **Important symbols/config:** Globals `interactive`, `write_immed`, `atari_format`, `program_name`; functions `die/pdie`, `get_choice`, `get_line`, `generate_volume_id`, `validate_volume_label`.
- **Dependencies:** `charconv` for lowercase detection via wchar conversion; termios/time/syscalls.
- **Integration role:** Cross-cutting support for all tools; defines user interaction behavior and common validation.
- **Risks:** Global state drives behavior across modules; `get_choice` recursion for quit path requires careful terminal handling.
- **Study notes:** `validate_volume_label` bitmask contract is relied on by mkfs/fatlabel/fsck label logic.

### `sources/base-system/dosfstools/src/common.h`
- **Purpose:** Shared declarations/globals for utility layer.
- **Important symbols/config:** `OFF_MAX`, extern mode globals, function prototypes with format/noreturn attributes.
- **Dependencies:** standard integer/types headers.
- **Integration role:** Common include root for most C units.
- **Risks:** Broad header encourages global coupling.
- **Study notes:** Attributes improve compile-time checking of formatted error functions.

### `sources/base-system/dosfstools/src/device_info.c`
- **Purpose:** Detect device/file characteristics for mkfs safety and geometry decisions.
- **Important symbols/config:** `get_device_info`, `is_device_mounted`, Linux-specific `get_block_linux_info`, `device_info_clueless`.
- **Dependencies:** `blkdev` helpers, stat/ioctl/sysfs parsing, mount table APIs.
- **Integration role:** Feeds mkfs with type/size/geometry/partition/children information to set defaults and block unsafe operations.
- **Risks:** Sysfs heuristics can vary by kernel/environment; partial detection yields `-1` unknown fields.
- **Study notes:** Linux path is deep and safety-relevant (`has_children`, `partition`, virtual/removable classification).

### `sources/base-system/dosfstools/src/device_info.h`
- **Purpose:** Types and API for device metadata.
- **Important symbols/config:** `enum device_type`, `struct device_info`, `device_info_verbose`, function prototypes.
- **Dependencies:** None beyond standard C.
- **Integration role:** Stable schema consumed by mkfs and test helper.
- **Risks:** Callers must interpret `-1` as unknown, not false.
- **Study notes:** Distinguishes safety-critical device classes (fixed vs virtual vs file).

### `sources/base-system/dosfstools/src/endian_compat.h`
- **Purpose:** Endianness abstraction across platforms.
- **Important symbols/config:** Includes `<endian.h>`/`<sys/endian.h>` or defines byte-swap macros via Apple `OSByteOrder`.
- **Dependencies:** Configure-time `HAVE_*` macros.
- **Integration role:** Underpins all on-disk little-endian parsing/writing.
- **Risks:** Build hard-fails (`#error`) if no supported endian API is found.
- **Study notes:** Core portability shim; correctness-critical for FAT metadata fields.

### `sources/base-system/dosfstools/src/fat.c`
- **Purpose:** FAT table load/compare/fix/update and cluster ownership bookkeeping.
- **Important symbols/config:** `read_fat`, `set_fat`, `get_fat`, `next_cluster`, `reclaim_free`, `reclaim_file`, `update_free`, `cluster_start`.
- **Dependencies:** boot/check/common/io modules, global options (`fat_table`, `verbose`, `rw`).
- **Integration role:** Central mutation engine for chain edits and orphan recovery used by fsck and boot/rootdir allocation paths.
- **Risks:** Multi-FAT reconciliation and FAT12 nibble packing are error-prone; wrong writes can cascade corruption.
- **Study notes:** Ownership table (`cluster_owner`) is key to cross-link detection and reclamation logic.

### `sources/base-system/dosfstools/src/fat.h`
- **Purpose:** Public FAT operation interface.
- **Important symbols/config:** Prototypes for FAT read/write/traversal/reclaim/update routines.
- **Dependencies:** `DOS_FS`, `DOS_FILE`, `off_t`.
- **Integration role:** Shared contract across fsck, boot, and repair modules.
- **Risks:** API allows powerful mutations; callers must ensure valid cluster ranges.
- **Study notes:** Comments clearly document semantics of special cluster values (`-1`, `-2`).

### `sources/base-system/dosfstools/src/fatlabel.c`
- **Purpose:** CLI tool to read/change/reset FAT volume label or volume ID.
- **Important symbols/config:** `handle_label`, `handle_volid`, option parsing (`-i`, `-r`, `-c`), globals mirroring fsck runtime flags.
- **Dependencies:** boot/fat/io/common/charconv/check(file validation helpers).
- **Integration role:** Thin UI over shared library logic; reuses fs structures and label/serial writers.
- **Risks:** Validation depends on selected codepage; writes require FAT32 FAT loading/release path.
- **Study notes:** Good example of minimal integration with core modules vs fsck’s full repair flow.

### `sources/base-system/dosfstools/src/file.c`
- **Purpose:** 8.3 filename formatting/parsing and file action descriptor tree (`drop`/`undelete`) support.
- **Important symbols/config:** `file_name`, `file_cvt`, `file_add`, `file_cd`, `file_type`, `file_modify`, `file_unused`; global `fp_root`.
- **Dependencies:** char conversion for printable output, common alloc/error helpers, `msdos_fs` constants.
- **Integration role:** Supports fsck command-line per-path actions and consistent short-name presentation.
- **Risks:** Static output buffers and mutable descriptor tree; ambiguity handling is strict and can abort.
- **Study notes:** Bridges user-facing path syntax and fixed-width DOS name encoding.

### `sources/base-system/dosfstools/src/file.h`
- **Purpose:** Interface/type definitions for file action descriptors and name conversion.
- **Important symbols/config:** `FD_TYPE`, `FDSC`, function prototypes.
- **Dependencies:** `msdos_fs.h` for name length constants.
- **Integration role:** Shared by fsck scan logic and CLI option handlers.
- **Risks:** Descriptor tree is manual-memory managed.
- **Study notes:** Keeps fsck “planned actions” decoupled from on-disk scan phase.

### `sources/base-system/dosfstools/src/fsck.fat.c`
- **Purpose:** `fsck.fat` main program: option parsing, scan/repair orchestration, final commit policy.
- **Important symbols/config:** flags (`rw`, `interactive`, `write_immed`, `boot_only`, `verify`, etc.), main loop `while (read_fat..., scan_root...)`.
- **Dependencies:** all core modules (`boot`, `fat`, `check`, `file`, `io`, `charconv`, `common`).
- **Integration role:** Top-level control plane coordinating passes, salvage mode, verify pass, and deferred-write confirmation.
- **Risks:** Behavior matrix across flags is complex; terminal mode handling via termios must restore reliably.
- **Study notes:** Best place to understand fsck execution phases and mode semantics.

### `sources/base-system/dosfstools/src/fsck.fat.h`
- **Purpose:** Shared on-disk structures/constants and global runtime definitions for fsck/fatlabel internals.
- **Important symbols/config:** packed `boot_sector`, `boot_sector_16`, `info_sector`, `DIR_ENT`, `DOS_FILE`, `DOS_FS`, FAT state macros (`FAT_EOF`, `FAT_BAD`, `FAT_EXTD`, dirty flags).
- **Dependencies:** `endian_compat.h`, `msdos_fs.h`, standard integer/types.
- **Integration role:** Canonical data model across most source files.
- **Risks:** Packed structure layout and macro math are correctness-critical.
- **Study notes:** Primary reference for FAT metadata field semantics in this codebase.

### `sources/base-system/dosfstools/src/io.c`
- **Purpose:** Low-level filesystem I/O abstraction with deferred change queue or immediate-write mode.
- **Important symbols/config:** `fs_open`, `fs_read`, `fs_test`, `fs_write`, `fs_close`, `fs_changed`; internal `CHANGE` linked list.
- **Dependencies:** POSIX file APIs, common alloc/error helpers.
- **Integration role:** Provides transactional-ish staging for fsck (`write_immed=0`) and direct writes when requested.
- **Risks:** Deferred writes are in-memory only until flush; overlapping queued writes require careful read-overlay logic.
- **Study notes:** Understanding queued-write semantics is essential for reasoning about repair safety and user prompts.

### `sources/base-system/dosfstools/src/io.h`
- **Purpose:** I/O abstraction API declarations.
- **Important symbols/config:** prototypes and behavioral comments for read/test/write/close/change-check.
- **Dependencies:** `off_t` from `<fcntl.h>`.
- **Integration role:** Shared disk access boundary for all filesystem-manipulating modules.
- **Risks:** None in header; semantics depend on global `write_immed`.
- **Study notes:** Read comments explain deferred-write model succinctly.

### `sources/base-system/dosfstools/src/lfn.c`
- **Purpose:** VFAT long filename slot parser/validator/repair helper.
- **Important symbols/config:** stateful parser globals (`lfn_unicode`, `lfn_slot`, `lfn_offsets`), `lfn_add_slot`, `lfn_get`, `lfn_check_orphaned`, `lfn_fix_checksum`.
- **Dependencies:** common/io/fs structures, `file_name`, memory queue (`mem_queue`) for persistent strings.
- **Integration role:** Consumes VFAT entries during directory scan and attaches decoded long names to normal dir entries.
- **Risks:** Stateful parsing across sequential entries is fragile; incorrect recovery choices can detach/mis-associate long names.
- **Study notes:** Error-repair prompts here are nuanced; checksum/sequence logic is central to LFN integrity.

### `sources/base-system/dosfstools/src/lfn.h`
- **Purpose:** LFN module API.
- **Important symbols/config:** reset/add/get/orphan-check/checksum-fix prototypes.
- **Dependencies:** `DIR_ENT`, `off_t`.
- **Integration role:** Used by directory scanners (`check.c`) and rename/repair flows.
- **Risks:** Call order matters (`add_slot` sequence then `get`).
- **Study notes:** Simple facade over complex parser state in `lfn.c`.

### `sources/base-system/dosfstools/src/mkfs.fat.c`
- **Purpose:** `mkfs.fat` implementation to create FAT12/16/32 filesystems on block devices or image files.
- **Important symbols/config:** large global config set, geometry/FAT sizing heuristics, table builders (`setup_tables`, `write_tables`), bad-block handling, CLI options including `--mbr`, `--offset`, `--variant`, `--codepage`.
- **Dependencies:** `device_info`, `common`, `charconv`, endian helpers, FAT/MSDOS structs.
- **Integration role:** Producer side of the ecosystem; creates metadata that fsck/fatlabel later consume.
- **Risks:** Extensive global mutable state and many option interactions; sizing/alignment/MBR synthesis logic is complex and safety-sensitive.
- **Study notes:** Critical to study FAT type selection thresholds and reserved/FAT/root/data layout math for compatibility behavior.

### `sources/base-system/dosfstools/src/msdos_fs.h`
- **Purpose:** Core MS-DOS/FAT constants and directory entry struct shared across tools.
- **Important symbols/config:** sector/name constants, attribute flags, deleted/free markers, `struct msdos_dir_entry`.
- **Dependencies:** standard integer types.
- **Integration role:** Foundation types/macros reused across parsing, validation, and formatting code.
- **Risks:** Constant misuse can break on-disk compatibility.
- **Study notes:** Keep handy when tracing short-name rules and attribute checks (`IS_FREE`, `ATTR_*`).


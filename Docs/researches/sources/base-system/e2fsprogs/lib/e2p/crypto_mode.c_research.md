# Research: sources/base-system/e2fsprogs/lib/e2p/crypto_mode.c

Source group: `group-001527-dd255db84ce9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/Android.bp`
- Purpose: Soong build definition for Android’s `libext2_e2p` shared/static C library variant set.
- Important symbols/config: `cc_library { name: "libext2_e2p" }`, broad availability flags (`host_supported`, `vendor_available`, `recovery_available`, ramdisk flags), `unique_host_soname: true`, Windows target enabled.
- Dependencies/integration: Uses `defaults: ["e2fsprogs-defaults"]`, depends on `header_libs: ["libext2-headers"]`, exports local include dir and ext2 headers for downstream ext2/e2fsprogs utilities.
- Risks/study notes: Source list omits `crypto_mode.c` even though Autotools Makefile includes it; potential Android/non-Android API skew.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/Makefile.in`
- Purpose: Autotools build/install recipe for `libe2p` (static, ELF shared, BSD lib variants) plus pkg-config metadata.
- Important symbols/config: `OBJS/SRCS/HFILES`, `ELF_VERSION=2.3`, `ELF_SO_VERSION=2`, generated `e2p.pc`, test targets `tst_ostype` and `tst_feature`, install/uninstall rules.
- Dependencies/integration: Pulls shared make fragments via `@MAKEFILE_*@`; dependency list ties most objects to `ext2_fs.h`, `ext2fs.h`, `kernel-jbd.h`, `com_err.h`, quota headers.
- Risks/study notes: Includes `crypto_mode.o` while Android.bp does not; macro-heavy platform branching means behavior differs by configure results and OS.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/crypto_mode.c`
- Purpose: Convert ext4 encryption mode IDs to/from human-readable strings.
- Important symbols/config: `mode_list`, `e2p_encmode2string()`, `e2p_string2encmode()`, fallback format `ENC_MODE_<n>`.
- Dependencies/integration: Relies on `EXT4_ENCRYPTION_MODE_*` constants from ext2 headers via `e2p.h`.
- Risks/study notes: Uses static return buffer (not thread-safe); parser accepts numeric fallback up to 255, so unknown modes can round-trip textually.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/e2p.h`
- Purpose: Public API surface for `libe2p` (flags/version/project ioctls, superblock/journal printers, feature/mount option/string conversions, UUID/encoding/error helpers).
- Important symbols/config: Feature class macros (`E2P_FEATURE_*`), `PFOPT_LONG`, all exported function prototypes.
- Dependencies/integration: Includes `<ext2fs/ext2_fs.h>` and standard dir/file types; central contract used by all implementation units and external consumers.
- Risks/study notes: Many functions return static strings or mutable parse behavior; callers must understand ownership/lifetime (`e2p_os2string` allocates, many others do not).

## FILE: `sources/base-system/e2fsprogs/lib/e2p/e2p.pc.in`
- Purpose: pkg-config template for downstream compile/link integration.
- Important symbols/config: `Name: e2p`, include flags `-I${includedir}/e2p -I${includedir}`, libs `-L${libdir} -le2p`, version placeholder `@E2FSPROGS_VERSION@`.
- Dependencies/integration: Installed as `e2p.pc`; enables external tools to link against `libe2p`.
- Risks/study notes: `Requires:` empty, so transitive deps are assumed resolved elsewhere.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/encoding.c`
- Purpose: Map ext4 filename-encoding magic values and encoding flags to/from strings.
- Important symbols/config: `ext4_encoding_map`, `encoding_flags`, `e2p_str2encoding()`, `e2p_encoding2str()`, `e2p_get_encoding_flags()`, `e2p_str2encoding_flags()`.
- Dependencies/integration: Uses ext4 encoding constants (`EXT4_ENC_UTF8_12_1`, `EXT4_ENC_STRICT_MODE_FL`) via `e2p.h`.
- Risks/study notes: `strtok` mutates input and is not thread-safe; only UTF-8 12.1 path supported; duplicate map entry (`utf8-12.1` and `utf8`) intentionally aliases same magic.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/errcode.c`
- Purpose: Translate filesystem error code numbers into symbolic names.
- Important symbols/config: `err_string[]`, `e2p_errcode2str()`, fallback `UNKNOWN_ERRCODE_<n>`.
- Dependencies/integration: Used by superblock reporting (`ls.c`) for first/last error decoding.
- Risks/study notes: Static buffer fallback is non-thread-safe; table is fixed-size and must track kernel/ext4 error code evolution.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/feature.c`
- Purpose: Feature/journal-feature name↔bit conversion and user-string feature-set editing.
- Important symbols/config: `feature_list`, `jrnl_feature_list`, `e2p_feature_to_string`, `e2p_string2feature`, `e2p_jrnl_*`, `e2p_edit_feature2` (supports `+/-/^`, `none`, allowlists).
- Dependencies/integration: Heavy dependency on ext2/ext4 and JBD2 feature bit macros; used by reporting (`ls.c`, `ljs.c`) and CLI option parsing in higher-level tools.
- Risks/study notes: String parsers mutate copied input and accept fallback `FEATURE_[CIR]<bit>`; several outputs use static buffers; correctness depends on synchronized feature tables.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/fgetflags.c`
- Purpose: Get inode flags by pathname with platform-specific backends.
- Important symbols/config: `fgetflags()`, `OPEN_FLAGS` includes `O_NOFOLLOW`, compile branches for `HAVE_STAT_FLAGS`, Darwin `SYS_fsctl`, Linux `EXT2_IOC_GETFLAGS`.
- Dependencies/integration: Uses `stat/fstat/open/ioctl`; bridges BSD-style `st_flags` to ext2 flag bits.
- Risks/study notes: Returns `EOPNOTSUPP` in many non-regular/non-dir or unsupported paths; platform branches can diverge semantically.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/fgetproject.c`
- Purpose: Get project quota ID by pathname via FS xattr ioctls.
- Important symbols/config: `fgetproject()`, `FS_IOC_FSGETXATTR`, `struct fsxattr` (`project.h` fallback definition).
- Dependencies/integration: Linux-oriented ioctl path; returns `fsx.fsx_projid`.
- Risks/study notes: Compiles to hard `EOPNOTSUPP` when ioctl macro unavailable; preserves errno around close.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/fgetversion.c`
- Purpose: Get inode generation/version by pathname.
- Important symbols/config: `fgetversion()`, `EXT2_IOC_GETVERSION`, Darwin `SYS_fsctl` fallback.
- Dependencies/integration: Uses open/ioctl/close path if `HAVE_EXT2_IOCTLS`.
- Risks/study notes: Unsupported platforms return `EOPNOTSUPP`; temporary `ver` init to `-1` but only exported on success.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/fsetflags.c`
- Purpose: Set inode flags by pathname across BSD/Darwin/Linux paths.
- Important symbols/config: `fsetflags()`, Linux disables `HAVE_CHFLAGS` path explicitly, uses `EXT2_IOC_SETFLAGS` with `O_NOFOLLOW`.
- Dependencies/integration: Maps ext2 bits to BSD `UF_*` when using `chflags`; Linux uses ioctl after file-type checks.
- Risks/study notes: Type restrictions (regular/dir only), symlink/no-device handling normalized to `EOPNOTSUPP`; behavior differs by OS macro set.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/fsetproject.c`
- Purpose: Set project quota ID by pathname.
- Important symbols/config: `fsetproject()`, read-modify-write via `FS_IOC_FSGETXATTR` then `FS_IOC_FSSETXATTR`.
- Dependencies/integration: Depends on `project.h` fsxattr definition and Linux ioctl support.
- Risks/study notes: Partial failure path preserves errno; unavailable ioctl support returns `EOPNOTSUPP`.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/fsetversion.c`
- Purpose: Set inode generation/version by pathname.
- Important symbols/config: `fsetversion()`, `EXT2_IOC_SETVERSION`, Darwin `SYS_fsctl` path.
- Dependencies/integration: Uses open/ioctl/close with largefile flags.
- Risks/study notes: Unsupported builds return `EOPNOTSUPP`; `unsigned long` cast to `int` may truncate on exotic platforms.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/getflags.c`
- Purpose: Get inode flags from an already-open file descriptor.
- Important symbols/config: `getflags()`, BSD `fstat.st_flags` mapping or `EXT2_IOC_GETFLAGS`.
- Dependencies/integration: Lower-level sibling of `fgetflags` for fd-based callers.
- Risks/study notes: Non-regular/non-dir returns `EOPNOTSUPP`; no `O_NOFOLLOW` protection because fd is caller-provided.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/getversion.c`
- Purpose: Get inode generation/version from file descriptor.
- Important symbols/config: `getversion()`, `EXT2_IOC_GETVERSION`.
- Dependencies/integration: Thin ioctl wrapper for fd-based consumers.
- Risks/study notes: No type checking; unsupported ioctl builds return `EOPNOTSUPP`.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/hashstr.c`
- Purpose: Directory hash algorithm ID↔string conversions.
- Important symbols/config: `hash_list`, `e2p_hash2string()`, `e2p_string2hash()`, fallback `HASHALG_<n>`.
- Dependencies/integration: Uses ext2 hash constants; consumed by superblock listing (`ls.c`).
- Risks/study notes: Static output buffer is shared; parser accepts numeric fallback 0–255.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/iod.c`
- Purpose: Iterate directory entries and invoke callback per entry.
- Important symbols/config: `iterate_on_dir()`, dynamic dirent buffer sizing via `pathconf/_POSIX_NAME_MAX/NAME_MAX`.
- Dependencies/integration: Uses `opendir/readdir`; utility helper for higher-level tools needing generic directory walks.
- Risks/study notes: Callback return increments counter but does not short-circuit; uses copied `dirent` snapshot to avoid transient `readdir` storage issues.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/ljs.c`
- Purpose: Pretty-printer for ext journal (JBD2) superblock metadata.
- Important symbols/config: `e2p_list_journal_super()`, endian helpers, `get_num_fc_blks()`, checksum-type formatter.
- Dependencies/integration: Integrates with `e2p_jrnl_feature2string`, UUID helpers, JBD2 feature macros; used by journal inspection flows.
- Risks/study notes: Mixes `fprintf(f,...)` with raw `printf(...)` for journal users (output stream inconsistency); endian conversion logic is critical.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/ls.c`
- Purpose: Main ext2/3/4 superblock human-readable dump implementation.
- Important symbols/config: `list_super2()`, many helper printers (`print_features`, `print_mntopts`, `print_super_flags`), block-count helpers with 64-bit feature handling.
- Dependencies/integration: Central integration point for most `libe2p` converters (feature/mntopt/hash/uuid/os/errcode/encoding) and ext2fs feature-query helpers.
- Risks/study notes: Large conditional reporting surface tied to many feature bits; relies on static-string helpers and libc account/group lookups; output stability matters for scripts parsing it.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/mntopts.c`
- Purpose: Default mount-option bit↔string conversion and edit parser.
- Important symbols/config: `mntopt_list`, `e2p_mntopt2string`, `e2p_string2mntopt`, `e2p_edit_mntopts` (`+/-/^`, allowlist via `ok`).
- Dependencies/integration: Uses ext2/ext3/ext4 default mount option macros; consumed by superblock display/edit tooling.
- Risks/study notes: Likely off-by-one bug in parser (`if (string[8] == 0)` for `"MNTOPT_"` prefix should check index 7); uses mutable tokenization copy and bit clearing for journal mode exclusivity.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/ostype.c`
- Purpose: Filesystem creator OS enum↔string mapping.
- Important symbols/config: `os_tab`, `e2p_os2string()` (heap-alloc copy), `e2p_string2os()`.
- Dependencies/integration: Used by superblock listing to decode `s_creator_os`.
- Risks/study notes: Caller must free `e2p_os2string` result; unknown values map to `"(unknown os)"` and parse back fails with `-1`.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/parse_num.c`
- Purpose: Parse block-count expressions with unit suffixes (`K/M/G/T/s`).
- Important symbols/config: `parse_num_blocks2()`, wrapper `parse_num_blocks()`, suffix scaling by `log_block_size`.
- Dependencies/integration: Utility for CLI/options parsing in e2fsprogs components.
- Risks/study notes: Returns `0` on parse failure and valid zero both, so callers need context; fallthrough logic intentionally accumulates unit multipliers.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/pe.c`
- Purpose: Print filesystem error-handling policy enum.
- Important symbols/config: `print_fs_errors()` mapping `EXT2_ERRORS_*` to strings.
- Dependencies/integration: Used by `ls.c` during superblock dump.
- Risks/study notes: Unknown values default to `"Unknown (continue)"`, potentially hiding unsupported policy codes.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/percent.c`
- Purpose: Compute `percent` of `base` with overflow-aware strategy.
- Important symbols/config: `e2p_percent()` branch logic for exact-divisible and high-bit cases.
- Dependencies/integration: Generic numeric helper for tools needing percentage thresholds.
- Risks/study notes: `mask` expression is subtle and depends on integer width assumptions; `%`/division behavior for extreme inputs should be regression-tested.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/pf.c`
- Purpose: Render inode attribute flags in compact or long textual form.
- Important symbols/config: `flags_array` mapping (`short_name`, `long_name`), `print_flags()`, `PFOPT_LONG`.
- Dependencies/integration: Used by user-facing tools displaying file flags.
- Risks/study notes: Unknown flag bits are silently ignored; short mode emits `-` placeholders for unset known bits, so output width is schema-dependent.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/project.h`
- Purpose: Compatibility header defining project-ID xattr ioctls/struct when kernel headers lack them.
- Important symbols/config: `FS_IOC_FSGETXATTR`, `FS_IOC_FSSETXATTR`, fallback `struct fsxattr`.
- Dependencies/integration: Enables `fgetproject.c`/`fsetproject.c` portability in older Linux header environments.
- Risks/study notes: Struct/ioctl ABI must match kernel expectations exactly; mismatch would cause silent corruption or ioctl failures.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/ps.c`
- Purpose: Print filesystem state bits (`clean`, `with errors`).
- Important symbols/config: `print_fs_state()`, checks `EXT2_VALID_FS`, `EXT2_ERROR_FS`.
- Dependencies/integration: Called by `ls.c`.
- Risks/study notes: Minimal formatter; additional state flags beyond these bits are not surfaced.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/setflags.c`
- Purpose: Set inode flags on an existing file descriptor.
- Important symbols/config: `setflags()`, BSD `fchflags` path or Linux `EXT2_IOC_SETFLAGS`.
- Dependencies/integration: fd-based counterpart to `fsetflags()`.
- Risks/study notes: Restricts to regular files/dirs in ioctl path; on Linux forces ioctl route due to disabled `HAVE_CHFLAGS`.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/setversion.c`
- Purpose: Set inode generation/version on file descriptor.
- Important symbols/config: `setversion()`, `EXT2_IOC_SETVERSION`.
- Dependencies/integration: fd-based companion to `fsetversion()`.
- Risks/study notes: Cast from `unsigned long` to `int`; unsupported builds return `EOPNOTSUPP`.

## FILE: `sources/base-system/e2fsprogs/lib/e2p/uuid.c`
- Purpose: UUID utility routines (null-check, unpack, format).
- Important symbols/config: `e2p_is_null_uuid`, `e2p_uuid_to_str`, `e2p_uuid2str`, internal unpack to `struct uuid`.
- Dependencies/integration: Heavily used by superblock/journal printers for UUID fields.
- Risks/study notes: `e2p_uuid2str` uses static buffer (not thread-safe); accepts raw pointer input with no length/type validation.


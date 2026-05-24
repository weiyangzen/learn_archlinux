# Research: sources/base-system/libarchive/libarchive/archive_entry_link_resolver.c

Source group: `group-003625-971254fa3442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/archive_disk_acl_freebsd.c`
- **Purpose:** FreeBSD ACL bridge between kernel ACL APIs (`acl_*`) and libarchive’s internal ACL model on read (`archive_read_disk_entry_setup_acls`) and write (`archive_write_disk_set_acls`).
- **Important symbols/config:** `ARCHIVE_ACL_FREEBSD`, optional `ARCHIVE_ACL_FREEBSD_NFS4`; mapping tables `acl_posix_perm_map`, `acl_nfs4_perm_map`, `acl_nfs4_flag_map`; core helpers `translate_acl()` and `set_acl()`.
- **Dependencies:** FreeBSD ACL syscalls/types (`sys/acl.h`), name resolution via `archive_read_disk_uname/gname`, ID mapping via `archive_write_disk_uid/gid`, entry storage via `archive_entry_acl_add_entry`.
- **Integration role:** Platform-specific backend selected by build macros; normalizes POSIX.1e/NFSv4 ACLs into portable `archive_entry` ACL bits.
- **Risks:** Brand/type mismatch paths return warnings; NFSv4 flags are packed into `ae_perm` bitmap (easy to misuse); symlink handling depends on `acl_set_link_np` availability; silently treats `EOPNOTSUPP` as success.
- **Study notes:** Compare with Linux/SunOS backends for divergence in NFSv4 support and “trivial ACL” suppression behavior.

### `sources/base-system/libarchive/libarchive/archive_disk_acl_linux.c`
- **Purpose:** Linux ACL translation/write path, supporting POSIX ACLs (`libacl`) and optionally NFSv4-like RichACL (`librichacl`).
- **Important symbols/config:** `ARCHIVE_ACL_LIBACL`, `ARCHIVE_ACL_LIBRICHACL`; `translate_acl()`, `translate_richacl()`, `set_acl()`, `set_richacl()`; mode-to-richacl mask helpers.
- **Dependencies:** `acl/libacl.h`, `sys/acl.h`, `sys/richacl.h`; libarchive ACL/name mapping APIs.
- **Integration role:** Linux read/write disk ACL backend, preferring RichACL (NFSv4-style) when enabled, falling back to POSIX ACL.
- **Risks:** Symlink ACLs are skipped on Linux; `EOPNOTSUPP` is non-fatal; RichACL path accepts AUDIT/ALARM entry types without explicit mask/type mapping (behavioral ambiguity).
- **Study notes:** Track ACL precedence: RichACL read attempted before POSIX ACL; write path similarly prioritizes NFS4 bit types.

### `sources/base-system/libarchive/libarchive/archive_disk_acl_sunos.c`
- **Purpose:** Solaris/Illumos ACL backend for POSIX.1e and optional NFSv4 ACE ACLs.
- **Important symbols/config:** `ARCHIVE_ACL_SUNOS`, `ARCHIVE_ACL_SUNOS_NFS4`; `sunacl_get()`, `sun_acl_is_trivial()`, `translate_acl()`, `set_acl()`.
- **Dependencies:** Solaris `acl()/facl()` APIs, `aclent_t`/`ace_t`, libarchive ACL interfaces.
- **Integration role:** Converts Solaris-native ACL buffers to/from `archive_entry` ACL representation, including trivial-ACL filtering.
- **Risks:** `sunacl_get()` uses `realloc(NULL, ...)` instead of reallocating existing buffer, which can leak prior allocation during resize loops; mixed POSIX default/access encoding adds complexity.
- **Study notes:** Trivial-NFSv4 detection logic is substantial and Solaris-specific; verify behavior differences on Illumos directory `ACE_DELETE_CHILD` handling.

### `sources/base-system/libarchive/libarchive/archive_endian.h`
- **Purpose:** Internal endian-safe byte encode/decode helpers (16/32/64-bit, little/big endian).
- **Important symbols/config:** `archive_be16dec`, `archive_le32enc`, etc.; guarded by `__LIBARCHIVE_BUILD`.
- **Dependencies:** Standard integer types; no external runtime dependencies.
- **Integration role:** Shared low-level utility for archive format parsers/emitters needing alignment-agnostic binary IO.
- **Risks:** Internal-only contract; misuse outside libarchive blocked via preprocessor error.
- **Study notes:** Functions explicitly avoid UB from signed left-shifts by using unsigned temporaries.

### `sources/base-system/libarchive/libarchive/archive_entry.3`
- **Purpose:** Manpage for lifecycle of `archive_entry` objects (`new`, `clear`, `clone`, `free`) and accessor family conventions.
- **Important symbols/config:** Distinguishes `set` vs `copy` semantics and narrow/wide string conversion behavior.
- **Dependencies:** References grouped manpages (`archive_entry_acl`, `paths`, `perms`, `stat`, `time`).
- **Integration role:** Primary API orientation for consumers of entry metadata objects.
- **Risks:** Documentation date is old (2012); some newer fields/features may live in other manpages or headers.
- **Study notes:** Good starting point before reading `archive_entry.c` internals.

### `sources/base-system/libarchive/libarchive/archive_entry.c`
- **Purpose:** Core implementation of `archive_entry` getters/setters, cloning, ACL/text conversion hooks, file-flag parsing, digest bits, and misc metadata plumbing.
- **Important symbols/config:** `FIX_NS` timestamp normalization; `AE_SET_*` bit handling; `archive_mstring_*` usage; ACL wrappers (`archive_entry_acl_*`); file flag tables/parser (`ae_strtofflags`, `ae_fflagstostr`).
- **Dependencies:** `archive_acl_private.h`, `archive_entry_private.h`, `archive_entry_locale.h`, conversion helpers, platform file flag macros.
- **Integration role:** Central state machine for entry metadata used by readers/writers and disk adapters.
- **Risks:** Many subtle invariants (hardlink/symlink mutual exclusion, mode/filetype masking, set/unset bits); some OOM paths abort (`__archive_errx`, `abort` in mac metadata copy).
- **Study notes:** If debugging metadata corruption, inspect `ae_set` transitions and `archive_mstring` conversion error paths first.

### `sources/base-system/libarchive/libarchive/archive_entry.h`
- **Purpose:** Public API/type contract for `archive_entry` and associated ACL/xattr/sparse/linkresolver functions/constants.
- **Important symbols/config:** `ARCHIVE_VERSION_NUMBER`, portable filetype constants `AE_IF*`, ACL permission/type/tag constants, visibility/export macros (`__LA_DECL`), cross-platform typedef indirection (`__LA_MODE_T`, `__LA_TIME_T`, etc.).
- **Dependencies:** Public headers only (`sys/types.h`, `stdint.h`, platform/compiler macros); intentionally avoids internal config macros.
- **Integration role:** Stable boundary for applications and bindings using libarchive entry metadata.
- **Risks:** ABI-sensitive macros and typedef switches for 4.0 transition; consumers must not assume native type widths.
- **Study notes:** ACL constants here directly map to platform adapters in `archive_disk_acl_*`.

### `sources/base-system/libarchive/libarchive/archive_entry_acl.3`
- **Purpose:** Detailed ACL API/manpage for POSIX.1e and NFSv4 models in `archive_entry`.
- **Important symbols/config:** Documents `archive_entry_acl_add_entry`, reset/next iteration, text conversion flags (`STYLE_*`), type masks.
- **Dependencies:** Aligns with constants in `archive_entry.h`.
- **Integration role:** Explains “ACL soup” model and iteration semantics needed by format and disk code.
- **Risks:** Notes that POSIX and NFSv4 ACLs cannot be mixed; callers must preserve this invariant.
- **Study notes:** Use this to interpret backend adapters’ mapping tables and entry type/tag behavior.

### `sources/base-system/libarchive/libarchive/archive_entry_copy_bhfi.c`
- **Purpose:** Windows-only helper copying `BY_HANDLE_FILE_INFORMATION` into `archive_entry`.
- **Important symbols/config:** `archive_entry_copy_bhfi`; uses `FILETIME_to_ntfs` + `ntfs_to_unix`.
- **Dependencies:** Windows API types, `archive_time_private.h`, core setters.
- **Integration role:** Feeds Windows filesystem metadata into portable entry representation.
- **Risks:** Mode bits intentionally not set (`archive_entry_set_mode` commented); caller must fill type/perm elsewhere.
- **Study notes:** Sets `ctime` equal to creation time in this path, which may differ from Unix semantics.

### `sources/base-system/libarchive/libarchive/archive_entry_copy_stat.c`
- **Purpose:** Copies platform `struct stat` fields into `archive_entry`, with compile-time timestamp variant detection.
- **Important symbols/config:** `archive_entry_copy_stat`; many `HAVE_STRUCT_STAT_*` feature branches.
- **Dependencies:** `sys/stat.h`, entry setters.
- **Integration role:** Primary ingest path from native filesystem metadata into archive entry object.
- **Risks:** Precision and birthtime availability vary by platform macro branches; unsupported fields are unset/zeroed.
- **Study notes:** Useful companion to `archive_entry_stat.c` for round-trip behavior.

### `sources/base-system/libarchive/libarchive/archive_entry_link_resolver.c`
- **Purpose:** Hardlink resolution engine for archive writers, with per-format strategies.
- **Important symbols/config:** Strategies: TAR/MTREE/OLD_CPIO/NEW_CPIO; APIs `archive_entry_linkresolver_*`, `archive_entry_linkify`, `archive_entry_partial_links`.
- **Dependencies:** `archive_format` codes, entry inode/dev/nlink fields, hash-table storage.
- **Integration role:** Decides when to emit file body vs hardlink reference and manages deferred entries.
- **Risks:** Requires valid `dev+ino+nlink`; missing fields disable matching; strategy misuse can produce wrong body/link ordering.
- **Study notes:** New-cpio path is intentionally nontrivial (defer/swap/final flush); test with partial link sets.

### `sources/base-system/libarchive/libarchive/archive_entry_linkify.3`
- **Purpose:** Manpage for hardlink resolver lifecycle and semantics.
- **Important symbols/config:** Strategy selection via format, dual return (`entry`/`sparse`) contract, flush behavior with `entry == NULL`.
- **Dependencies:** Relies on proper `archive_entry` device/inode/nlink metadata.
- **Integration role:** Operational guide for writer implementations.
- **Risks:** If caller forgets final flush loop, deferred entries may be lost.
- **Study notes:** Read together with `archive_entry_link_resolver.c` to map prose to actual strategy code.

### `sources/base-system/libarchive/libarchive/archive_entry_locale.h`
- **Purpose:** Internal locale/charset conversion accessor prototypes and macro aliases for format readers/writers.
- **Important symbols/config:** `_archive_entry_*_l` variants for pathname/link/user/group/ACL text conversions.
- **Dependencies:** `archive_string_conv`, internal build guard `__LIBARCHIVE_BUILD`.
- **Integration role:** Bridges `archive_entry` string fields with explicit conversion contexts.
- **Risks:** API differs from normal entry setters/getters (0/-1 style), easy to misuse if treated as public API.
- **Study notes:** Key for debugging encoding issues in format modules.

### `sources/base-system/libarchive/libarchive/archive_entry_misc.3`
- **Purpose:** Documents symlink type metadata APIs (`archive_entry_symlink_type`, setter).
- **Important symbols/config:** `AE_SYMLINK_TYPE_UNDEFINED/FILE/DIRECTORY`.
- **Dependencies:** Public `archive_entry.h`.
- **Integration role:** Clarifies Windows/multi-symlink-type behavior.
- **Risks:** On Unix, often left undefined; callers should not over-assume this field is populated.
- **Study notes:** Complements path APIs where link target string is separate from link type hint.

### `sources/base-system/libarchive/libarchive/archive_entry_paths.3`
- **Purpose:** Documents path-related entry fields (pathname, sourcepath, hardlink, symlink, “link” updater) and encoding variants.
- **Important symbols/config:** `set/copy/update_*` behavior and `_w`/UTF-8 variants.
- **Dependencies:** `archive_entry.h`.
- **Integration role:** Caller contract for link/path manipulation used by readers/writers.
- **Risks:** `sourcepath` is filesystem-only and not archived; confusing it with stored pathname can cause logic bugs.
- **Study notes:** Distinguishes `link` convenience mutator from explicit hardlink/symlink mutators.

### `sources/base-system/libarchive/libarchive/archive_entry_perms.3`
- **Purpose:** Manpage for uid/gid/mode/name/file-flag APIs.
- **Important symbols/config:** Describes bitmap/text dual model for fflags and canonicalization caveats.
- **Dependencies:** `archive_entry.h`; platform flag parsing behavior.
- **Integration role:** User-facing semantics for ownership and permission metadata.
- **Risks:** uid/gid truncation noted for narrow platform types; textual flag parsing is platform-specific and tolerant of unknown tokens.
- **Study notes:** Important when reconciling `archive_entry_copy_fflags_text*` behavior in code.

### `sources/base-system/libarchive/libarchive/archive_entry_private.h`
- **Purpose:** Internal `struct archive_entry` layout and private supporting structs (`ae_xattr`, `ae_sparse`, `ae_digest`).
- **Important symbols/config:** `ae_stat` wide-field metadata, `AE_SET_*` flags, embedded ACL/xattr/sparse state, digest bits, `strmode` buffer.
- **Dependencies:** `archive_acl_private.h`, `archive_string.h`.
- **Integration role:** Shared internal ABI across entry implementation modules.
- **Risks:** Internal-only; changing layout impacts many compilation units; `stat_valid` cache coherence depends on all setters clearing it.
- **Study notes:** Read before deep changes in entry semantics to avoid invariant breaks.

### `sources/base-system/libarchive/libarchive/archive_entry_sparse.c`
- **Purpose:** Manage sparse file extent list in `archive_entry`.
- **Important symbols/config:** `archive_entry_sparse_add_entry/reset/next/count/clear`; enforces non-overlap/order and bounds vs file size.
- **Dependencies:** Entry private sparse list state and `archive_entry_size`.
- **Integration role:** Supplies sparse metadata consumed by formats that can store holes.
- **Risks:** Invalid extents are silently dropped; caller may miss errors unless validating input separately.
- **Study notes:** Single extent covering whole file is normalized away (treated as non-sparse).

### `sources/base-system/libarchive/libarchive/archive_entry_stat.3`
- **Purpose:** Manpage for stat-like getters/setters and file identity fields (`dev`, `ino`, `rdev`, size/mode).
- **Important symbols/config:** Clarifies portable filetype constants (`AE_IF*`) and `archive_entry_stat` conversion behavior.
- **Dependencies:** `archive_entry.h`, platform `stat` semantics.
- **Integration role:** Reference for conversion APIs used in disk readers/writers and link resolver.
- **Risks:** Doc notes platform `ino_t` may be narrow; recommends 64-bit interfaces.
- **Study notes:** Good map for understanding `archive_entry_copy_stat.c` and `archive_entry_stat.c` pair.

### `sources/base-system/libarchive/libarchive/archive_entry_stat.c`
- **Purpose:** Materializes cached platform `struct stat` from internal `archive_entry` fields.
- **Important symbols/config:** `archive_entry_stat`; `entry->stat_valid` cache, size overflow guard when casting to `off_t`.
- **Dependencies:** platform `struct stat` members via feature macros, public entry getters.
- **Integration role:** Export path from internal normalized metadata to native stat representation.
- **Risks:** Field truncation possible on narrow platform types; stale cache if a mutator forgets `stat_valid=0`.
- **Study notes:** Mirrors but is not perfectly symmetric with `archive_entry_copy_stat` due to platform limits.

### `sources/base-system/libarchive/libarchive/archive_entry_strmode.c`
- **Purpose:** Builds `ls -l`-style mode string for an entry.
- **Important symbols/config:** `archive_entry_strmode`; appends `+` when ACL entries exist.
- **Dependencies:** filetype/mode/acl APIs plus `entry->strmode` internal buffer.
- **Integration role:** Human-readable formatting used by tools/UI layers.
- **Risks:** Unknown filetype shown as `h` (if hardlink) or `?`, which can surprise callers expecting strict POSIX types.
- **Study notes:** Pure formatter; no side effects beyond updating cached string buffer.

### `sources/base-system/libarchive/libarchive/archive_entry_time.3`
- **Purpose:** Documents time field APIs (atime/birthtime/ctime/mtime with nsec and set/unset checks).
- **Important symbols/config:** High-resolution interface and optionality of time fields.
- **Dependencies:** `archive_entry.h`.
- **Integration role:** Caller contract for timestamp handling across archive formats/filesystems.
- **Risks:** Archive/filesystem precision truncation is expected; callers should not assume nanosecond preservation.
- **Study notes:** Matches `FIX_NS` normalization behavior in implementation.

### `sources/base-system/libarchive/libarchive/archive_entry_xattr.c`
- **Purpose:** Internal linked-list storage and iteration for extended attributes on an entry.
- **Important symbols/config:** `archive_entry_xattr_add_entry/clear/count/reset/next`.
- **Dependencies:** `archive_entry_private.h`, memory allocation helpers.
- **Integration role:** Metadata container consumed by format/disk modules that read/write xattrs.
- **Risks:** On value allocation failure, code stores entry with `size=0` instead of hard-failing; list insertion is LIFO (iteration order reversed from insertion chronology).
- **Study notes:** OOM handling is mixed (`__archive_errx` for node/name, soft zero-size for value), which may affect error expectations.


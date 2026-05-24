# Research: sources/base-system/systemd/src/basic/uid-classification.h

Source group: `group-008587-e1e40209c91b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/basic/time-util.c`
- **Purpose:** Core time handling implementation for systemd basic layer: clock reads, clock-domain conversion, timestamp formatting/parsing, timezone helpers, sleep helpers, and realtime-jump notification fd setup.
- **Important symbols/config:** `now()`, `map_clock_id()`, `map_clock_usec[_raw]()`, `parse_timestamp[_impl]()`, `parse_time()/parse_nsec()`, `format_timestamp_style()`, `USEC_INFINITY/NSEC_INFINITY`, `time_change_fd()`, `clock_supported()`.
- **Dependencies:** Heavy use of libc time APIs (`clock_gettime`, `strptime`, `mktime/timegm`, `tzset`, `clock_nanosleep`, `timerfd_*`) plus systemd helpers (`string-util`, `parse-util`, `fileio`, `strv`, `path/fs` utils, logging).
- **Integration role:** Shared utility backend used across managers/tools for consistent parsing (`now`, RFC3339-ish, relative times), rendering, and safe conversion between realtime/monotonic/boottime.
- **Risks / study notes:** Parsing logic is broad and subtle (timezone suffix precedence, DST behavior, pre-epoch edge handling); assert-based invariants can abort on unexpected runtime conditions; `TZ` environment mutation in `parse_timestamp()` path is scoped with `SAVE_TIMEZONE` but still worth careful thread/process-context review.

## `sources/base-system/systemd/src/basic/time-util.h`
- **Purpose:** Public API/contracts for time utilities and constants.
- **Important symbols/config:** `dual_timestamp`, `triple_timestamp`, `TimestampStyle`, duration constants (`USEC_PER_*`, `NSEC_PER_*`), format buffer maxima, `USEC_TIMESTAMP_FORMATTABLE_MAX` split by `SIZEOF_TIME_T`.
- **Dependencies:** `basic-forward.h` for fixed-width types/macros; widespread inline helpers (`timestamp_is_set`, arithmetic saturating wrappers).
- **Integration role:** Central header consumed broadly by components needing unified time math, parse/format behavior, and clock conversion.
- **Risks / study notes:** Compound-literal formatting macros are block-lifetime sensitive; sentinel semantics (`0` and `*_INFINITY`) are pervasive and must be respected in callers.

## `sources/base-system/systemd/src/basic/tmpfile-util.c`
- **Purpose:** Secure temporary file/dir creation and atomic publish helpers (including `O_TMPFILE` fast path + fallback).
- **Important symbols/config:** `open_tmpfile_linkable_at()`, `link_tmpfile_at()`, `open_tmpfile_unlinkable()`, `tempfn_*()` name manglers, `mkostemp_safe()`, `CLOEXEC`, restrictive modes (`0600/0640`), optional sync via `LINK_TMPFILE_SYNC`.
- **Dependencies:** FS/fd helpers (`open_parent_at`, `rename_noreplace`, `link_fd`, `fsync_full`), random generation, umask helper macros.
- **Integration role:** Supports safe write-then-commit patterns used by many systemd file update paths.
- **Risks / study notes:** Correctness relies on same-dir rename/link semantics; fallback temp-path handling must be cleaned on failure; mode/umask interactions and filesystem-specific `O_TMPFILE` support differences are key review points.

## `sources/base-system/systemd/src/basic/tmpfile-util.h`
- **Purpose:** API surface for temporary-file operations and cleanup helpers.
- **Important symbols/config:** `LinkTmpfileFlags` (`REPLACE`, `SYNC`), convenience wrappers for `AT_FDCWD`, `_CLEANUP_TMPFILE_AT` helper struct/macro.
- **Dependencies:** `basic-forward.h` and stdio/fd types.
- **Integration role:** Thin contract layer used by higher-level code to choose unlinkable vs linkable temp strategy.
- **Risks / study notes:** Callers must preserve returned `ret_path` until link/rename if non-`O_TMPFILE` path was used.

## `sources/base-system/systemd/src/basic/uid-classification.c`
- **Purpose:** Determine “system UID/GID” boundaries and classify IDs (especially for journaling policy).
- **Important symbols/config:** `default_ugid_allocation_range`, `read_login_defs()`, `acquire_ugid_allocation_range()`, `uid_is_system()`, `uid_for_system_journal()`, build flag `ENABLE_COMPAT_MUTABLE_UID_BOUNDARIES`.
- **Dependencies:** Optional parsing stack (`chase`, `fileio`, `string` utils) behind compile-time guard; `user-util` for ID parsing.
- **Integration role:** Supplies range policy used by components like journald to decide system vs non-system identity handling.
- **Risks / study notes:** Mutable boundary support is optional at build time; invalid `/etc/login.defs` values are tolerated/reset, so behavior may differ quietly across environments.

## `sources/base-system/systemd/src/basic/uid-classification.h`
- **Purpose:** Classification primitives and range data model for UID/GID categories.
- **Important symbols/config:** container/foreign UID range macros, inline classifiers (`uid_is_dynamic`, `uid_is_container`, etc.), `UGIDAllocationRange`.
- **Dependencies:** compile-time constants from `basic-forward.h`.
- **Integration role:** Shared predicates for security/policy decisions across user/accounting code paths.
- **Risks / study notes:** Range constants are foundational assumptions; changing them affects cross-component identity semantics.

## `sources/base-system/systemd/src/basic/uid-range.c`
- **Purpose:** Generic UID/GID range set library with add/coalesce/clip/remove/partition/translate and user-namespace map loading.
- **Important symbols/config:** `UIDRange`, `uid_range_add_internal()`, `uid_range_coalesce()`, `uid_range_load_userns*_full()`, `uid_range_translate()`, `uid_map_read_one()`, `uid_map_search_root()`.
- **Dependencies:** `/proc/*/(uid_map|gid_map)` parsing, namespace helpers (`userns_enter_and_pin`, `is_our_namespace`), allocation/sort/mem helpers.
- **Integration role:** Core building block for namespace/idmap operations and UID-range policy transformations.
- **Risks / study notes:** Arithmetic overflow boundaries are carefully guarded but dense; interval semantics are “start + count” (not inclusive end), so off-by-one reasoning needs care when modifying logic.

## `sources/base-system/systemd/src/basic/uid-range.h`
- **Purpose:** Public API for UID range containers and userns translation operations.
- **Important symbols/config:** `UIDRangeEntry`, `UIDRangeUsernsMode`, helper inline wrappers (`uid_range_add`, `uid_range_contains`, load-by-fd variants).
- **Dependencies:** `basic-forward.h`.
- **Integration role:** Interface consumed by higher layers that need to query/transform mapped IDs.
- **Risks / study notes:** Some APIs assume matched entry counts between inside/outside maps; callers must maintain mapping correspondence.

## `sources/base-system/systemd/src/basic/umask-util.h`
- **Purpose:** Scoped umask management macros.
- **Important symbols/config:** `_cleanup_umask_`, `WITH_UMASK(mask)`, `BLOCK_WITH_UMASK(mask)`, `S_IFMT` loop-sentinel trick.
- **Dependencies:** cleanup attribute machinery and `<sys/stat.h>`.
- **Integration role:** Enables exception-safe temporary umask changes around sensitive file creation.
- **Risks / study notes:** Macro control-flow is non-obvious; reviewers should verify scope lifetime and avoid nested misuse.

## `sources/base-system/systemd/src/basic/unaligned.h`
- **Purpose:** Endian-aware unaligned read/write helpers for 16/32/64-bit values.
- **Important symbols/config:** `unaligned_read/write_{be,le}{16,32,64}` using packed+may_alias structs.
- **Dependencies:** `<endian.h>` conversion macros and `fundamental/unaligned.h`.
- **Integration role:** Low-level primitive for wire/storage protocol parsing without alignment faults.
- **Risks / study notes:** Relies on compiler attributes and endian conversion macros behaving as expected across architectures/toolchains.

## `sources/base-system/systemd/src/basic/unit-def.c`
- **Purpose:** String/enumeration mapping and D-Bus identity helpers for unit types, states, dependencies, job modes, etc.
- **Important symbols/config:** `unit_dbus_path_from_name()`, `unit_dbus_interface_from_type()`, many `*_table` arrays + `DEFINE_STRING_TABLE_LOOKUP`, freezer transition helpers, glyph mapping.
- **Dependencies:** string-table infra, bus label escaping, unit-name typing, glyph constants.
- **Integration role:** Canonical conversion layer used by CLI, D-Bus, and internal state serialization/logging.
- **Risks / study notes:** Enum/table sync must be maintained strictly; one misalignment can silently corrupt displayed/serialized state meaning.

## `sources/base-system/systemd/src/basic/unit-def.h`
- **Purpose:** Canonical enum definitions for unit model/state machine/dependencies/jobs and related lookup declarations.
- **Important symbols/config:** `UnitType`, `UnitLoadState`, `UnitActiveState`, per-unit-type state enums, `UnitDependency`, `JobMode`, `ExecDirectoryType`.
- **Dependencies:** `basic-forward.h` and shared errno conventions for invalid values.
- **Integration role:** ABI-like contract across manager core, parsers, D-Bus API, and tooling.
- **Risks / study notes:** Enum order is semantically meaningful in places (job prioritization), so reorderings are high risk.

## `sources/base-system/systemd/src/basic/unit-name.c`
- **Purpose:** Validation, construction, escaping, mangling, hashing, and path/slice transformations for systemd unit names.
- **Important symbols/config:** `unit_name_is_valid()`, `unit_name_build*()`, `unit_name_escape/unescape()`, `unit_name_from_path*()`, `unit_name_mangle_with_suffix()`, `unit_name_hash_long()`, slice helpers.
- **Dependencies:** `unit-def` type parsing, path utilities, siphash (`LONG_UNIT_NAME_HASH_KEY`), glob detection, special names.
- **Integration role:** Front-door normalization/validation used by parsers, CLI inputs, generators, and object-path conversion.
- **Risks / study notes:** Escaping rules (`-` ↔ `/`, `\xNN`) and glob allowances are subtle; hashing fallback changes determinism/readability for long path-derived names.

## `sources/base-system/systemd/src/basic/unit-name.h`
- **Purpose:** Public contract for unit-name and slice-name operations.
- **Important symbols/config:** `UNIT_NAME_MAX`, `UnitNameFlags`, `UnitNameMangle`, builder/escape APIs, prefix/instance/type helpers.
- **Dependencies:** `basic-forward.h` and `UnitType` from unit defs.
- **Integration role:** Shared interface for user input sanitization and canonical naming across systemd components.
- **Risks / study notes:** Callers must pass correct flag combinations (`PLAIN/TEMPLATE/INSTANCE`) or validation semantics change significantly.

## `sources/base-system/systemd/src/basic/user-util.c`
- **Purpose:** User/group parsing, lookup, synthesis, validation, credential retrieval, supplementary groups, and passwd/group file helpers.
- **Important symbols/config:** `parse_uid[_range]()`, `get_user_creds()/get_group_creds()`, `uid_to_name()/gid_to_name()`, `valid_user_group_name()`, `maybe_setgroups()`, NSS wrappers (`getpw*malloc`, `getgr*malloc`), `synthesize_nobody()`.
- **Dependencies:** NSS libc APIs (`getpwnam_r`, `getgrnam_r`, etc.), filesystem/proc checks, utf8/path validation, locking helpers.
- **Integration role:** Identity-resolution substrate for services that need stable UID/GID semantics without repeating NSS/policy edge handling.
- **Risks / study notes:** Behavior depends on flags (`PREFER_NSS`, `ALLOW_MISSING`, `CLEAN`, `SUPPRESS_PLACEHOLDER`); relaxed username mode is intentionally permissive and can accept non-POSIX names.

## `sources/base-system/systemd/src/basic/user-util.h`
- **Purpose:** User/group utility API and constants.
- **Important symbols/config:** UID ranges (`HOME_UID_*`, `MAP_UID_*`), sentinel IDs (`UID_INVALID`, `UID_NOBODY`), credential flags, validation flags, passwd lock path constants, password marker macros.
- **Dependencies:** POSIX account structs (`passwd`, `group`, `spwd`), optional gshadow.
- **Integration role:** Shared contracts/macros for account handling in sysusers, managers, and helpers.
- **Risks / study notes:** Macro-level conventions (e.g., pointer<->uid casts, password marker semantics) are low-level and easy to misuse if assumptions are not followed.

## `sources/base-system/systemd/src/basic/utf8.c`
- **Purpose:** UTF-8/UTF-16 validation, conversion, escaping, and display-width utilities.
- **Important symbols/config:** `utf8_encoded_valid_unichar()`, `utf8_encoded_to_unichar()`, `utf8_escape_invalid()`, `utf8_escape_non_printable_full()`, `utf16_to_utf8()`, `utf8_to_utf16()`, `utf8_console_width()`.
- **Dependencies:** `gunicode` width helpers, hex/string utilities, endian helpers for UTF-16 encoding.
- **Integration role:** Common text-safety layer for logs, config parsing, serialization, and terminal output handling.
- **Risks / study notes:** Handles malformed sequences defensively, but width/printability are approximations (e.g., combining chars TODO noted); conversion paths deliberately preserve/replace invalid bytes differently by function.

## `sources/base-system/systemd/src/basic/utf8.h`
- **Purpose:** Public UTF utility declarations and constants.
- **Important symbols/config:** replacement/BOM constants, validity/printability checks, UTF-8↔UTF-16 conversion APIs, surrogate helpers, codepoint/width helpers.
- **Dependencies:** `basic-forward.h` for `char16_t/char32_t` and annotations.
- **Integration role:** Header-level abstraction for safe text handling throughout systemd basic and higher layers.
- **Risks / study notes:** Length parameters mix “bytes” and “code units” across functions; callers need to track units precisely to avoid truncation/validation bugs.


# Research: sources/base-system/systemd/src/shared/user-record-show.c

Source group: `group-008824-9b0c7947b9c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shared/tests.h`

- **Purpose:** Central shared test framework header for systemd-style unit tests: test registration, test main wiring, assertion macros, skip helpers, and environment/test utility declarations.
- **Important symbols/config:** `REGISTER_TEST`, `TEST`, `TEST_RET`, `DEFINE_TEST_MAIN*`, `run_test_table()`, large `ASSERT_*` macro family, `ASSERT_SIGNAL`, `ASSERT_RETURN_*`, `TestFunc` linker-section table (`SYSTEMD_TEST_TABLE`), `manager_errno_skip_test()`, `CAN_MEMLOCK_SIZE`.
- **Dependencies:** logging/assert helpers (`log.h`, `log-assert-critical.h`), errno-name mapping, signal/string/stdio utils, static destruct machinery, and various project macros (`UNIQ_T`, `_cleanup_`, `DECLARE_*` families).
- **Integration role:** Used by many test binaries to get uniform behavior: auto-discovered test functions, consistent failure reporting (`log_test_failed_internal`), and predictable process exit semantics.
- **Risks:** Heavy macro metaprogramming and statement expressions can hide side effects; assertion macros may evaluate expressions once but still rely on GNU C extensions; fork/signal assertions and global log assertion-critical toggles can cause subtle test interactions.
- **Study notes:** Read `run_test_table()` and `test_prepare()` implementations next; trace how linker section boundaries (`__start/__stop_SYSTEMD_TEST_TABLE`) are produced by the build/linker script.

## `sources/base-system/systemd/src/shared/tmpfile-util.c`

- **Purpose:** Adds SELinux-aware wrapper for temporary file creation.
- **Important symbols/config:** `fopen_temporary_at_label()` calls `mac_selinux_create_file_prepare_at()`, `fopen_temporary_at()`, then `mac_selinux_create_file_clear()`.
- **Dependencies:** `selinux-util.h`, base tmpfile API from `tmpfile-util.h`.
- **Integration role:** Shared-layer extension used when callers need temp files with correct MAC labels for a target path/context.
- **Risks:** Correctness depends on always clearing SELinux create context; current flow does clear after the create call path, but callers must still handle returned temp path/file lifecycle.
- **Study notes:** Compare with basic `fopen_temporary_at()` semantics (atomicity, permissions, rename pattern).

## `sources/base-system/systemd/src/shared/tmpfile-util.h`

- **Purpose:** Shared header that re-exports basic tmpfile API and adds SELinux-labeling helpers.
- **Important symbols/config:** `fopen_temporary_at_label()`, inline `fopen_temporary_label()` using `AT_FDCWD`.
- **Dependencies:** `../basic/tmpfile-util.h`.
- **Integration role:** Include-path layering trick: libshared users pick this header and gain labeling API without breaking basic-only targets.
- **Risks:** Include-path precedence is part of design; misconfigured include dirs could select wrong header variant.
- **Study notes:** Track which binaries link libshared vs only basic.

## `sources/base-system/systemd/src/shared/tomoyo-util.c`

- **Purpose:** Detects TOMOYO availability once and caches result.
- **Important symbols/config:** `mac_tomoyo_use()`, static `cached_use`, probes `/sys/kernel/security/tomoyo/version`.
- **Dependencies:** `access(2)` and `tomoyo-util.h`.
- **Integration role:** Fast feature gate for TOMOYO-specific behavior in MAC-related paths.
- **Risks:** One-time cache won’t reflect runtime state changes after first call.
- **Study notes:** Search callers to see whether stale cache is acceptable.

## `sources/base-system/systemd/src/shared/tomoyo-util.h`

- **Purpose:** Public declaration for TOMOYO availability helper.
- **Important symbols/config:** `bool mac_tomoyo_use(void);`
- **Dependencies:** `shared-forward.h` for basic shared types.
- **Integration role:** Lightweight interface used from shared code without pulling implementation details.
- **Risks:** None significant in header itself.
- **Study notes:** Confirm naming consistency with other MAC helpers (SELinux/AppArmor).

## `sources/base-system/systemd/src/shared/tpm2-event-log.c`

- **Purpose:** Maps TPM2 event-type numeric IDs to stable string names.
- **Important symbols/config:** Sorted `tpm2_log_event_type_table[]`, comparator `tpm2_log_event_type_info_cmp()`, lookup `tpm2_log_event_type_to_string()` via `typesafe_bsearch`.
- **Dependencies:** `sort-util.h`, constants/macros from `tpm2-event-log.h`.
- **Integration role:** Human-readable decoding of firmware/userspace TPM event log entries.
- **Risks:** Table must remain sorted for bsearch correctness; duplicate textual names exist for some IDs (`EV_EFI_HANDOFF_TABLES2` mapped to `"efi-handoff-tables"`).
- **Study notes:** Validate all known event constants are represented as expected and inspect reverse lookup behavior if implemented elsewhere.

## `sources/base-system/systemd/src/shared/tpm2-event-log.h`

- **Purpose:** Defines TPM2/UEFI event type constants and packed event-log structure layouts.
- **Important symbols/config:** `EV_*` constants, `INITRD_EVENT_TAG_ID`, `LOAD_OPTIONS_EVENT_TAG_ID`, `DECLARE_STRING_TABLE_LOOKUP_TO_STRING(tpm2_log_event_type, uint32_t)`, many `_packed_` structs under `#if HAVE_TPM2`.
- **Dependencies:** `tpm2-util.h` (for TPM types), shared forward declarations.
- **Integration role:** Shared schema contract for parsing/formatting firmware TPM event logs.
- **Risks:** Packed structs are ABI-sensitive and easy to misuse with unaligned accesses; conditional compile paths (`HAVE_TPM2`) can hide type availability mismatches.
- **Study notes:** Cross-check with TCG PFP spec revision expected by comments.

## `sources/base-system/systemd/src/shared/tpm2-util.h`

- **Purpose:** Main TPM2 shared API surface: capability detection, context/handle lifecycle, PCR/policy math, sealing/unsealing flows, event/log helpers, JSON serialization, and feature flags.
- **Important symbols/config:** `TPM2Flags`, `TPM2_PCRS_MAX/MASK`, `Tpm2Context`, `Tpm2Handle`, `Tpm2PCRValue`, `Tpm2PCRPrediction*`, `Tpm2PCRLockPolicy`, `Tpm2Support` ABI-like flags, huge function set for TPM I/O and pure policy calculations, `TPM2B_*_MAKE` and `*_CHECK_SIZE` safety macros, `ERRNO_IS_NEG_TPM2_UNSEAL_BAD_PCR`.
- **Dependencies:** Core utils (`bitfield`, `iovec`, `sha256`, logging), plus `tss2` headers when `HAVE_TPM2`; optional OpenSSL path with `HAVE_OPENSSL`.
- **Integration role:** Shared backbone for `systemd-cryptenroll`, `systemd-cryptsetup`, `systemd-pcr*`, and TPM-capable user-space features, with both runtime TPM ops and offline policy computations.
- **Risks:** Very large API under compile-time feature matrix can drift; TPM2B size macros rely on assertions (debug-time safety) and caller correctness; support flags are externally visible in command exit statuses (ABI sensitivity).
- **Study notes:** Split study into layers: support detection, context/session lifecycle, PCR selection helpers, policy digest calculators, seal/unseal high-level flows.

## `sources/base-system/systemd/src/shared/udev-util.c`

- **Purpose:** Utility layer around udev config parsing, device initialization waiting, sanitization helpers, and availability checks.
- **Important symbols/config:** `udev_parse_config*_`, `device_wait_for_initialization_internal()`, monitor callback `device_monitor_handler()`, `device_is_processed()` (`ID_PROCESSING` semantics), `udev_replace_whitespace()`, `udev_replace_chars()`, `udev_available()` cache/reset.
- **Dependencies:** sd-device/sd-event stack, config parser, path/stat/string/hashmap utilities, UTF-8 and device-node filtering helpers.
- **Integration role:** Shared reliability glue for components that must wait for udev-set properties/devlinks and sanitize identifiers for node naming.
- **Risks:** Async race handling is subtle (event queue timing, REMOVE filtering, timeout path); cached udev availability may become stale if mount state changes; string sanitation behavior affects externally visible names.
- **Study notes:** Focus on the two-pass “check-now + monitor + re-check” logic and semantics of `ID_PROCESSING` workaround for issue referenced in comments.

## `sources/base-system/systemd/src/shared/udev-util.h`

- **Purpose:** Public declarations for shared udev/device helper routines.
- **Important symbols/config:** wait APIs, processed/renaming checks, queue/availability probes, vendor/model getters, property fallback getter.
- **Dependencies:** `conf-parser.h`, shared forward types (`sd_device`, `Hashmap`, `usec_t`).
- **Integration role:** Small stable interface consumed by shared and tool code needing device readiness and metadata extraction.
- **Risks:** API callers must handle tri-state/error-style returns carefully (`bool`-like ints vs negative errno).
- **Study notes:** Audit caller patterns for correct timeout/error handling.

## `sources/base-system/systemd/src/shared/unit-file.c`

- **Purpose:** Core unit-file name/symlink resolution and caching logic for alias/link handling and runlevel translation.
- **Important symbols/config:** `unit_symlink_name_compatible()`, `unit_validate_alias_symlink_or_warn()`, `unit_file_resolve_symlink()`, `unit_file_build_name_map()`, `unit_file_find_fragment()`, `lookup_paths_timestamp_hash_same()`, `FOLLOW_MAX`, `runlevel_to_target()`.
- **Dependencies:** unit name/type helpers, path/chase/fs utilities, hashmap/set/strv, siphash, lookup paths, logging.
- **Integration role:** Builds and maintains in-memory maps from unit names to fragments and aliases across lookup paths; critical for load/enable semantics and alias correctness.
- **Risks:** Complex symlink/alias rules with multiple edge cases (template/instance propagation, dangling links, loops bounded by `FOLLOW_MAX`); cache invalidation based on directory mtimes can miss corner cases if filesystem semantics are unusual.
- **Study notes:** Trace end-to-end: scan search paths → resolve symlinks → build `ids` and reverse `names` map → fragment lookup behavior for instance/template aliases.

## `sources/base-system/systemd/src/shared/unit-file.h`

- **Purpose:** Interface and enums for unit-file state and map/symlink operations.
- **Important symbols/config:** `UnitFileState`, `unit_type_may_alias()`, `unit_type_may_template()`, and declarations for mapping/lookup helpers.
- **Dependencies:** `unit-def.h`, shared forward types (`LookupPaths`, `Hashmap`, `Set`).
- **Integration role:** Declares policy boundaries for what unit types can alias/template and exports the resolver/map APIs.
- **Risks:** `UnitFileState` changes can affect consumers; alias/template policy helper changes alter behavior broadly.
- **Study notes:** Compare state enum usage in status/reporting and install/enable codepaths.

## `sources/base-system/systemd/src/shared/user-record-nss.c`

- **Purpose:** Converts NSS passwd/group (+shadow/gshadow) records into systemd `UserRecord`/`GroupRecord` JSON-backed objects.
- **Important symbols/config:** `nss_passwd_to_user_record()`, `nss_group_to_group_record()`, lookup helpers `nss_*_by_name/by_uid/by_gid`, shadow fetch loops `nss_spwd_for_passwd()` and `nss_sgrp_for_group()`, UTF-8 filters (`utf8_only`, `strv_extend_strv_utf8_only`), `SET_IF` macro for date/lock derivation.
- **Dependencies:** libc NSS APIs (`getpwnam*`, `getspnam_r`, `getgr*`, `getsgnam_r`), JSON builder, password hash validators, UTF-8/string/time helpers.
- **Integration role:** Bridge from legacy NSS identity databases to rich userdb record model used by systemd tooling and services.
- **Risks:** Privilege-dependent shadow access creates intentionally incomplete records; malformed NSS fields are sanitized/mangled (compatibility over strictness); day-to-usec conversions guard overflow but require careful bounds.
- **Study notes:** Verify semantics of `incomplete` flag and record masks (`USER_RECORD_REGULAR/PRIVILEGED`) in downstream auth decisions.

## `sources/base-system/systemd/src/shared/user-record-nss.h`

- **Purpose:** Header exposing NSS-to-record conversion/query functions.
- **Important symbols/config:** `nss_passwd_to_user_record`, `nss_user_record_by_*`, `nss_group_to_group_record`, `nss_group_record_by_*`.
- **Dependencies:** shared forward declarations for passwd/spwd/group/sgrp record types.
- **Integration role:** Clean entry points for code wanting synthesized user/group records without duplicating NSS parsing logic.
- **Risks:** Caller must manage shadow access expectations and propagate incomplete-state semantics.
- **Study notes:** Check which callers request `with_shadow=true` and how failures are surfaced.

## `sources/base-system/systemd/src/shared/user-record-show.c`

- **Purpose:** Pretty-printer for `UserRecord` and `GroupRecord` objects for CLI output.
- **Important symbols/config:** `user_record_show()`, `group_record_show()`, `user_record_state_color()`, helper printers `show_self_modifiable()` and `show_tmpfs_limit()`.
- **Dependencies:** formatting/time/bytes/capability/path/hash utilities, user/group/userdb query APIs, ANSI/glyph helpers.
- **Integration role:** Human-facing diagnostics/status output for user/group management tools.
- **Risks:** Large conditional output surface can drift from record semantics; output includes runtime lookups (group/member resolution) that may fail and needs robust error text paths; minor formatting bugs are easy in long print logic.
- **Study notes:** Map each printed field back to record accessor semantics to ensure consistency and avoid misleading presentation.

## `sources/base-system/systemd/src/shared/user-record-show.h`

- **Purpose:** Declarations for user/group record display helpers and state-to-color mapping.
- **Important symbols/config:** `user_record_state_color()`, `user_record_show()`, `group_record_show()`.
- **Dependencies:** shared forward types.
- **Integration role:** Public presentation interface for callers that already have parsed `UserRecord`/`GroupRecord` data.
- **Risks:** None intrinsic; behavior defined in implementation.
- **Study notes:** Useful anchor when tracing CLI commands that emit account/group detail views.


# Research: sources/base-system/systemd/src/shared/userdb-dropin.h

Source group: `group-008825-324bfd9177e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/systemd/src/shared/user-record.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/shared/user-record.c)
- **Purpose:** Core implementation of `UserRecord`: JSON parsing/validation, sensitive-field handling, default derivation, policy checks (login blocking, password expiry), comparison/matching, and normalization for user/group database consumers.
- **Important symbols/configuration:** `user_record_new/free/load/build`, `user_group_record_mangle`, `dispatch_per_machine`, `dispatch_binding`, `dispatch_status`, `user_record_self_changes_allowed`, `user_record_test_blocked`, `user_record_test_password_change_required`, defaults like `DEFAULT_RATELIMIT_*`, LUKS/PBKDF defaults, auto-resize/rebalance defaults.
- **Dependencies:** Heavy use of `sd-json` dispatch framework; account/path/locale validation utilities; cgroup constants; crypt/auth helpers (`pkcs11`, FIDO2, recovery keys); ID/hostname helpers; `rlimit` utilities; capability-name translation.
- **Integration role:** Acts as the schema+logic engine used by userdb lookup code, drop-in loaders, and related group-record parsing. It provides the authoritative behavior for how records are accepted, overridden (`perMachine`/`binding`/`status`), and interpreted.
- **Risks:** Complexity and very wide field surface increase chance of subtle parse/override bugs; many sentinel values (`UINT64_MAX`, `-1`, invalid enums) require consistent handling across call sites; permissive mode can hide malformed data; self-modifiable filtering is security-sensitive and must preserve the “allowlist from current record” invariant.
- **Study notes:** Trace in this order: `user_group_record_mangle` → `user_record_load` dispatch tables → post-dispatch overrides (`perMachine`, `binding`, `status`) → `user_record_augment`. Then review policy helpers (`*_blocked`, `*_password_change_required`, self-modifiable stripping) since they define runtime auth/authorization semantics.

## [sources/base-system/systemd/src/shared/user-record.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/shared/user-record.h)
- **Purpose:** Public contract for `UserRecord` data model and helper APIs.
- **Important symbols/configuration:** Enums `UserDisposition`, `UserStorage`, `AutoResizeMode`; bitmasks `UserRecordMask`; loader flags `UserRecordLoadFlags` and macros (`USER_RECORD_REQUIRE/ALLOW/STRIP`, `*_MASK` extractors); structs for PKCS#11/FIDO2/recovery key/tmpfs limits; main `UserRecord` struct; `UserDBMatch`.
- **Dependencies:** Shared forward declarations and types (`sd-id128`, `rlimit`, `group-record` interop paths, json dispatch).
- **Integration role:** Defines ABI-level semantics expected by parsers, userdb lookup/iterator code, and other shared components.
- **Risks:** Flag-space encoding is dense and easy to misuse; a few comments/field names imply strict security meaning (e.g., `incomplete`, self-modifiable lists), so callers must not reinterpret loosely.
- **Study notes:** Keep a mapping sheet of section bits vs load flags. The pre-defined load combinations (`LOAD_FULL`, `LOAD_REFUSE_SECRET`, `EXTRACT_SIGNABLE`, etc.) are key to understanding trust boundaries.

## [sources/base-system/systemd/src/shared/userdb-dropin.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/shared/userdb-dropin.c)
- **Purpose:** Loads static drop-in `.user`/`.group` records (and optional `-privileged` companions), parses into `UserRecord`/`GroupRecord`, and validates requested name/ID match.
- **Important symbols/configuration:** `dropin_user_record_by_name/by_uid`, `dropin_group_record_by_name/by_gid`, internal `load_user/load_group`; `USERDB_SUPPRESS_SHADOW` handling controls whether privileged companion is attempted.
- **Dependencies:** `sd_json_parse_file`, variant merge, path construction/search helpers, `user_record_load`/`group_record_load`.
- **Integration role:** Fallback/static source used by `userdb.c` when varlink service coverage is missing or disabled.
- **Risks:** Permission/read failures on privileged companion can mark records `incomplete`; behavior differs between “file missing” vs “permission denied”; correctness depends on strict filename generation and path-source ordering.
- **Study notes:** Focus on `have_privileged` state machine: it influences allowed sections during load and sets `incomplete`, which later consumers may treat as reduced trust/completeness.

## [sources/base-system/systemd/src/shared/userdb-dropin.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/shared/userdb-dropin.h)
- **Purpose:** Declares drop-in lookup APIs and source directory search order macro.
- **Important symbols/configuration:** `USERDB_DROPIN_DIR_NULSTR("userdb")` path list includes `/etc`, `/run`, `/run/host`, `/usr/local/lib`, `/usr/lib`.
- **Dependencies:** Shared forward types (`UserRecord`, `GroupRecord`, `UserDBFlags` via includes).
- **Integration role:** Shared by `userdb-dropin.c` and higher-level userdb orchestrator.
- **Risks:** Directory precedence affects override behavior; `/run/host` inclusion is special and can matter in container/host bridging contexts.
- **Study notes:** Keep this path order in mind when debugging “which record won” issues.

## [sources/base-system/systemd/src/shared/userdb.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/shared/userdb.c)
- **Purpose:** Main orchestrator for user/group/membership queries across varlink services, NSS fallback, drop-ins, and synthetic records.
- **Important symbols/configuration:** `UserDBIterator` state machine; `userdb_start_query`, `userdb_process`, `userdb_on_query_reply`, `userdb_maybe_restart_query`; public lookup APIs (`userdb_*`, `groupdb_*`, `membershipdb_*`); synthetic builders (`root`, `nobody`, `foreign`, numeric); recursion guard `userdb_block_nss_systemd`.
- **Dependencies:** varlink/event loop, json dispatch/building, NSS conversion helpers, drop-in loader, config-file enumeration, UID/GID classification.
- **Integration role:** Central data-source multiplexer used by higher-level account lookup consumers; abstracts heterogeneous backends under one API.
- **Risks:** Multi-source fallback logic is subtle (error precedence, partial data, service restarts on unsupported query fields); iterator lifecycle correctness depends on proper cleanup (`endpwent/endgrent`, varlink set removals); client-side filtering must remain consistent with server behavior to avoid mismatch surprises.
- **Study notes:** Read by flow: direct lookup (`by_name/by_uid`) then enumeration (`all` + iterator getters), then memberships. Pay attention to when source coverage flags (`nss_covered`, `dropin_covered`) suppress fallbacks and when synthetic identities are emitted.

## [sources/base-system/systemd/src/shared/userdb.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/shared/userdb.h)
- **Purpose:** Public API and flags for user/group/membership database queries.
- **Important symbols/configuration:** `UserDBFlags` source exclusion/modifier bits (`EXCLUDE_*`, `SUPPRESS_SHADOW`, `AVOID_MULTIPLEXER`, synthesis toggles, numeric parse/synthesis); iterator API; documented canonical error conventions.
- **Dependencies:** `group-record.h`, `user-record.h`, shared forward declarations.
- **Integration role:** Stable interface for consumers to query identity data with explicit backend/policy controls.
- **Risks:** Flag combinations can produce unintuitive empty results if multiple sources are excluded; callers must handle `-ESRCH` vs transport/service errors distinctly.
- **Study notes:** When debugging lookup behavior, start by decoding effective `UserDBFlags` because they heavily shape source selection and fallback paths.

## [sources/base-system/systemd/src/shared/utmp-wtmp.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/shared/utmp-wtmp.c)
- **Purpose:** Writes session/accounting events to `utmpx`/`wtmpx` (shutdown, reboot, init/login/user process transitions, dead process).
- **Important symbols/configuration:** `utmp_put_shutdown`, `utmp_put_reboot`, `utmp_put_init_process`, `utmp_put_dead_process`; helpers `init_timestamp`, `init_entry`, `write_entry_utmp`, `write_entry_wtmp`, `copy_suffix`.
- **Dependencies:** libc `utmpx` APIs, `uname`, time/log/string helpers.
- **Integration role:** Compatibility/accounting bridge for components that still consume utmp/wtmp semantics.
- **Risks:** Legacy interface sensitivity (fixed-size fields, truncation behavior); differing error treatment (`ENOENT` ignored, `EROFS` warning on wtmp); correctness depends on matching `ut_id` and PID when marking dead processes.
- **Study notes:** `utmp` is treated as key/value replacement and `wtmp` as append-only log; dead-process path intentionally writes different timestamps for utmp vs wtmp.

## [sources/base-system/systemd/src/shared/utmp-wtmp.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/shared/utmp-wtmp.h)
- **Purpose:** Conditional interface wrapper for utmp/wtmp support.
- **Important symbols/configuration:** `#if ENABLE_UTMP` gates real implementations; fallback inline stubs return success when disabled; RAII-like helpers `utxent_start`/`utxent_cleanup`.
- **Dependencies:** `shared-forward.h`, optionally `<utmpx.h>`.
- **Integration role:** Lets callers use a stable API regardless of build-time utmp enablement.
- **Risks:** When `ENABLE_UTMP` is off, side effects silently disappear (intentional), which can confuse diagnostics if accounting is expected.
- **Study notes:** Always confirm build flag state before investigating missing utmp/wtmp records.


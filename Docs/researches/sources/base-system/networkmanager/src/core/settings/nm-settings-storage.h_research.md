# Research: sources/base-system/networkmanager/src/core/settings/nm-settings-storage.h

Source group: `group-003977-37a69055dd0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/settings/nm-settings-storage.h`
- **Purpose:** Defines `NMSettingsStorage`, a `GObject` describing one profile storage origin (plugin + UUID + optional filename) and list links used by settings bookkeeping.
- **Important symbols/config:** `NMSettingsStorage` fields (`_plugin`, `_uuid`, `_filename`, `_storage_lst`, `_storage_by_uuid_lst`), constructor `nm_settings_storage_new()`, comparator `nm_settings_storage_cmp()`, class hook `cmp_fcn`, and assert macro `nm_assert_valid_settings_storage`.
- **Dependencies:** GLib/GObject type system, `CList`, forward-declared `NMSettingsPlugin`, UUID normalization helper `nm_uuid_is_normalized_full()`.
- **Integration role:** Base identity object used throughout settings merge/conflict logic; allows multiple storages per UUID with plugin-priority resolution.
- **Risks:** Heavy reliance on assertions for invariants (normalized UUID, plugin type); release builds depend on callers preserving invariants.
- **Study notes:** Follow implementations of `nm_settings_storage_cmp()` and storage subtype helpers (`is_meta_data`, `is_keyfile_run`, shadow/tombstone helpers) to fully understand priority decisions.

## `sources/base-system/networkmanager/src/core/settings/nm-settings-utils.c`
- **Purpose:** Implements utility helpers for storage indexing and mtime probing.
- **Important symbols/config:** `nm_sett_util_stat_mtime()`, `nm_sett_util_allow_filename_cb()`, `nm_sett_util_storages_add_take()`, `nm_sett_util_storages_steal()`, `nm_sett_util_storages_clear()`.
- **Dependencies:** POSIX `stat/lstat/gettimeofday`, GLib hash tables, `CList`, `NMSettingsStorage`.
- **Integration role:** Maintains dual indexes (by filename/by UUID) with ownership transfer semantics, enabling plugin loaders to deduplicate and track storages efficiently.
- **Risks:** Requires non-NULL filename on add; incorrect caller ownership or list state can corrupt indexes/lists; fallback mtime uses “now” when stat fails, which can blur true file-change ordering.
- **Study notes:** Confirm all callers initialize via `NM_SETT_UTIL_STORAGES_INIT` and always pair add/steal with matching list/hash lifecycle.

## `sources/base-system/networkmanager/src/core/settings/nm-settings-utils.h`
- **Purpose:** Declares storage utility data structures, init macros, lookups, and helper callback types.
- **Important symbols/config:** `NMSettUtilStorages`, `NMSettUtilStorageByUuidHead`, `NM_SETT_UTIL_STORAGES_INIT`, `nm_sett_util_storages_lookup_by_filename()`, `nm_sett_util_storages_lookup_by_uuid()`, `NMSettUtilAllowFilenameData`.
- **Dependencies:** `nm-settings-storage.h`, GLib hash/table APIs, `CList`, project hash/equality helpers (`nm_str_hash`, `nm_pstr_hash`).
- **Integration role:** Shared contract for storage collection management used across settings/plugin codepaths.
- **Risks:** Macro-based initialization is easy to misuse if struct lifetime/zeroing is inconsistent; pointer-key UUID table requires correct key conventions (`&uuid` lookups).
- **Study notes:** Track where `idx_by_uuid` stores full `NMSettUtilStorageByUuidHead` objects (not raw strings) to avoid misunderstanding key ownership.

## `sources/base-system/networkmanager/src/core/settings/nm-settings.c`
- **Purpose:** Core NetworkManager settings engine: loads plugins, merges per-plugin storages into authoritative `NMSettingsConnection` objects, exposes D-Bus settings API, and manages profile lifecycle.
- **Important symbols/config:** `StorageData`, `SettConnEntry`, dirty-merge pipeline (`_connection_changed_track` → `_sett_conn_entry_sds_update` → `_connection_changed_process_*`), plugin priority/conflict checks, tombstone/shadow handling, startup-complete gating, default-wired auto-profile creation, D-Bus handlers (`AddConnection*`, `LoadConnections`, `ReloadConnections`, `SaveHostname`).
- **Dependencies:** Extensive NM core (plugins, connections, manager/devices, auth, D-Bus object layer, keyfile DB, session monitor, hostname manager), GLib/GObject/GModule, POSIX file metadata.
- **Integration role:** Central orchestrator between persistent/in-memory storage backends and runtime connection objects/signals; enforces policy (permissions, visibility, persistence modes, migration behavior).
- **Risks:** High state complexity (dirty lists, reprioritization, tombstones, shadowed storages) can cause subtle regressions; error paths sometimes continue with tombstone fallbacks; startup-complete timing/device readiness logic is sensitive to race/order.
- **Study notes:** Best next deep dives are `_sett_conn_entry_sds_update_cmp_ascending()` (priority semantics), tombstone flows in add/update/delete paths, and plugin-specific keyfile operations (`nms_keyfile_plugin_*`).

## `sources/base-system/networkmanager/src/core/settings/nm-settings.h`
- **Purpose:** Public/internal interface for `NMSettings` object and its connection-management API.
- **Important symbols/config:** GObject type macros, property/signal names, connection CRUD APIs (`nm_settings_add_connection`, `nm_settings_update_connection`, `nm_settings_delete_connection`), lookup/list APIs, startup-complete query, keyfile DB flush hook.
- **Dependencies:** `nm-connection.h`, `nm-settings-connection.h`, related forward types (`NMManager`, `NMDevice`, `NMAuthSubject`, D-Bus invocation).
- **Integration role:** Contract consumed by other core components and D-Bus-facing code; defines lifecycle entry point `nm_settings_start()`.
- **Risks:** API surface mixes synchronous core ops and D-Bus/auth callback paths; callers must supply correct persist/update flags or behavior changes significantly.
- **Study notes:** Cross-reference flag enums (`NMSettingsConnectionPersistMode`, `NMSettingsConnectionUpdateReason`, `NMSettingsConnectionIntFlags`) in their defining headers to interpret call semantics correctly.


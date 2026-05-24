# Research: sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-storage.c

Source group: `group-003987-ce4306fd8bdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-plugin.c`
- **Purpose:** Main `NMSettingsPlugin` implementation for keyfile-backed profiles; owns directory policy (`/run`, `/etc`, `/usr/lib`-like), in-memory storage index, load/reload/update/delete flows, and nmmeta tombstone handling.
- **Important symbols/config:**
  - `NMSKeyfilePluginPrivate`: `dirname_run`, optional `dirname_etc`, `dirname_libs[]`, `storages`.
  - Path/type resolution: `_path_detect_storage_type()`, `_ignore_filename()`, `_get_plugin_dir()`.
  - Load/merge: `_load_file*()`, `_load_dir()`, `_storages_consolidate()`, `reload_connections()`, `load_connections()`.
  - Write ops: `nms_keyfile_plugin_add_connection()`, `nms_keyfile_plugin_update_connection()`, `delete_connection()`.
  - Tombstones: `nms_keyfile_plugin_set_nmmeta_tombstone()`.
  - Config keys used: `[keyfile] path`, `[keyfile] rename`, `[keyfile] unmanaged-devices`; warns deprecated `hostname` and `main.monitor-connection-files`.
- **Dependencies:** `nms-keyfile-reader`, `nms-keyfile-writer`, `nms-keyfile-storage`, `nms-keyfile-utils`, `NMConfig`, `NMSettingsPlugin`/`NMSettingsStorage` infrastructure.
- **Integration role:** Central coordinator between disk representation and NetworkManager settings core; emits load callbacks with connection payload or deletion (`NULL`), and emits unmanaged-spec change signal on config updates.
- **Risks:** Complex reload reconciliation (UUID/file shadowing + reentrancy during callbacks), mixed persistent/runtime semantics, and tombstone simulate vs hard-failure behavior are subtle failure-prone areas.
- **Study notes:** Track storage lifecycle by filename and UUID indexes together; understand priority/shadowing with storage type + mtime + meta-data (implemented in `storage.c` comparator).

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-plugin.h`
- **Purpose:** Public/peer-facing API for the keyfile plugin object.
- **Important symbols/config:** GObject type macros; exported mutators `nms_keyfile_plugin_add_connection()`, `..._update_connection()`, and `..._set_nmmeta_tombstone()`.
- **Dependencies:** `nm-settings-plugin.h`, `nm-settings-storage.h`, `nms-keyfile-utils.h`.
- **Integration role:** Defines the contract used by settings core/tests/adjacent modules to invoke keyfile-specific behaviors beyond base virtual methods.
- **Risks:** API includes nuanced flags (`in_memory`, generated/volatile/external, shadowing, force rename); misuse can create inconsistent disk/runtime behavior.
- **Study notes:** Read together with plugin.c assertions for valid flag combinations.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-reader.c`
- **Purpose:** Parse keyfiles into normalized `NMConnection` plus extract `[nmmeta]` flags.
- **Important symbols/config:**
  - Warning formatter/logging path: `_fmt_warn()`, `_handler_read()`.
  - Main loaders: `nms_keyfile_reader_from_keyfile()`, `nms_keyfile_reader_from_file()`.
  - Ensures `id` and `uuid` (`nm_keyfile_read_ensure_id/uuid`) and then `nm_connection_normalize()`.
  - Reads `[nmmeta]`: `nm-generated`, `volatile`, `external`, `shadowed-storage`, `shadowed-owned`.
- **Dependencies:** `nm-keyfile-internal` read helpers, `nms-keyfile-utils` permission checks, core `NMConnection`.
- **Integration role:** Trusted ingress path from filesystem text to internal connection model used by plugin load/reload.
- **Risks:** Filename-derived ID/UUID fallback can mask bad source data; warning severity mapping influences operator visibility.
- **Study notes:** Distinguish parse-time warnings from hard invalid-connection rejection after normalization.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-reader.h`
- **Purpose:** Reader API declarations.
- **Important symbols/config:** `nms_keyfile_reader_from_keyfile()` and `..._from_file()` signatures expose metadata out-params and optional stat collection.
- **Dependencies:** `nm-connection.h`, `struct stat`, `NMTernary`.
- **Integration role:** Boundary consumed by plugin/writer validation path.
- **Risks:** Many optional out-params; callers must initialize/consume correctly.
- **Study notes:** Compare with writer’s reread validation path for round-trip guarantees.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-storage.c`
- **Purpose:** Concrete `NMSettingsStorage` subtype for keyfile entries (regular profiles and nmmeta tombstones).
- **Important symbols/config:**
  - Constructors: `nms_keyfile_storage_new_connection()`, `..._new_tombstone()`.
  - Mutation/ownership helpers: `nms_keyfile_storage_copy_content()`, `..._steal_connection()`, `..._destroy()`.
  - Ordering logic: `cmp_fcn()` (storage type priority, metadata precedence, then mtime/name).
  - Settings flags bridge: `nm_settings_storage_load_sett_flags()` for RUN-backed runtime flags.
- **Dependencies:** `nm-settings-storage`, plugin type, UUID/connection verification helpers.
- **Integration role:** Encapsulates per-file state and ranking semantics used by storage consolidation and conflict resolution.
- **Risks:** Comparator correctness is critical for deterministic shadowing; union lifetime handling (meta vs conn) must stay consistent.
- **Study notes:** Priority is encoded numerically in storage type enum and inverted in compare macro usage.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-storage.h`
- **Purpose:** Storage object layout and inline query helpers.
- **Important symbols/config:**
  - `NMSKeyfileStorage` union: `conn_data` vs `meta_data`.
  - Immutable identity fields: `storage_type`, `is_meta_data`.
  - Shadowing helpers: `nm_settings_storage_get_shadowed_storage()`, `..._get_filename_for_shadowed_storage()`.
  - Metadata liveness check: `nm_settings_storage_is_meta_data_alive()`.
- **Dependencies:** `NMSettingsStorage`, `NMSKeyfileStorageType`, list primitives.
- **Integration role:** Shared semantic helpers for plugin/settings logic to interpret storage instances safely.
- **Risks:** Bitfield/state interpretation differs by storage type; incorrect helper use can mis-handle tombstones or owned-shadow deletion behavior.
- **Study notes:** Comments explain why some metadata lives per-keyfile (`conn_data`) vs per-UUID (`meta_data`).

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-utils.c`
- **Purpose:** Utility layer for nmmeta filename validation/read/write and secure permission checks.
- **Important symbols/config:**
  - Filename/UUID validation: `nms_keyfile_nmmeta_check_filename()`, `..._filename()`.
  - nmmeta I/O: `nms_keyfile_nmmeta_read()`, `..._read_from_file()`, `..._write()`.
  - File safety: `nms_keyfile_utils_check_file_permissions_stat()`, `..._check_file_permissions()`.
  - nmmeta schema keys: `nmmeta.uuid`, `nmmeta.loaded-path`, `nmmeta.shadowed-storage`.
- **Dependencies:** `nm-keyfile-internal`, IO helpers, UUID helpers, `nm_utils`.
- **Integration role:** Shared safety and metadata persistence primitives used by plugin and reader paths.
- **Risks:** nmmeta supports symlink or regular file; mixed mode increases edge cases. Permission checks can reject operational files if ownership/mode drift.
- **Study notes:** Tombstone fast-path uses symlink to `/dev/null`; richer shadowing info uses regular keyfile content.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-utils.h`
- **Purpose:** Key enums and utility API declarations.
- **Important symbols/config:**
  - `NMSKeyfileFiletype` (`KEYFILE`, `NMMETA`).
  - `NMSKeyfileStorageType` with priority-encoded values (`RUN=1`, `ETC=2`, `LIB_BASE>=3`), plus `NMS_KEYFILE_STORAGE_TYPE_LIB(idx)`.
- **Dependencies:** `NetworkManagerUtils.h`.
- **Integration role:** Canonical type vocabulary used across plugin/reader/writer/storage.
- **Risks:** Storage ordering assumptions are implicit in numeric enum values.
- **Study notes:** Treat enum numeric ordering as behavior, not just labels.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-writer.c`
- **Purpose:** Serialize `NMConnection` to keyfile on disk, handle certificate material, naming/rename policy, and optional reread verification.
- **Important symbols/config:**
  - Cert serialization hook: `cert_writer()` via `_handler_write()`.
  - Main engine: `_internal_write_connection()`.
  - Public entry points: `nms_keyfile_writer_connection()`, `nmtst_keyfile_writer_test_connection()`.
  - Writes `[nmmeta]` runtime flags and shadowing fields.
  - Filename strategy honors existing path, forced rename, optional config-driven follow-rename behavior (via caller `force_rename` ternary).
- **Dependencies:** `nm-keyfile-internal` write helpers, reader for round-trip validation, file IO/chown helpers.
- **Integration role:** Sole writer backend used by plugin add/update operations.
- **Risks:** Contains explicit FIXME: certificate blob writes touch filesystem before whole-profile commit is guaranteed (non-atomic multi-file behavior). Also path collision/chown/unlink error handling can leave partial artifacts.
- **Study notes:** Reread+normalize+exact-compare check is a strong guardrail ensuring emitted keyfile can be re-consumed faithfully.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/nms-keyfile-writer.h`
- **Purpose:** Writer API and filename-allow callback contract.
- **Important symbols/config:** `NMSKeyfileWriterAllowFilenameCb`, `nms_keyfile_writer_connection()`, test helper `nmtst_keyfile_writer_test_connection()`.
- **Dependencies:** `nm-connection.h`, uid/gid types.
- **Integration role:** Abstraction boundary for production writes and tests.
- **Risks:** Caller-controlled filename filter callback can inadvertently block all valid targets.
- **Study notes:** Out-params (`out_reread`, `out_reread_same`) are key for detecting serialization drift.


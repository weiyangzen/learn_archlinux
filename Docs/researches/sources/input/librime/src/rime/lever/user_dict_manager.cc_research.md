# Research: sources/input/librime/src/rime/lever/user_dict_manager.cc

Source group: `group-022712-a9169ab96890`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/librime/src/rime/lever/custom_settings.cc`
- **Purpose:** Implements base customization flow for config overlays: load base config + user `.custom.yaml`, write patch updates, and persist signed customization metadata.
- **Important symbols/configuration:** `remove_suffix()`, `custom_config_file()`, `CustomSettings::Load/Save/Customize/IsFirstRun`; uses `"patch"` map and `"customization"` signature branch.
- **Dependencies:** `Deployer` paths (`staging_dir`, `prebuilt_data_dir`, `user_data_dir`), `Config` API, `Signature`, Boost string suffix check.
- **Integration role:** Common backend used by higher-level settings handlers (e.g., switcher) and levers C API; centralizes write semantics for custom patches.
- **Risks:** `Save()` ignores `SaveToFile` return value (no error propagation); `Load()` returning `false` on missing custom file may be noisy for first-time use; relies on string keys with no schema validation.
- **Study notes:** Patch is set as whole branch intentionally because slash-containing keys cannot be safely set as nested subkeys.

### FILE: `sources/input/librime/src/rime/lever/custom_settings.h`
- **Purpose:** Declares `CustomSettings` abstraction for reading base config and mutating user customization patches.
- **Important symbols/configuration:** `Load`, `Save`, `Customize`, `IsFirstRun`, `modified()`, `config()`; stores `config_id_`, `generator_id_`, `config_`, `custom_config_`.
- **Dependencies:** forward-declared `Deployer`, `rime/config.h`.
- **Integration role:** Base class for specialized settings (`SwitcherSettings`) and wrapped by public levers API.
- **Risks:** `config()` exposes mutable raw pointer, allowing external mutation outside `modified_` tracking.
- **Study notes:** `virtual` methods suggest extension points for alternative load/save policy.

### FILE: `sources/input/librime/src/rime/lever/customizer.cc`
- **Purpose:** Deprecated legacy updater that merges source config + optional custom patch into destination with version/customization tracking.
- **Important symbols/configuration:** `Customizer::UpdateConfigFile()`, `version_key_`, `"customization"` checksum marker, `.custom.yaml` resolution logic.
- **Dependencies:** filesystem copy/equivalent checks, `Config`, `CompareVersionString`, `Checksum`.
- **Integration role:** Older deployment path superseded by compiler plugin, but still documents migration/update semantics.
- **Risks:** Heavy dependence on version-string conventions; catch-all exceptions on file copy hide error specificity; checksum-based customization detection can misbehave if file encoding/normalization changes.
- **Study notes:** Good historical reference for update matrix and compatibility decisions.

### FILE: `sources/input/librime/src/rime/lever/customizer.h`
- **Purpose:** Declares minimal `Customizer` class for legacy update operation.
- **Important symbols/configuration:** ctor takes `source_path`, `dest_path`, `version_key`; `UpdateConfigFile()` marked deprecated.
- **Dependencies:** `rime/common.h` path/string types.
- **Integration role:** Thin interface around deprecated implementation.
- **Risks:** No structured status/error info beyond bool.
- **Study notes:** Useful only when tracing legacy behavior.

### FILE: `sources/input/librime/src/rime/lever/deployment_tasks.cc`
- **Purpose:** Implements major deployment pipeline tasks: modification detection, installation metadata update, workspace/schema/config refresh, user dict maintenance, backup/cleanup/log pruning.
- **Important symbols/configuration:** task classes `DetectModifications`, `InstallationUpdate`, `WorkspaceUpdate`, `SchemaUpdate`, `ConfigFileUpdate`, `PrebuildAllSchemas`, `UserDictUpgrade`, `UserDictSync`, `BackupConfigFiles`, `CleanupTrash`, `CleanOldLogFiles`; helper functions `MaybeCreateDirectory`, `TrashDeprecatedUserCopy`, `ConfigNeedsUpdate`.
- **Dependencies:** `Deployer`, `Config`/resource resolvers/components, filesystem, dictionary compiler stack (`Schema`, `Dictionary`, `DictCompiler`), user dict manager, logging subsystem, boost utilities.
- **Integration role:** Core orchestration layer bridging shared data, user data, schema compilation, and housekeeping; heavily used by deploy lifecycle.
- **Risks:** multiple `time_t`→`int` casts (2038 issue already noted); `SymlinkingPrebuiltDictionaries::Run()` initializes `success=false` and never flips on normal path (likely logic bug); broad filesystem operations may fail under permission/symlink edge cases; task return semantics differ by task (e.g., detect returns “needs update”).
- **Study notes:** Focus first on `WorkspaceUpdate` flow and `ConfigNeedsUpdate` timestamp model; they define incremental rebuild behavior.

### FILE: `sources/input/librime/src/rime/lever/deployment_tasks.h`
- **Purpose:** Declares deployment task suite used by registry/module loader.
- **Important symbols/configuration:** task class interfaces and brief intent comments; `Run(Deployer*)` contract across tasks.
- **Dependencies:** `rime/common.h`, `rime/deployer.h`, `DeploymentTask` base.
- **Integration role:** Public task surface registered by module and instantiated via component registry.
- **Risks:** `WorkspaceUpdate::GetSchemaPath` declared but not shown in `.cc` (either dead declaration or defined elsewhere; verify for drift).
- **Study notes:** Header gives the canonical taxonomy of deploy operations.

### FILE: `sources/input/librime/src/rime/lever/levers_api_impl.h`
- **Purpose:** Implements C-facing Levers API functions by wrapping C++ classes (`CustomSettings`, `SwitcherSettings`, `UserDictManager`) and exports API table.
- **Important symbols/configuration:** `rime_levers_*` function set; lazy static `RimeLeversApi s_api` initialization; conversion via `reinterpret_cast`.
- **Dependencies:** `rime_levers_api.h`, `rime/service.h`, lever classes, `RIME_STRUCT_INIT` macros.
- **Integration role:** ABI bridge for frontends/plugins using C API instead of direct C++ linkage.
- **Risks:** raw pointer casts and manual ownership; returns C strings backed by internal C++ storage (lifetime tied to owning objects); `schema_list` exposes `const_cast` pointers; `customize_item` depends on `RimeConfig->ptr` validity.
- **Study notes:** Validate lifetime/ownership guarantees in API docs before client-side caching of returned pointers.

### FILE: `sources/input/librime/src/rime/lever/levers_module.cc`
- **Purpose:** Registers “levers” module components and binds module API getter.
- **Important symbols/configuration:** `rime_levers_initialize()`, registry keys (e.g., `"workspace_update"`, `"backup_config_files"`), `RIME_REGISTER_CUSTOM_MODULE(levers)`.
- **Dependencies:** `Registry`, deployment task classes, included `levers_api_impl.h`.
- **Integration role:** Entry point wiring deployment tools + C API into module system.
- **Risks:** Registration strings are runtime contracts; typos or drift break component lookup silently until use.
- **Study notes:** Treat as composition root for lever subsystem.

### FILE: `sources/input/librime/src/rime/lever/levers_stdbool.cc`
- **Purpose:** Builds stdbool-flavored variant of levers API module.
- **Important symbols/configuration:** includes `rime_api_stdbool.h`, exports `rime_levers_get_api_stdbool`, registers `levers_stdbool`.
- **Dependencies:** shared `levers_api_impl.h` implementation.
- **Integration role:** Compatibility layer for C consumers expecting `stdbool` signatures.
- **Risks:** dual-module maintenance burden if API table changes and wrappers diverge.
- **Study notes:** Small but important for ABI surface completeness.

### FILE: `sources/input/librime/src/rime/lever/switcher_settings.cc`
- **Purpose:** Implements schema switcher settings on top of `CustomSettings`; discovers schemas, reads selected schemas/hotkeys, writes schema selection customization.
- **Important symbols/configuration:** `SwitcherSettings::Load/Select/SetHotkeys`, `GetAvailableSchemasFromDirectory`, `GetSelectedSchemasFromConfig`, `GetHotkeysFromConfig`; reads `schema_list`, `switcher/hotkeys`, schema metadata keys.
- **Dependencies:** filesystem traversal, Boost suffix checks, `Config`, `Deployer`.
- **Integration role:** Backend for schema chooser UX exposed through Levers API.
- **Risks:** duplicate detection is O(n²) across schema files; `SetHotkeys` unimplemented always returns false; no deterministic precedence when same schema exists in shared/user dirs beyond first-seen.
- **Study notes:** Selection persistence is patch-based (`Customize("schema_list", ...)`), not direct rewrite of base config.

### FILE: `sources/input/librime/src/rime/lever/switcher_settings.h`
- **Purpose:** Declares schema switcher model and interface.
- **Important symbols/configuration:** `SchemaInfo` fields, `SchemaList`, `Selection`, getters for `available/selection/hotkeys`.
- **Dependencies:** inherits `CustomSettings`, uses `rime/common.h`.
- **Integration role:** Type contract used by C API wrappers and UI-facing schema operations.
- **Risks:** `SetHotkeys` contract exists but backend incomplete; callers may assume feature support.
- **Study notes:** `file_path` stored as native-encoding string for external display/interop.

### FILE: `sources/input/librime/src/rime/lever/user_dict_manager.cc`
- **Purpose:** Manages user dictionary lifecycle: list, backup/restore, import/export TSV, legacy upgrade, multi-device sync merge.
- **Important symbols/configuration:** `GetUserDictList`, `Backup`, `Restore`, `Export`, `Import`, `UpgradeUserDict`, `Synchronize`, `SynchronizeAll`; snapshot naming via `UserDb::snapshot_extension()`.
- **Dependencies:** `UserDb`/`Db` components, `UserDbHelper`, `DbSource`, `UserDbMerger`, `UserDbImporter`, `TsvReader/Writer`, filesystem, `Deployer` dirs/IDs.
- **Integration role:** Operational backend for both deployment tasks (`UserDictUpgrade`, `UserDictSync`) and public levers API user-dict commands.
- **Risks:** Assumes dicts can be safely opened (header warns dict should be closed); merge/restore can partially apply data on failures; sync scans all subdirs under `sync_dir` and may process unexpected folder layouts.
- **Study notes:** `Backup()` recreates metadata when user_id mismatch, which is key for cross-install synchronization correctness.

### FILE: `sources/input/librime/src/rime/lever/user_dict_manager.h`
- **Purpose:** Declares user dictionary manager API and core operations.
- **Important symbols/configuration:** `UserDictList`, CRUD-like sync/backup/restore/import/export signatures.
- **Dependencies:** `rime/common.h`, `rime/dict/user_db.h`, forward `Deployer`.
- **Integration role:** Shared contract consumed by C++ tasks and C API wrappers.
- **Risks:** Public methods rely on ambient deployer state and filesystem conditions; return types are mostly bool/int without rich diagnostics.
- **Study notes:** Start with this header, then trace `Restore` and `Synchronize` paths for failure-mode understanding.


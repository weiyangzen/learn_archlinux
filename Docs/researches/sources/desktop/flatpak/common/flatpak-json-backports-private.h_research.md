# Research: sources/desktop/flatpak/common/flatpak-json-backports-private.h

Source group: `group-009657-298632a9a086`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/flatpak/common/flatpak-installation.c`
- **Purpose**: Core implementation of `FlatpakInstallation` (GObject) as the high-level API surface for one installation root (system/user/custom path): list/install/update/uninstall refs, manage remotes/config, launch apps, query update candidates, and monitor changes.
- **Important symbols/configuration**:
  - `FlatpakInstallationPrivate { FlatpakDir *dir_unlocked; char *display_name; }` with global `G_LOCK_DEFINE_STATIC(dir)` guarding replacement/access.
  - Constructors: `flatpak_installation_new_system*()`, `_new_user()`, `_new_for_path()`, `_new_for_dir()`.
  - Access helpers: `_flatpak_installation_get_dir()`, `flatpak_installation_clone_dir*()`, `flatpak_installation_drop_caches()`.
  - Metadata/ref lookup: `get_ref()` builds `FlatpakInstalledRef` from deploy data.
  - Update planning: `flatpak_installation_list_installed_refs_for_update()` uses a `FlatpakTransaction`, aborts on `ready-pre-auth`, and inspects planned operations.
  - Extensive deprecated sync APIs (`install/update/uninstall/*_bundle/*_ref_file`) now redirecting users toward transaction APIs.
- **Dependencies**:
  - Heavy internal dependency on `FlatpakDir` operations (`flatpak-dir-private.h`) and transaction/run machinery.
  - Uses GLib/GIO/GObject patterns (`g_autoptr`, `GPtrArray`, `GHashTable`, signals, `GError`).
  - OSTree integration (`ostree_repo_get_min_free_space_bytes`, remote state/ref listing).
- **Integration role**: Main library boundary object for frontends (GNOME Software/CLI-like tooling) that need installation-scoped actions; bridges stable API (`flatpak-installation.h`) to internal repo/state logic.
- **Risks**:
  - **Thread/cache complexity**: shared `dir_unlocked` pointer swap + cloning pattern can cause subtle stale-view behavior if callers cache objects too long.
  - **Inconsistent side effects**: many operations clone dir for freshness; some mutate via original dir then drop caches—easy to regress if new methods skip cache invalidation.
  - **Deprecated API surface is large**: maintenance burden and behavior compatibility constraints.
  - **Error-path nuance**: update-candidate discovery intentionally expects abort error; changes there can silently break callers/tests.
- **Study notes**:
  - Read alongside `flatpak-transaction*` and `flatpak-dir*` to understand real install/update semantics.
  - The “clone dir before pull/prune/update” pattern is intentional for thread-safety and config freshness—treat as invariant.

### FILE: `sources/desktop/flatpak/common/flatpak-installation.h`
- **Purpose**: Public API declaration for `FlatpakInstallation`.
- **Important symbols/configuration**:
  - Public enums: `FlatpakUpdateFlags`, `FlatpakInstallFlags`, `FlatpakUninstallFlags`, `FlatpakLaunchFlags`, `FlatpakQueryFlags`, `FlatpakStorageType`.
  - Declares lifecycle/query/remote/config/install/update/uninstall/appstream/related-refs APIs.
  - Deprecation annotations (`G_GNUC_DEPRECATED_FOR(...)`) push users to transaction APIs.
- **Dependencies**: `gio`, `flatpak-installed-ref.h`, `flatpak-instance.h`, `flatpak-remote.h`, and `FlatpakRefKind` family.
- **Integration role**: Stable ABI contract for clients; maps to implementation in `flatpak-installation.c`.
- **Risks**:
  - Flag semantics are compatibility-sensitive; bit assignments cannot change.
  - Deprecated functions still exported, so behavior drift can break old consumers.
- **Study notes**:
  - Good entrypoint for API inventory and migration status (legacy sync methods vs transaction flow).

### FILE: `sources/desktop/flatpak/common/flatpak-installed-ref-private.h`
- **Purpose**: Private constructor declaration for `FlatpakInstalledRef`.
- **Important symbols/configuration**:
  - `flatpak_installed_ref_new(...)` takes decomposed ref identity + deploy/update metadata + appdata/content-rating fields.
- **Dependencies**: `flatpak-installed-ref.h`, `flatpak-dir-private.h` (`FlatpakDecomposed`).
- **Integration role**: Internal bridge used by installation code (`get_ref()`) to materialize public `FlatpakInstalledRef`.
- **Risks**:
  - Long constructor parameter list is error-prone (ordering mistakes).
- **Study notes**:
  - Candidate for future struct/builder pattern if refactoring for maintainability.

### FILE: `sources/desktop/flatpak/common/flatpak-installed-ref.c`
- **Purpose**: GObject implementation of installed-ref metadata object (`FlatpakInstalledRef`, subclass of `FlatpakRef`).
- **Important symbols/configuration**:
  - Private fields include origin, latest commit, deploy dir, subpaths, installed size, EOL/EOL-rebase, localized appdata fields, content rating map.
  - Property plumbing (`PROP_*`) exposes these fields; many appdata/EOL properties are construct-only.
  - File loaders: `flatpak_installed_ref_load_metadata()`, `flatpak_installed_ref_load_appdata()`.
  - Factory: `flatpak_installed_ref_new()` canonicalizes empty subpaths to `NULL`.
- **Dependencies**: GLib object/property system, filesystem reads via `g_file_get_contents`, `FlatpakRef` base class.
- **Integration role**: Data transfer object returned by installation listing/query/update APIs.
- **Risks**:
  - Direct file reads from deploy paths can fail/race with uninstalls.
  - Consumers may assume appdata exists; loader explicitly can fail.
- **Study notes**:
  - Understand property names as ABI-facing; changing names or semantics is breaking.

### FILE: `sources/desktop/flatpak/common/flatpak-installed-ref.h`
- **Purpose**: Public header for `FlatpakInstalledRef` type and getters.
- **Important symbols/configuration**:
  - Type macros + accessor API for origin/subpaths/size/deploy dir/latest commit/EOL/appdata/content rating.
  - `load_metadata()` and `load_appdata()` exposed as runtime file accessors.
- **Dependencies**: `gio/gio.h`, `flatpak-ref.h`.
- **Integration role**: Public representation of locally installed app/runtime state.
- **Risks**:
  - Public getters imply long-term field semantics stability.
- **Study notes**:
  - Pair with `flatpak_ref_*` APIs for full identity+state handling.

### FILE: `sources/desktop/flatpak/common/flatpak-instance-private.h`
- **Purpose**: Private API for creating/managing runtime instance directories and per-app shared temp/runtime resources.
- **Important symbols/configuration**:
  - Constructors: `flatpak_instance_new()`, `_new_for_id()`.
  - Directory/id utilities: `get_apps_directory()`, `get_instances_directory()`, `allocate_id()`.
  - Per-app resource setup: `ensure_per_app_dir/dev_shm/tmp/xdg_runtime_dir`, `claim_per_app_temp_directory()`.
  - Environment export: `flatpak_instance_get_run_environ()`.
- **Dependencies**: private interaction with `flatpak-instance.c`, GLib types.
- **Integration role**: Internal runtime/session plumbing used during launch and cleanup.
- **Risks**:
  - Security-sensitive path/link validation contracts; callers must preserve call ordering/lock expectations.
- **Study notes**:
  - Read with implementation comments; this header alone omits critical invariants.

### FILE: `sources/desktop/flatpak/common/flatpak-instance.c`
- **Purpose**: Implements `FlatpakInstance` (running sandbox descriptor) plus instance ID allocation and GC of stale instance/per-app state.
- **Important symbols/configuration**:
  - `FlatpakInstancePrivate` stores IDs/dirs, parsed `.flatpak-info`, app/runtime identifiers, `pid` and `child_pid`.
  - Runtime info readers: `get_instance_info()`, `get_pid()`, `get_child_pid()` (parses `bwrapinfo.json`).
  - Instance lifecycle helpers: `flatpak_instance_allocate_id()`, `flatpak_instance_iterate_all_and_gc()`, `flatpak_instance_gc_per_app_dirs()`.
  - Security-critical temp-dir reuse check: `flatpak_instance_claim_per_app_temp_directory()` validates link target shape/ownership/marker file.
- **Dependencies**:
  - GLib/GObject + json-glib; Linux syscalls (`openat`, `fcntl` locks, `kill`, `mkdir`, `stat`).
  - GLnx helper utilities for safe fd/path operations.
- **Integration role**: Backing for `flatpak_installation_launch_full()` instance reporting and for session-level runtime bookkeeping.
- **Risks**:
  - **Race-sensitive GC**: lockfile age heuristic (`+3s`) mitigates but does not eliminate timing complexity.
  - **Security surface**: symlink/ownership validation is critical for `/dev/shm` cleanup/reuse; regressions could be dangerous.
  - **Process liveness is inherently racy** (`kill(pid,0)` checks).
- **Study notes**:
  - Preserve lock protocol semantics (`.ref` read/write locks) if modifying GC or per-app directory logic.

### FILE: `sources/desktop/flatpak/common/flatpak-instance.h`
- **Purpose**: Public API for inspecting running Flatpak sandboxes (`FlatpakInstance`).
- **Important symbols/configuration**:
  - Discovery: `flatpak_instance_get_all()`.
  - Accessors for identity/runtime/commit/PIDs/info keyfile.
  - Liveness check: `flatpak_instance_is_running()`.
- **Dependencies**: GLib object system.
- **Integration role**: Public observability interface for running instances; used by tools/UIs and by launch flows returning `FlatpakInstance`.
- **Risks**:
  - Consumers may over-trust snapshot data despite race warnings.
- **Study notes**:
  - Treat returned process data as best-effort, not transactional truth.

### FILE: `sources/desktop/flatpak/common/flatpak-json-backports-private.h`
- **Purpose**: Compatibility shim for older json-glib versions lacking autoptr cleanup declarations.
- **Important symbols/configuration**:
  - Under `!JSON_CHECK_VERSION(1,1,2)`, defines `G_DEFINE_AUTOPTR_CLEANUP_FUNC` for common Json* types.
- **Dependencies**: `json-glib`.
- **Integration role**: Build-time portability helper; reduces conditional clutter elsewhere.
- **Risks**:
  - Version-guard mistakes can cause duplicate macro definitions or missing cleanup helpers.
- **Study notes**:
  - Keep aligned with minimum supported json-glib in build system.

### FILE: `sources/desktop/flatpak/common/flatpak-json-oci-private.h`
- **Purpose**: Internal OCI/Docker schema and API declarations for Flatpak’s OCI transport/image metadata handling.
- **Important symbols/configuration**:
  - Media type constants for OCI and Docker manifests/layers/config.
  - Descriptor/index/manifest/image/signature structs and GObject wrapper types (`FlatpakOciManifest`, `FlatpakOciIndex`, `FlatpakOciImage`, `FlatpakOciSignature`, etc.).
  - Helper APIs for label export/copy, arch mapping, index manifest selection, delta lookup.
- **Dependencies**: `flatpak-json-private.h`, GLib hash tables/strings, GObject type system.
- **Integration role**: Foundation for OCI registry/image operations in internal codepaths (manifest parsing, selection, metadata/signature modeling).
- **Risks**:
  - Schema drift vs OCI/Docker specs can break interoperability.
  - Many raw struct fields/strings imply ownership/lifetime discipline requirements.
- **Study notes**:
  - Track where these types are serialized/deserialized to verify mediatype handling and arch selection logic.


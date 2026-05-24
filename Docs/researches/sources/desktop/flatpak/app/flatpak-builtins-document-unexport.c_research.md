# Research: sources/desktop/flatpak/app/flatpak-builtins-document-unexport.c

Source group: `group-009651-50d177ecc72b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/app/flatpak-builtins-document-export.c`
- **Purpose:** Implements `flatpak document-export`, exporting a file/directory into the document portal and optionally granting/revoking per-app permissions.
- **Important symbols/config:** option flags (`--unique`, `--transient`, `--noexist`, allow/forbid permission flags, repeated `--app`), portal flags (`XDP_ADD_FLAGS_*`), and D-Bus methods `Add`, `AddNamed`, `AddFull`.
- **Dependencies:** Session bus, `org.freedesktop.portal.Documents` proxy (`flatpak-document-dbus-generated.h`), `GUnixFDList` for fd passing, GLib path/file helpers.
- **Integration role:** Bridge from Flatpak CLI into xdg-document-portal, then emits resulting portal path (`mountpoint/doc_id/basename`) for scripting/chaining.
- **Risks:** Directory export requires portal version >= 4 (runtime compatibility gate); permission defaults include read unless explicitly forbidden; multiple DBus call paths increase behavior divergence.
- **Study notes:** `--noexist` exports by opening parent dir + basename (`AddNamed`), while directory export uses `AddFull` intentionally to preserve older portal compatibility for regular files.

### `sources/desktop/flatpak/app/flatpak-builtins-document-info.c`
- **Purpose:** Implements `flatpak document-info` for one file, showing portal ID/path/origin and per-app permissions.
- **Important symbols/config:** `xdp_dbus_documents_call_lookup_sync`, `..._info_sync`; empty `doc_id` means “Not exported”.
- **Dependencies:** Same document portal DBus proxy and mount-point discovery as export command.
- **Integration role:** Read-only inspection tool complementing export/unexport flows.
- **Risks:** Output formatting is user-facing text only (not structured JSON), so automation must parse carefully.
- **Study notes:** Builds portal path from original basename and looked-up `doc_id`, not from returned origin path.

### `sources/desktop/flatpak/app/flatpak-builtins-document-list.c`
- **Purpose:** Implements `flatpak document-list`, with selectable columns and optional JSON output.
- **Important symbols/config:** `--columns`, `--json`; table schema in `all_columns`; `print_documents()` drives output.
- **Dependencies:** Document portal `List`, `GetMountPoint`, and optionally per-doc `Info`; `flatpak-table-printer`.
- **Integration role:** Enumerates exported documents globally or filtered by APPID.
- **Risks:** If `application`/`permissions` columns requested, code does per-document `Info` calls (N+1 DBus behavior); potential performance hit on large stores.
- **Study notes:** Multi-row output per document is used when multiple app permission entries exist.

### `sources/desktop/flatpak/app/flatpak-builtins-document-unexport.c`
- **Purpose:** Implements `flatpak document-unexport`, deleting an exported document entry.
- **Important symbols/config:** `--doc-id` toggles input mode (raw doc ID vs file lookup).
- **Dependencies:** Document portal DBus `Lookup` and `Delete`.
- **Integration role:** Symmetric cleanup command for `document-export`.
- **Risks:** If `--doc-id` is omitted, correctness depends on current path-to-doc lookup; renamed/moved files may confuse users.
- **Study notes:** Completion helper can list live document IDs directly from portal when `--doc-id` is active.

### `sources/desktop/flatpak/app/flatpak-builtins-enter.c`
- **Purpose:** Implements `flatpak enter`, executing a command inside a running sandbox’s namespaces/chroot.
- **Important symbols/config:** namespace list (`user_base`, `ipc`, `net`, `pid`, `mnt`, `user`), `setns()`, `chroot()`, `setuid/setgid`, `drop_all_caps()`.
- **Dependencies:** `/proc` introspection, `flatpak_instance_get_all()`, Linux namespaces/capabilities, GLib process spawning.
- **Integration role:** Debug/admin tool for live sandbox introspection and command execution.
- **Risks:** Privilege/namespace assumptions can fail (`EPERM`/`EACCES` paths); environment reconstruction is manual and selective; `capset()` return is unchecked.
- **Study notes:** Accepts instance PID, app ID, or instance ID, then maps to child sandbox PID before joining namespaces.

### `sources/desktop/flatpak/app/flatpak-builtins-history.c`
- **Purpose:** Implements `flatpak history`, reading Flatpak activity from systemd journal.
- **Important symbols/config:** `--since`, `--until`, `--reverse`, `--columns`, `--json`; `FLATPAK_MESSAGE_ID` journal match.
- **Dependencies:** `sd-journal` (guarded by `HAVE_LIBSYSTEMD`), table printer, ref decomposition helpers.
- **Integration role:** Audit/reporting view over install/update/remove operations.
- **Risks:** Disabled entirely without libsystemd; time parsing in `parse_time()` is permissive and may be fragile for edge formats; skips some entries (appstream pulls, temp-repo pulls) by design.
- **Study notes:** Installation filtering is done by matching journal `INSTALLATION` field to selected dirs.

### `sources/desktop/flatpak/app/flatpak-builtins-info.c`
- **Purpose:** Implements `flatpak info` for installed app/runtime, with friendly report mode and script-friendly flag outputs.
- **Important symbols/config:** many `--show-*` flags, `--file-access`, `--show-extensions`; fallback to friendly mode when no explicit show flags.
- **Dependencies:** `FlatpakDir` deploy data/metadata APIs, OSTree commit metadata, context/export permission logic.
- **Integration role:** Primary introspection command for installed refs and deployment metadata.
- **Risks:** Large mixed-mode function with many branches; extension inspection can fail mid-loop if dependent deploys missing; output shape varies significantly by option set.
- **Study notes:** `--file-access PATH` resolves effective exported filesystem mode (`hidden`, `read-only`, `read-write`) from computed app exports.

### `sources/desktop/flatpak/app/flatpak-builtins-install.c`
- **Purpose:** Implements `flatpak install` across remote refs, bundles (`.flatpak`), refs (`.flatpakref`/URI), and OCI images.
- **Important symbols/config:** install transaction builder (`create_install_transaction`), options for pull/deploy/deps/related/static-deltas/sdk/debug/reinstall/or-update/sideload.
- **Dependencies:** CLI/quiet transaction implementations, remote state resolution, HTTP loader, bundle/ref/image adders.
- **Integration role:** Core acquisition/deployment pipeline for apps/runtimes.
- **Risks:** Remote auto-detection and fuzzy matching can select unexpected targets if ambiguous; many control flags interact (`--noninteractive` implies yes, include-sdk/debug implies or-update).
- **Study notes:** Command auto-detects mode from first arg suffix/prefix unless mode is explicitly forced (`--bundle/--from/--image`).

### `sources/desktop/flatpak/app/flatpak-builtins-kill.c`
- **Purpose:** Implements `flatpak kill`, terminating running instances by app ID or instance ID.
- **Important symbols/config:** retries (`FLATPAK_BUILTIN_KILL_N_RETRIES`), `kill_instances()`/`kill_id()`, `SIGKILL`.
- **Dependencies:** `flatpak_instance_get_all()` and PID extraction from instance metadata.
- **Integration role:** Operational control command for running sandboxes.
- **Risks:** Uses hard kill only (no graceful signal path); kill syscall errors are not surfaced per-instance.
- **Study notes:** Re-queries running instances between retries to handle races/disappearing processes.

### `sources/desktop/flatpak/app/flatpak-builtins-list.c`
- **Purpose:** Implements `flatpak list` for installed refs with rich column selection and JSON mode.
- **Important symbols/config:** filters (`--app`, `--runtime`, `--arch`, `--all`, `--app-runtime`, `--show-details`, `--columns`).
- **Dependencies:** per-installation ref listing, deploy/deploy-data loading, table printer, ref parsing helpers.
- **Integration role:** Main inventory view over installed Flatpak content.
- **Risks:** Partial failures downgrade to warnings and skipped rows (possible incomplete output); repeated per-ref deploy loads can be expensive.
- **Study notes:** Hides many runtime subrefs by default unless `--all` or missing parent relation dictates showing.

### `sources/desktop/flatpak/app/flatpak-builtins-make-current.c`
- **Purpose:** Implements switching current deployed branch for an app (`flatpak make-current` behavior).
- **Important symbols/config:** `--arch`, required APP + BRANCH resolution via partial ref parsing.
- **Dependencies:** installation lock (`flatpak_dir_lock`), deploy dir existence check, `flatpak_dir_make_current_ref`, export update.
- **Integration role:** State mutation tool for branch pinning/rollback-like workflows.
- **Risks:** Operation spans multiple steps (make current, update exports, mark changed); failures after switch can leave partially-applied side effects.
- **Study notes:** Explicitly requires branch; does not infer branch when ambiguous.

### `sources/desktop/flatpak/app/flatpak-builtins-mask.c`
- **Purpose:** Implements `flatpak mask` to manage update/auto-install masks by pattern.
- **Important symbols/config:** `--remove`; config key namespace `"masked"`.
- **Dependencies:** directory config pattern APIs (`flatpak_dir_get_config_patterns`, append/remove).
- **Integration role:** Policy control for suppressing automatic updates/install actions matching patterns.
- **Risks:** Pattern semantics live elsewhere; this command does little validation beyond append/remove success.
- **Study notes:** With no args, acts as list operation and prints current mask patterns.

### `sources/desktop/flatpak/app/flatpak-builtins-override.c`
- **Purpose:** Implements `flatpak override`, merging sandbox context overrides globally or per app.
- **Important symbols/config:** `--reset`, `--show`, plus full `FlatpakContext` option group injected into CLI parser.
- **Dependencies:** override keyfile load/save helpers, context metadata merge/load/save.
- **Integration role:** Persistent runtime-permission/environment override layer for launches.
- **Risks:** Behavior differs significantly among reset/show/merge paths; invalid app names are rejected early.
- **Study notes:** If override file is missing, command creates empty keyfile and then merges provided context options.

### `sources/desktop/flatpak/app/flatpak-builtins-permission-list.c`
- **Purpose:** Implements `flatpak permission-list`, enumerating portal permission store rows.
- **Important symbols/config:** optional `[TABLE] [ID]` narrowing; `--json`.
- **Dependencies:** `org.freedesktop.impl.portal.PermissionStore` DBus proxy, variant iteration, table printer.
- **Integration role:** Administrative visibility into portal permission database.
- **Risks:** Prints raw `data` variant text, which may vary across portal implementations/versions.
- **Study notes:** When no table is given, it iterates all tables returned by `get_permission_tables(store)`.

### `sources/desktop/flatpak/app/flatpak-builtins-permission-remove.c`
- **Purpose:** Implements targeted deletion from permission store: whole entry or single app permission.
- **Important symbols/config:** `remove_item()` version-conditional behavior (native `DeletePermission` in store v2, manual rewrite otherwise).
- **Dependencies:** PermissionStore DBus methods `Delete`, `DeletePermission`, `Lookup`, `Set`.
- **Integration role:** Low-level mutation command for repairing/revoking portal permissions.
- **Risks:** Manual rewrite path can race with other writers (noted by upstream FIXME); relies on portal table caching behavior being consistent.
- **Study notes:** Includes explicit compatibility logic for older permission store versions.

### `sources/desktop/flatpak/app/flatpak-builtins-permission-reset.c`
- **Purpose:** Implements bulk reset of permissions for one app or all apps (`--all`) across all tables.
- **Important symbols/config:** `reset_permissions_for_app()`, `remove_for_app()`, `--all`.
- **Dependencies:** PermissionStore list/lookup/set DBus calls, table enumeration helper.
- **Integration role:** Global cleanup/repair primitive used for revocation resets.
- **Risks:** Full-table rewrites are broad and can conflict with portal-side caches/concurrent updates.
- **Study notes:** Iterates every ID in every table and reconstructs permission maps excluding matching app keys.

### `sources/desktop/flatpak/app/flatpak-builtins-permission-set.c`
- **Purpose:** Implements `flatpak permission-set` for assigning permissions and optional per-entry data payload.
- **Important symbols/config:** args `TABLE ID APP_ID [PERMISSION…]`, `--data` parsed as GVariant.
- **Dependencies:** PermissionStore `SetPermission` and `SetValue`; static completion vocab for common tables/IDs/permission values.
- **Integration role:** Main CLI writer for portal permission grants/denials.
- **Risks:** No strict validation of table/id/permission compatibility at CLI layer beyond DBus errors.
- **Study notes:** Data write is optional and separate from permission write, enabling metadata updates without changing grants.

### `sources/desktop/flatpak/app/flatpak-builtins-permission-show.c`
- **Purpose:** Implements `flatpak permission-show APP_ID`, filtering permission-store rows to one app.
- **Important symbols/config:** `list_for_app()` scans each table/ID and emits rows only when `key == app_id`; `--json`.
- **Dependencies:** PermissionStore DBus proxy and table printer.
- **Integration role:** App-centric permission audit command.
- **Risks:** Full scan over all table IDs can be costly on large stores; output depends on table/data heterogeneity.
- **Study notes:** Unlike `permission-list`, this always requires APP_ID and traverses all tables automatically.

### `sources/desktop/flatpak/app/flatpak-builtins-pin.c`
- **Purpose:** Implements `flatpak pin` to prevent automatic runtime removal via pattern list.
- **Important symbols/config:** `--remove`; config key namespace `"pinned"`; runtime-only matching.
- **Dependencies:** same config-pattern helpers used by mask command.
- **Integration role:** Retention policy control for runtimes.
- **Risks:** Pattern misuse can keep obsolete runtimes indefinitely.
- **Study notes:** Explicitly derived from mask implementation (comment notes code copy).

### `sources/desktop/flatpak/app/flatpak-builtins-preinstall.c`
- **Purpose:** Implements `flatpak preinstall`, syncing Flatpaks designated by the operating system image.
- **Important symbols/config:** transaction flags similar to install (`--no-pull`, `--no-deploy`, `--include-sdk/debug`, etc.), plus sideload repos.
- **Dependencies:** transaction API (`flatpak_transaction_add_sync_preinstalled`), quiet/CLI transaction frontends.
- **Integration role:** OS integration path for preloaded/default Flatpak sets.
- **Risks:** Same transaction-flag interactions as install; behavior depends on preinstall metadata availability in installation.
- **Study notes:** Cleanly no-ops with “Nothing to do.” when transaction queue is empty.

### `sources/desktop/flatpak/app/flatpak-builtins-ps.c`
- **Purpose:** Implements `flatpak ps`, listing running Flatpak instances and optional activity/background state.
- **Important symbols/config:** column system (`instance`, `pid`, `application`, runtime fields, `active`, `background`), `--json`.
- **Dependencies:** instance metadata API, optional background-portal DBus call (`GetAppState`) across GNOME/GTK/KDE backends.
- **Integration role:** Runtime process visibility for operators and tooling.
- **Risks:** Activity flags depend on portal backend availability; unknown/unavailable state prints `?`.
- **Study notes:** Uses per-instance runtime ref decomposition to expose runtime ID/branch neatly.

### `sources/desktop/flatpak/app/flatpak-builtins-remote-add.c`
- **Purpose:** Implements `flatpak remote-add` from URL or `.flatpakrepo` metadata, with extensive remote policy/config flags.
- **Important symbols/config:** `common_options` + `add_options`, `get_config_from_opts()`, `load_options()`, GPG import/verify controls, collection/authenticator settings.
- **Dependencies:** remote config/key APIs (`flatpak_dir_modify_remote`, repo recreate/update), HTTP loader for remote config files.
- **Integration role:** Primary remote bootstrap/configuration command.
- **Risks:** Large option surface with interacting booleans; collection ID explicitly requires GPG verification and keys; post-add metadata refresh may warn and continue on IO/resolution failures.
- **Study notes:** `--if-not-exists` still may update existing remote filter intentionally for backward-compatible behavior.

### `sources/desktop/flatpak/app/flatpak-builtins-remote-delete.c`
- **Purpose:** Implements `flatpak remote-delete`, optionally forcing removal even when refs are installed.
- **Important symbols/config:** `--force`; prompt+transaction uninstall path when refs from remote are still installed.
- **Dependencies:** duplicate-remote resolution across dirs, installed-ref scanning, quiet uninstall transaction, remote removal API.
- **Integration role:** Remote lifecycle cleanup and dependency pruning.
- **Risks:** Interactive prompt required in non-force path; partial uninstall/removal failures can interrupt flow.
- **Study notes:** Special-case for `*-origin` remotes: they may already be removed once dependent refs are removed.

### `sources/desktop/flatpak/app/flatpak-builtins-remote-info.c`
- **Purpose:** Implements `flatpak remote-info`, showing metadata/commit/log for a ref in a remote.
- **Important symbols/config:** selector flags (`--app/--runtime`, `--arch`, `--commit`, `--cached`, `--sideloaded`, `--log`, `--show-*`).
- **Dependencies:** remote state/cache APIs, commit loading and metadata parsing, appstream metadata lookup, ref decomposition.
- **Integration role:** Remote-side counterpart of local `flatpak info`; used before install/update decisions.
- **Risks:** Cached mode may operate on stale info; metadata availability varies by remote/commit (warns on missing `xa.metadata`).
- **Study notes:** Supports both friendly report and terse machine-friendly output, mirroring local `info` style.

### `sources/desktop/flatpak/app/flatpak-builtins-remote-list.c`
- **Purpose:** Implements `flatpak remote-list` with configurable columns and JSON output.
- **Important symbols/config:** `--show-details`, `--show-disabled`, `--columns`, `--json`; `all_columns` includes metadata/profile fields.
- **Dependencies:** per-dir remote enumeration and getters (`title`, `subset`, `filter`, `collection`, `prio`, gpg verify), table printer.
- **Integration role:** Inventory/diagnostics for configured remotes across installations.
- **Risks:** Option column synthesis depends on multiple per-remote config sources; mixed-installation output can be ambiguous without `installation` in options/details.
- **Study notes:** When multiple installations are included, source installation is appended in `options` column rather than as a dedicated always-on column.


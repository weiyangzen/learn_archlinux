# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-vpn-plugin-info.c

Source group: `group-004027-63ce767c3c49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-core-impl/nm-vpn-plugin-info.c`

**Purpose**
- Implements `NMVpnPluginInfo` (a `GObject` + `GInitable`) that loads, validates, normalizes, and exposes VPN plugin metadata from `.name` keyfiles.
- Provides list/discovery helpers to load plugin infos from configured directories, deduplicate/conflict-check them, and resolve service types/aliases.

**Important symbols and configuration**
- Directory defaults:
- `DEFAULT_DIR_ETC = NMCONFDIR "/VPN"`
- `DEFAULT_DIR_LIB = NMLIBDIR "/VPN"`
- Runtime override via env var `NM_VPN_PLUGIN_DIR` (`_nm_vpn_plugin_info_get_default_dir_user`).
- Filename/security checks:
- `nm_vpn_plugin_info_validate_filename()` enforces `.name` suffix and disallows leading dot.
- `nm_vpn_plugin_info_check_file_full()` / `_nm_vpn_plugin_info_check_file()` enforce optional absolute path, filename pattern, owner/mode checks through `_nm_utils_check_file`.
- Core constructors/init:
- `nm_vpn_plugin_info_new_from_file()`, `nm_vpn_plugin_info_new_with_data()`, `init_sync()`.
- Mandatory keyfile fields in `[connection]`: `name`, `service`; optional `aliases`.
- Data model:
- Private fields cache parsed values (`name`, `service`, `aliases`, `auth_dialog`) and a flattened `keys` hash (`(group,key)->string`) for `const char *` lookup semantics.
- List and lookup APIs:
- `nm_vpn_plugin_info_list_load()`, `_nm_vpn_plugin_info_list_load_dir()`, add/remove/find helpers, `nm_vpn_plugin_info_list_find_service_type()`, `nm_vpn_plugin_info_list_get_service_types()`.
- Editor plugin loading:
- `nm_vpn_plugin_info_load_editor_plugin()` loads once using `nm_vpn_editor_plugin_load_from_file()`; failed first attempt is sticky until reset with `nm_vpn_plugin_info_set_editor_plugin(NULL)`.

**Dependencies**
- GLib/GObject/GIO: `GObject`, `GInitable`, `GKeyFile`, `GSList`, `GArray`, `GHashTable`, `GDir`.
- NetworkManager internals:
- Error domain/types from `nm-errors.h`.
- Utility helpers/macros (`_nm_utils_check_file`, dict-key helpers, string helpers, bool parsing, `NM_DBUS_INTERFACE`).
- VPN editor plugin API: `NMVpnEditorPlugin`, loader/setter hooks.
- POSIX: `stat`, `getuid()`.

**Integration role**
- Acts as the metadata authority bridging on-disk VPN plugin descriptors to libnm/runtime consumers.
- Supplies deterministic plugin selection behavior:
- Directory priority: user override dir, then lib dir, then etc dir.
- Stable sorting by mtime/ctime then filename before dedupe/conflict handling.
- Enforces uniqueness across plugin `name` and key properties (`connection.service`, `libnm.plugin`, `gnome.properties`) to prevent ambiguous plugin resolution.
- Supports service-type normalization for caller UX: full service names, aliases, plugin names, and hardcoded short names (`known_names`).

**Risks and edge cases**
- Trust boundary depends on file checks: callers bypassing `_nm_vpn_plugin_info_check_file*` and calling `new_from_file()` directly skip ownership/permission validation.
- Conflict policy is strict but limited to selected keys; semantic collisions outside those keys are not detected.
- One-shot editor plugin load can lock in transient failures until explicit reset.
- `auth-dialog` relative paths are normalized to `LIBEXECDIR` basename only; directory parts are intentionally discarded.
- Hardcoded `known_names` can drift from actual plugin ecosystem over time.
- Deterministic ordering uses filesystem timestamps, which can still change unexpectedly across package operations.

**Study notes**
- Trace call chain first: `nm_vpn_plugin_info_list_load()` -> `_list_load_dir()` -> `new_from_file()` -> `init_sync()`.
- Focus on `keys` hash design: it intentionally duplicates keyfile strings so getters return stable `const char *`.
- Compare `find_by_service`/`find_service_type` behavior to understand alias and abbreviation resolution rules.
- Review `_check_no_conflict()` with sample `.name` files to see why duplicate rejection can occur even when plugin names differ.


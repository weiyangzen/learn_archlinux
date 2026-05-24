# Research: sources/base-system/networkmanager/src/libnm-core-aux-extern/nm-libnm-core-aux.c

Source group: `group-004009-89568eab8f6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/libnm-core-aux-extern/README.md`
- **Purpose**: Defines `libnm-core-aux-extern` as a static helper library parallel to `libnm-core-aux-intern`, but explicitly **not** for `libnm-core-impl`.
- **Important configuration**: Architectural rule: do not link/use this library from `libnm-core-impl`.
- **Dependencies**: Conceptual dependency on shared behavior/usage model of `libnm-core-aux-intern`.
- **Integration role**: Boundary-setting doc for where these auxiliary APIs are allowed in the build graph.
- **Risks**: Misuse by internal core implementation could violate intended layering.
- **Study notes**: Treat this as a policy file; verify consumers in Meson targets when auditing layering.

### FILE: `sources/base-system/networkmanager/src/libnm-core-aux-extern/meson.build`
- **Purpose**: Builds static library `nm-core-aux-extern` from `nm-libnm-core-aux.c`.
- **Important symbols/configuration**: `static_library('nm-core-aux-extern', ...)`.
- **Dependencies**: `libnm_core_public_dep`, `glib_dep`.
- **Integration role**: Packaging point that exports auxiliary conversion/parsing helpers without embedding them into `libnm-core-impl`.
- **Risks**: If additional sources are added but not listed here, symbols won’t be available at link time.
- **Study notes**: Cross-check target linkage sites to confirm “extern-only” placement is preserved.

### FILE: `sources/base-system/networkmanager/src/libnm-core-aux-extern/nm-dispatcher-api.h`
- **Purpose**: Public constants/enums for NetworkManager dispatcher D-Bus API and action/property keys.
- **Important symbols/configuration**:
  - D-Bus identifiers: `NM_DISPATCHER_DBUS_SERVICE`, `...INTERFACE`, `...PATH`.
  - Property keys: `NMD_CONNECTION_PROPS_*`, `NMD_DEVICE_PROPS_*`.
  - Action names: `NMD_ACTION_*` (up/down, VPN events, DHCP change, DNS change, device add/delete, etc.).
  - Result enum: `DispatchResult` with success/failure/timeout states.
- **Dependencies**: Macro/string contract with dispatcher service and consumers; no code-level includes.
- **Integration role**: Shared protocol header for event/action naming consistency.
- **Risks**: String constants are ABI/API contract surface; accidental rename breaks interoperability.
- **Study notes**: Include guard is spelled `__NM_DISPACHER_API_H__` (missing “T” in “DISPATCHER”); safe if consistent, but worth noting when searching.

### FILE: `sources/base-system/networkmanager/src/libnm-core-aux-extern/nm-libnm-core-aux.c`
- **Purpose**: Implements string↔object conversions and render helpers for:
  - `NMTeamLinkWatcher`
  - `NMIPRoute` (to string buffer)
  - `NMWireGuardPeer`
- **Important symbols/configuration**:
  - Internal parse metadata: `KeyType`, `ParseData`, `TeamLinkWatcherKeyInfo`, `_team_link_watcher_key_infos[]`.
  - Watcher type mapping: `_team_link_watcher_get_watcher_type_from_name()`.
  - Public APIs:
    - `nm_utils_team_link_watcher_to_string()/from_string()`
    - `_nm_ip_route_to_string()`
    - `_nm_utils_wireguard_peer_to_string()/from_string()`
  - Defaults encoded in key table (e.g., `missed-max=3`, `vlanid=-1`, bool defaults false).
- **Dependencies**:
  - GLib (`GString`, `GError`, token utilities).
  - NM utility/parsing helpers (`_nm_utils_ascii_str_to_int64`, `_nm_utils_ascii_str_to_bool`, `nm_utils_enum_from_str`, `nm_utils_escaped_tokens_split`).
  - NM setting/model APIs (`nm_team_link_watcher_*`, `nm_ip_route_*`, `nm_wireguard_peer_*`).
- **Integration role**: Normalizes textual representations used by config/CLI/serialization boundaries while enforcing type/range validation.
- **Risks**:
  - Team watcher parser mutates token buffer in-place at `'='`; relies on writable token storage.
  - Strict key validation rejects unknown/duplicate/mis-scoped attributes (correct but potentially brittle to forward-compat extensions).
  - WireGuard peer parser splits on spaces, then semicolons for `allowed-ips`; malformed delimiters fail hard.
  - Sensitive field handling (`preshared-key`) is serialized plainly in string form.
- **Study notes**:
  - Round-trip self-check exists under high assert level (`NM_MORE_ASSERTS > 5`) for team watcher.
  - `_nm_ip_route_to_string()` special-cases default routes (`0.0.0.0/0`, `::/0`) to `"default"`.

### FILE: `sources/base-system/networkmanager/src/libnm-core-aux-extern/nm-libnm-core-aux.h`
- **Purpose**: Public header for auxiliary conversion helpers and team watcher key/type enums.
- **Important symbols/configuration**:
  - `NMTeamLinkWatcherType` bitflags: `ETHTOOL`, `NSNAPING`, `ARPING`.
  - `NMTeamLinkWatcherKeyId` ordered key enum aligned with C table in implementation.
  - API declarations:
    - `nm_utils_team_link_watcher_to_string()/from_string()`
    - `_nm_ip_route_to_string()`
    - `_nm_utils_wireguard_peer_to_string()/from_string()`
- **Dependencies**: Includes `nm-setting-ip-config.h`, `nm-setting-team.h`, `nm-setting-wireguard.h`.
- **Integration role**: Exposes parsing/formatting utilities to external users of this auxiliary static library.
- **Risks**: Enum order/count (`_NM_TEAM_LINK_WATCHER_KEY_NUM`) must stay synchronized with implementation table; drift would break parsing logic.
- **Study notes**: `_nm_ip_route_to_string` uses forward declaration `struct _NMStrBuf`, keeping header lighter and reducing include coupling.


# Research: sources/base-system/networkmanager/examples/lua/lgi/change-vpn-username.lua

Source group: `group-003906-809c0614f493`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/examples/lua/lgi/add-connection.lua`
- **Purpose:** Demonstrates creating and adding a new Ethernet connection profile to NetworkManager via libnm async API.
- **Important symbols/configuration:** `uuid()`, `create_profile(name)`, `added_cb(...)`, `NM.SimpleConnection`, `NM.SettingConnection`, `NM.SettingWired`, `client:add_connection_async(con, persist, nil, added_cb, nil)`, optional CLI arg `persistent`.
- **Dependencies:** Lua `lgi` module (`GLib`, `NM` namespaces), running NetworkManager daemon with D-Bus access.
- **Integration role:** Example of write-path provisioning workflow: construct settings object graph, submit asynchronously, handle completion in GLib main loop.
- **Risks:** `math.randomseed(os.time())` inside `uuid()` can reduce randomness quality; several variables are implicit globals (`profile`, `s_con`, `main_loop`), which is fragile; `string.find("persistent", persist, 1)` accepts prefixes (not strict equality).
- **Study notes:** Good reference for async callback shape in Lua GI bindings (`add_connection_async` + `add_connection_finish`) and minimum fields needed for wired profile creation.

### `sources/base-system/networkmanager/examples/lua/lgi/change-vpn-username.lua`
- **Purpose:** Updates username-related VPN data item on an existing VPN connection profile.
- **Important symbols/configuration:** `vpn2username` map (VPN plugin type -> key name), lookup order `id -> uuid -> path`, type check via `con:is_type(NM.SETTING_VPN_SETTING_NAME)`, persistence via `con:commit_changes(true)`.
- **Dependencies:** `lgi.NM`, existing saved VPN profile, plugin service names matching `.*%.(.*)` extraction logic.
- **Integration role:** Example of profile mutation path and plugin-specific setting key handling.
- **Risks:** Limited VPN type map (unknown plugins fail); `service_name:match(".*%.(.*)")` assumes dotted service string; implicit globals (`client`, `con`, `vpn`, etc.).
- **Study notes:** Useful pattern for robust profile resolution (id/uuid/path fallback) and for understanding that VPN “username” key names are plugin-specific, not uniform.

### `sources/base-system/networkmanager/examples/lua/lgi/deactivate-all.lua`
- **Purpose:** Deactivates active connections, optionally filtered by connection type.
- **Important symbols/configuration:** `connection_types` allowlist constants, `known_ctype(...)`, `client:get_active_connections()`, `client:deactivate_connection(ac, nil, nil)`.
- **Dependencies:** `lgi.NM`, active NM connections; terminal ANSI color support for status output.
- **Integration role:** Operational example for disconnect workflows and type-based filtering.
- **Risks:** Broad disconnect impact if no type is provided; allowlist may lag newer NM setting types; uses globals (`connections`, `ok`, `err`).
- **Study notes:** Shows practical mapping between active connection object (`NMActiveConnection`) and deactivation API, including per-connection success/failure handling.

### `sources/base-system/networkmanager/examples/lua/lgi/get-basic-nm-info.lua`
- **Purpose:** Prints high-level NetworkManager runtime properties and object counts.
- **Important symbols/configuration:** `NM.Client.new()`, properties like `version`, `state`, `startup`, `networking_enabled`, `wireless_enabled`, `#client.devices`, `#client.connections`, `#client.active_connections`.
- **Dependencies:** `lgi.NM`, reachable NetworkManager service.
- **Integration role:** Read-only health/status snapshot example for diagnostics or smoke checks.
- **Risks:** Output is raw enum/property values (not human-friendly decoding); implicit global `client`.
- **Study notes:** Quick baseline script to confirm libnm binding works and to inspect manager-wide state before deeper operations.

### `sources/base-system/networkmanager/examples/lua/lgi/get-ips.lua`
- **Purpose:** Retrieves per-device IP addresses, gateways, routes, and DNS details for IPv4 and IPv6.
- **Important symbols/configuration:** constants `AF_INET=2`, `AF_INET6=10`; helpers `show_addresses`, `show_gateway`, `show_routes`, `show_dns`; uses `dev:get_ip4_config()` / `dev:get_ip6_config()` and related getters.
- **Dependencies:** `lgi.NM`, target interface name argument, device present in NM.
- **Integration role:** Detailed read-path example for consuming `NMIP4Config`/`NMIP6Config` from device objects.
- **Risks:** Many implicit globals in helper functions (`ip_cfg`, `addr`, `prefix`, etc.); assumes `get_device_type()` string printability; minimal validation of empty/`nil` fields beyond config existence.
- **Study notes:** Good reference for object traversal from `NM.Client -> NMDevice -> NMIP*Config -> addresses/routes/DNS` and output formatting conventions.

### `sources/base-system/networkmanager/examples/lua/lgi/list-connections.lua`
- **Purpose:** Lists saved connection profiles, optionally dumping all setting key/values.
- **Important symbols/configuration:** CLI arg `details`, `client:get_connections()`, `c:for_each_setting_value(print_values, nil)`, callback `print_values(setting, key, value, flags, data)`.
- **Dependencies:** `lgi.NM` (and imports `GLib` though unused), existing NM stored profiles.
- **Integration role:** Inventory/reporting example; demonstrates generic iteration over setting values.
- **Risks:** `string.find("details", details, 1)` allows prefixes; value formatting uses `value.value` assumption from GI wrapper; globals (`connections`) and mixed `pairs` iteration.
- **Study notes:** Helpful for discovering schema content of real profiles without manually querying each setting type.

### `sources/base-system/networkmanager/examples/lua/lgi/list-devices.lua`
- **Purpose:** Prints basic information for all devices known to NetworkManager.
- **Important symbols/configuration:** `client:get_devices()`, properties/methods: `NM.DEVICE_INTERFACE`, `get_hw_address()`, `get_device_type()`, `get_driver()`, `get_state()`.
- **Dependencies:** `lgi.NM` (imports `GLib` though unused), active NM service.
- **Integration role:** Simple device inventory entry point before device-specific operations.
- **Risks:** Formatting indentation inconsistency; implicit globals (`devices`); raw state/type values may need decoding in production tools.
- **Study notes:** Minimal example of iterating `NMDevice` objects and accessing both indexed properties and method-based getters.

### `sources/base-system/networkmanager/examples/lua/lgi/show-wifi-networks.lua`
- **Purpose:** Enumerates Wi-Fi devices and scanned access points, printing RF/security/signal details.
- **Important symbols/configuration:** `os.setlocale('')` (for unicode signal bars), `ssid_to_utf8`, `flags_to_string`, `flags_to_security`, `print_ap_info`, NM utils (`utils_ssid_to_utf8`, `utils_wifi_freq_to_channel`, `utils_wifi_strength_bars`).
- **Dependencies:** `lgi.NM`, Wi-Fi device(s), available scan results/AP cache.
- **Integration role:** Read-only wireless survey example bridging AP flags to human-readable security labels.
- **Risks:** Heuristic security labeling (`WEP/WPA1/WPA2/802.1X`) may not capture all modern combinations; removes `"NONE"` keys by mutating returned flag tables; implicit globals (`client`, `devs`, `ssid`).
- **Study notes:** Strong reference for interpreting AP capability flags and presenting concise wireless diagnostics from NM APIs.


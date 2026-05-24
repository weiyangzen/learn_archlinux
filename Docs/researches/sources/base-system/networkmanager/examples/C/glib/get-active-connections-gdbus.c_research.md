# Research: sources/base-system/networkmanager/examples/C/glib/get-active-connections-gdbus.c

Source group: `group-003902-db9054ee804d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `add-connection-gdbus.c`
- **Purpose:** Demonstrates low-level creation of a wired connection profile by calling `org.freedesktop.NetworkManager.Settings.AddConnection` directly via GDBus.
- **Important symbols/config:**
  - `nm_utils_uuid_generate()` local helper (copied from libnm core style) using `uuid_generate_random`.
  - D-Bus constants: `NM_DBUS_SERVICE`, `NM_DBUS_PATH_SETTINGS`, `NM_DBUS_INTERFACE_SETTINGS`.
  - Setting keys: `NM_SETTING_CONNECTION_UUID/ID/TYPE`, `NM_SETTING_IP_CONFIG_METHOD`.
  - Variant schema: `a{sa{sv}}` for full connection settings map.
- **Dependencies:** `gio-2.0`, `libnm` headers/constants, `uuid`; no runtime libnm API calls beyond headers/macros.
- **Integration role:** Canonical example for consumers that cannot or do not want to use libnm object APIs but still need to provision connections.
- **Risks/limitations:**
  - Hard-coded profile name `__Test connection__`.
  - Minimal validation; relies on NM daemon-side validation.
  - Synchronous D-Bus call blocks caller.
- **Study notes:** Good reference for exact GVariant packing and ownership semantics around floating variants.

### `add-connection-libnm.c`
- **Purpose:** Shows higher-level async connection creation using libnm abstractions.
- **Important symbols/config:**
  - `nm_simple_connection_new`, `nm_setting_connection_new`, `nm_setting_wired_new`, `nm_setting_ip4_config_new`.
  - `nm_client_add_connection_async(..., added_cb, loop)` with `nm_client_add_connection_finish`.
  - Connection type literal `"802-3-ethernet"` and IPv4 method `NM_SETTING_IP4_CONFIG_METHOD_AUTO`.
- **Dependencies:** `glib-2.0`, `libnm`.
- **Integration role:** Preferred app-level path when integrating with NM from GLib apps; avoids manual D-Bus marshalling.
- **Risks/limitations:**
  - Uses main loop and async callback; unsuitable as-is for non-GLib event models.
  - Hard-coded connection name and type.
- **Study notes:** Clear contrast with GDBus version; demonstrates idiomatic libnm lifecycle + async completion.

### `get-active-connections-gdbus.c`
- **Purpose:** Retrieves NM `ActiveConnections` and resolves each to backing saved connection settings using raw D-Bus properties/method calls.
- **Important symbols/config:**
  - Property calls through `org.freedesktop.DBus.Properties.Get`.
  - Manager property: `"ActiveConnections"` expected type `ao`.
  - ActiveConnection property: `"Connection"` expected object path variant.
  - Settings retrieval: `GetSettings` on `NM_DBUS_INTERFACE_SETTINGS_CONNECTION`.
- **Dependencies:** `gio-2.0`, NM D-Bus interface constants (headers).
- **Integration role:** End-to-end example mapping runtime active objects to persisted connection config details.
- **Risks/limitations:**
  - Heavy use of `g_assert`; process may abort on unexpected daemon data.
  - Multiple synchronous calls per active connection can be slow/blocking.
  - Printing logic filters only `[]`; other noisy values still printed.
- **Study notes:** Useful for understanding NM object model linkage: Manager -> ActiveConnection -> Settings.Connection.

### `get-ap-info-libnm.c`
- **Purpose:** Enumerates Wi-Fi devices/APs and prints RF/security/identity metadata.
- **Important symbols/config:**
  - Flag decoding helper `ap_wpa_rsn_flags_to_string()` for `NM_802_11_AP_SEC_*`.
  - AP getters: SSID/BSSID/frequency/mode/bitrate/strength/WPA/RSN flags.
  - Device flow: `nm_client_get_devices` -> `NM_IS_DEVICE_WIFI` -> AP list.
- **Dependencies:** `libnm`, `glib`, stdio/stdlib.
- **Integration role:** Diagnostic/reporting sample for Wi-Fi scanning and security capability interpretation.
- **Risks/limitations:**
  - Security label heuristics are simplified and may not capture all modern combinations precisely.
  - Potential typo strings (`pair_wpe40`, `group_wpe104`) are presentation-only but may confuse users.
  - No explicit handling of empty AP list beyond silent loop.
- **Study notes:** Good catalog of AP/device properties and practical SSID byte-to-UTF8 conversion with `nm_utils_ssid_to_utf8`.

### `list-connections-gdbus.c`
- **Purpose:** Lists saved connection object paths via direct D-Bus `ListConnections`.
- **Important symbols/config:**
  - Proxy to `NM_DBUS_INTERFACE_SETTINGS` on `NM_DBUS_PATH_SETTINGS`.
  - Return unpacking `(^ao)` into null-terminated object-path array.
- **Dependencies:** `gio-2.0`, NM D-Bus constants header.
- **Integration role:** Minimal primitive for tooling that later dereferences each settings object separately.
- **Risks/limitations:**
  - Prints only object paths, no human-readable metadata.
  - Synchronous call, limited error recovery.
- **Study notes:** Smallest possible reference for invoking NM settings service from GDBus.

### `list-connections-libnm.c`
- **Purpose:** Lists known connections with key metadata (id/uuid/type/path/timestamp) via libnm.
- **Important symbols/config:**
  - `nm_client_get_connections`, per-item `nm_connection_get_setting_connection`.
  - Timestamp formatting via `localtime_r` + `strftime`.
  - Guard: `nm_client_get_nm_running`.
- **Dependencies:** `libnm`, `glib`, libc time APIs.
- **Integration role:** Human-readable connection inventory utility pattern.
- **Risks/limitations:**
  - Cast `(time_t *)&timestamp` assumes compatible width/layout; non-ideal portability style.
  - If NM not running, exits early without cleanup of `client` in that branch.
- **Study notes:** Demonstrates extracting both libnm object path and semantic settings fields.

### `meson.build`
- **Purpose:** Builds all GLib C examples in this directory with shared dependency wiring.
- **Important symbols/config:**
  - `examples` table pairing executable name with extra deps.
  - Only `add-connection-gdbus` adds `uuid_dep`; all include `libnm_dep`.
  - Loop-generated `executable()` targets from `<name>.c`.
- **Dependencies:** Meson vars expected from parent scope (`libnm_dep`, `uuid_dep`).
- **Integration role:** Central build manifest for example suite; keeps per-example dependency deltas concise.
- **Risks/limitations:**
  - Assumes every source filename matches target name exactly.
  - If parent doesn’t define deps, configure-time failure.
- **Study notes:** Good pattern for compact many-target example directories.

### `monitor-nm-running-gdbus.c`
- **Purpose:** Watches ownership of D-Bus name `org.freedesktop.NetworkManager` to infer daemon up/down state.
- **Important symbols/config:**
  - `g_bus_watch_name` with `on_name_appeared` / `on_name_vanished`.
  - Runs indefinitely on `GMainLoop`.
- **Dependencies:** `gio-2.0` only.
- **Integration role:** Lightweight health/watchdog primitive without NM-specific API coupling.
- **Risks/limitations:**
  - Pure name ownership check; does not validate functional readiness.
  - No signal handling/termination path beyond external process stop.
- **Study notes:** Clean template for bus-name liveness monitoring in GLib apps.

### `monitor-nm-state-gdbus.c`
- **Purpose:** Subscribes to NM `StateChanged` signal and prints mapped textual state.
- **Important symbols/config:**
  - `nm_state_to_string(NMState)` mapping for major states.
  - Proxy flags: `DO_NOT_LOAD_PROPERTIES` and `DO_NOT_AUTO_START`.
  - Signal hook: `g_signal_connect(proxy, "g-signal", ...)` and `strcmp(signal_name, "StateChanged")`.
- **Dependencies:** `gio-2.0`, `nm-dbus-interface.h` (`NMState` enum etc.).
- **Integration role:** Event-driven state monitor suitable for status UIs or logging agents.
- **Risks/limitations:**
  - Ignores all signals except `StateChanged`; no reconciliation with current state snapshot at startup.
  - Infinite loop with no built-in shutdown logic.
- **Study notes:** Shows minimal signal-path parsing from raw `GVariant` parameters.

### `vpn-import-libnm.c`
- **Purpose:** Imports a VPN profile file using available NM VPN editor plugins, validates it, then adds it to NM.
- **Important symbols/config:**
  - Plugin discovery: `nm_vpn_plugin_info_list_load`.
  - Per-plugin attempts: `nm_vpn_plugin_info_load_editor_plugin`, `nm_vpn_editor_plugin_import`.
  - Validation: `nm_connection_normalize`.
  - Add flow: `nm_client_add_connection_async` + `nm_client_add_connection_finish` via `RequestData`.
- **Dependencies:** `libnm`, `glib`; runtime availability of VPN editor plugins.
- **Integration role:** Reference workflow for generic “try all plugins” VPN import tools.
- **Risks/limitations:**
  - Requires plugin ecosystem installed; failures are common in minimal environments.
  - Repeats “Adding connection ...” log line (minor duplication).
  - No timeout/cancellation around async add loop wait.
- **Study notes:** Strong example of staged import pipeline: discover -> attempt -> normalize -> persist.


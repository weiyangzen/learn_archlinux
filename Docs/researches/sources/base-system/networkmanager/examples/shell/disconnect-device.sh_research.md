# Research: sources/base-system/networkmanager/examples/shell/disconnect-device.sh

Source group: `group-003912-a349c82b4363`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [active-wifi.sh](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/examples/shell/active-wifi.sh)
- **Purpose:** Enumerates NM devices via D-Bus, filters Wi-Fi devices, and prints connected SSID/BSSID per interface.
- **Important symbols/config:** `NM_SERVICE_NAME`, `NM_OBJECT_PATH`, `DEVICE_IFACE`, `DEVICE_WIFI_IFACE`, `ACCESS_POINT_IFACE`, `NM_GET_DEVICES`, `DBUS_PROPERTIES_GET`; helpers `get_devices()`, `get_property()`, `is_wifi_device()`, `show_active_ssids()`.
- **Dependencies:** `dbus-send`, `grep`, `cut`, `awk`; requires NetworkManager on system bus and read access to its D-Bus APIs.
- **Integration role:** Example of traversing object paths (`GetDevices` -> device -> `ActiveAccessPoint` -> AP properties) in shell without NM client libraries.
- **Risks:** `if \`is_wifi_device\`; then` is shell-fragile (command substitution instead of direct function call), unquoted expansions/backtick loops can break on unusual output, parsing human-formatted `dbus-send` output is brittle.
- **Study notes:** Good reference for NM object model and property lookup flow; for production scripts prefer `gdbus`/`busctl`/`nmcli` with machine-readable output.

### [disconnect-device.sh](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/examples/shell/disconnect-device.sh)
- **Purpose:** Finds a device by interface name and calls `org.freedesktop.NetworkManager.Device.Disconnect`.
- **Important symbols/config:** `DEVICE_IFACE`, `DEVICE_DISCONNECT`, `NM_GET_DEVICES`, `DBUS_PROPERTIES_GET`; core flow in `disconnect_device()`.
- **Dependencies:** `dbus-send`, `grep`, `cut`, `awk`, `sed`; NetworkManager D-Bus access required.
- **Integration role:** Minimal control-path example showing method invocation on a specific device object path discovered at runtime.
- **Risks:** Interface matching is exact string compare only; parsing assumes stable `dbus-send` text format; no privilege/error diagnostics beyond “found/not found”.
- **Study notes:** Useful pattern for “discover then act” on NM device objects; modern equivalents would use NM D-Bus bindings or `nmcli device disconnect <ifname>`.

### [get-hostname.sh](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/examples/shell/get-hostname.sh)
- **Purpose:** Reads NM Settings `Hostname` property through `org.freedesktop.DBus.Properties.Get`.
- **Important symbols/config:** `SERVICE_NAME`, `OBJECT_PATH` (`/org/freedesktop/NetworkManager/Settings`), `METHOD`; `sed` extracts quoted string.
- **Dependencies:** `dbus-send`, `sed`; comments also show `gdbus`/`qdbus` alternatives.
- **Integration role:** Smallest possible example of property read from a non-root NM object.
- **Risks:** `sed` extraction is format-dependent and may mis-handle unexpected output forms; no explicit failure handling.
- **Study notes:** Good starter for D-Bus property semantics (`interface`, `property` args to `Get`); useful comparison point for cleaner `gdbus call` usage.

### [list-devices.sh](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/examples/shell/list-devices.sh)
- **Purpose:** Lists NM-known interfaces with type, driver, and state.
- **Important symbols/config:** Mapping functions `devtype_to_name()` and `state_to_name()` (numeric enums -> labels), plus `get_devices()`, `get_device_property()`, `list_devices_details()`.
- **Dependencies:** `dbus-send`, `grep`, `cut`, `awk`, `sed`; NetworkManager on system bus.
- **Integration role:** Demonstrates multi-property introspection per device and local enum decoding for readable diagnostics.
- **Risks:** Enum tables are snapshot-style and can become stale; parsing is brittle; backtick command substitution and mostly unquoted variables reduce robustness.
- **Study notes:** Strong example for understanding NM device state machine values and `DeviceType` IDs; for long-term maintenance, source enum definitions from headers or authoritative docs instead of hardcoding.

### [nm-logging.sh](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/examples/shell/nm-logging.sh)
- **Purpose:** Calls `org.freedesktop.NetworkManager.SetLogging` to change runtime log level/domains.
- **Important symbols/config:** Positional args `LOG_LEVEL` and `LOG_DOMAINS`; D-Bus target service/object/method are inline.
- **Dependencies:** `dbus-send`; permission to call logging API on system bus.
- **Integration role:** Direct operational control example for troubleshooting without editing config files first.
- **Risks:** No argument validation, no guardrails for invalid levels/domains, and no rollback/readback in script itself.
- **Study notes:** Useful for transient debugging workflows; pair with explicit “reset to normal” steps (`info` level) in operational runbooks.


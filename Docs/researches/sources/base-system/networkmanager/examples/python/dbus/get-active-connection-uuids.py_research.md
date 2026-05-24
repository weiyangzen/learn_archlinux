# Research: sources/base-system/networkmanager/examples/python/dbus/get-active-connection-uuids.py

Source group: `group-003908-d789d4c3d097`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/examples/python/dbus/add-connection-compat.py`
- Purpose: Create a wired connection profile via `Settings.AddConnection` using pre-1.0-compatible IPv4 fields.
- Important symbols/config: `ip_to_int()`, `s_con` (`type`, generated `uuid`, `id`), `s_ip4["addresses"]` as legacy `[[addr,prefix,gateway]]`, `ipv6.method=ignore`.
- Dependencies: `dbus`, `socket`, `struct`, `uuid`; system bus; `org.freedesktop.NetworkManager.Settings`.
- Integration role: Compatibility sample for older NM schemas; contrasts with `add-connection.py`.
- Risks: Uses legacy IPv4 schema (`addresses`) that is obsolete in newer guidance; no error handling around D-Bus call.
- Study notes: Useful for understanding wire format migration from integer IPv4 tuples to structured `address-data`.

### `sources/base-system/networkmanager/examples/python/dbus/add-connection.py`
- Purpose: Add wired profile using NM 1.0+ IPv4 schema.
- Important symbols/config: `ipv4.address-data` (`[{address,prefix}]`), `ipv4.gateway`, `method=manual`, wired `duplex=full`.
- Dependencies: `dbus`, `uuid`, NM Settings interface.
- Integration role: Canonical modern alternative to compat script.
- Risks: Hardcoded sample IP/gateway; no validation or exception handling.
- Study notes: Demonstrates the current structured setting style (`a{sv}` payloads) for IPv4.

### `sources/base-system/networkmanager/examples/python/dbus/add-wifi-eap-connection.py`
- Purpose: Add WPA-Enterprise (EAP-TLS) Wi-Fi profile.
- Important symbols/config: `path_to_value()` builds null-terminated `file://` `ByteArray`; `802-1x` with `eap=["tls"]`, cert/key paths, key password.
- Dependencies: `dbus`, `uuid`; NM Settings API.
- Integration role: Example of multi-setting profile (`802-11-wireless`, `802-11-wireless-security`, `802-1x`).
- Risks: Plaintext credentials/password; placeholder cert paths; assumes file URI byte encoding accepted by NM.
- Study notes: Good reference for secret-bearing profile structure and cert/key property shapes.

### `sources/base-system/networkmanager/examples/python/dbus/add-wifi-psk-connection.py`
- Purpose: Add WPA-PSK Wi-Fi profile.
- Important symbols/config: `key-mgmt=wpa-psk`, `auth-alg=open`, `psk`, `mode=infrastructure`, DHCP IPv4.
- Dependencies: `dbus`, `uuid`, NM Settings API.
- Integration role: Minimal personal Wi-Fi connection creation flow.
- Risks: Hardcoded secret; no secret-agent interaction; no failure path handling.
- Study notes: Baseline template for PSK provisioning via D-Bus settings map.

### `sources/base-system/networkmanager/examples/python/dbus/add-wifi-sae-connection.py`
- Purpose: Add WPA3-Personal (SAE) Wi-Fi profile.
- Important symbols/config: `802-11-wireless-security.key-mgmt="sae"`, `psk`, SSID byte array.
- Dependencies: `dbus`, `uuid`, NM Settings.
- Integration role: WPA3 variant of Wi-Fi creation examples.
- Risks: SAE support depends on NM/wpa_supplicant/AP capabilities; hardcoded password.
- Study notes: Shows minimal delta from WPA2-PSK sample to WPA3-SAE.

### `sources/base-system/networkmanager/examples/python/dbus/checkpoint.py`
- Purpose: Create NM checkpoint for selected interfaces, then rollback or destroy interactively.
- Important symbols/config: `CheckpointCreate(devList, interval, 1)`, `CheckpointRollback`, `CheckpointDestroy`, interface-to-device-path lookup via properties.
- Dependencies: `dbus`, `sys`; NM manager + DBus properties interfaces.
- Integration role: Operational safety tool for reversible network changes.
- Risks: Uses magic flag `1` (`DESTROY_ALL` comment only); broad exceptions; user input gating can stall automation.
- Study notes: Demonstrates transaction-like rollback primitives in NM.

### `sources/base-system/networkmanager/examples/python/dbus/create-bond.py`
- Purpose: Define and activate a bond master plus Ethernet slave profiles, then monitor activation state.
- Important symbols/config: Bond `options={"mode":"4"}`, master `autoconnect-slaves=1`, slave `master` + `slave-type=bond`, async state watch via `PropertiesChanged`.
- Dependencies: `dbus`, `uuid`, `sys`, `dbus.mainloop.glib`, `gi.repository.GLib`.
- Integration role: End-to-end multi-profile provisioning + runtime activation workflow.
- Risks: Assumes interfaces exist and support bonding; limited state handling; potential race/errors unhandled in add phase.
- Study notes: Useful for composite connection orchestration and signal-driven completion logic.

### `sources/base-system/networkmanager/examples/python/dbus/disconnect-device.py`
- Purpose: Disconnect one device by interface name.
- Important symbols/config: Device lookup through `GetDevices` + `Device.Interface`; connected-state check (`State > 3`) before `Device.Disconnect()`.
- Dependencies: `dbus`, `sys`; NM manager/device/property interfaces.
- Integration role: Simple operational command for link teardown.
- Risks: State threshold is coarse and tied to enum values; throws generic exceptions.
- Study notes: Clear example of device-path resolution pattern from interface name.

### `sources/base-system/networkmanager/examples/python/dbus/get-active-connection-uuids.py`
- Purpose: List active connections with id/uuid/type.
- Important symbols/config: `NetworkManager.ActiveConnections`, each active’s `Connection` path, `Settings.Connection.GetSettings()`.
- Dependencies: `dbus`; NM manager/properties/settings interfaces.
- Integration role: Introspection/reporting utility across runtime and stored settings objects.
- Risks: No handling for transiently disappearing active connections.
- Study notes: Good map of active-object path to settings-object metadata.

### `sources/base-system/networkmanager/examples/python/dbus/is-wwan-default.py`
- Purpose: Determine whether primary/default connection type is WWAN.
- Important symbols/config: DBus daemon `NameHasOwner` check; `PrimaryConnectionType`; WWAN type match list (`gsm`,`cdma`,`bluetooth`).
- Dependencies: `dbus`, `sys`; org.freedesktop.DBus + NM properties.
- Integration role: Connectivity classification helper.
- Risks: Only “shortcut #1” path shown; if property unavailable (`KeyError`) script effectively does nothing further.
- Study notes: Highlights version-dependent property probing strategy.

### `sources/base-system/networkmanager/examples/python/dbus/list-connections.py`
- Purpose: Enumerate saved connections and merge/show secrets per setting type.
- Important symbols/config: `merge_secrets()`, recursive-ish formatter `dict_to_string()`, explicit secret setting probes (`802-11-wireless-security`, `802-1x`, `gsm`, etc.).
- Dependencies: `dbus`; NM Settings + Settings.Connection.
- Integration role: Demonstrates configuration+secrets retrieval workflow.
- Risks: Swallows all exceptions; may print sensitive data; formatter has type-assumption quirks.
- Study notes: Useful for understanding why NM secrets are fetched per setting, not “all at once.”

### `sources/base-system/networkmanager/examples/python/dbus/list-devices.py`
- Purpose: Print basic properties for each NM device.
- Important symbols/config: `devtypes` and `states` lookup tables; `int_to_ip()` conversion of `Ip4Address`; `GetAll(Device)` usage.
- Dependencies: `dbus`, `socket`, `struct`.
- Integration role: Device inventory/status snapshot tool.
- Risks: IPv4-only presentation; enum maps may age as NM adds device types/states.
- Study notes: Good reference for bulk property fetch and human-readable enum rendering.

### `sources/base-system/networkmanager/examples/python/dbus/nm-state.py`
- Purpose: Show overall NM state, per-device activation status, and active connection states.
- Important symbols/config: three enum maps (`device_states`, `connectivity_states`, `nm_state`); `manager.state()`; active connection state + resolved connection name.
- Dependencies: `dbus`; NM manager/properties/settings interfaces.
- Integration role: Consolidated runtime state reporting across NM object model layers.
- Risks: Direct dict indexing may fail on unknown enum values; assumes legacy `state()` method naming remains valid.
- Study notes: Strong example of traversing NM runtime objects to user-readable status.

### `sources/base-system/networkmanager/examples/python/dbus/show-bssids.py`
- Purpose: Print associated AP BSSID(s) and all visible AP BSSIDs from Wi-Fi devices.
- Important symbols/config: Filters devices by `DeviceType==2`; uses `Wireless.GetAccessPoints()` and AP `HwAddress`; checks active AP path.
- Dependencies: `dbus`; NM manager/device wireless/access point interfaces.
- Integration role: RF visibility/geo-assist style inventory script.
- Risks: Does not issue `RequestScan()` despite noting stale scan possibility; dedup by string list only.
- Study notes: Illustrates AP object traversal and associated-vs-visible AP distinction.

### `sources/base-system/networkmanager/examples/python/dbus/update-ip4-method.py`
- Purpose: Update an existing connection’s IPv4 method and optional static addressing.
- Important symbols/config: UUID match loop over `ListConnections`; clears old `addresses`/`address-data`/`gateway`; sets `method` (`auto` or `manual`) and optional `address-data`.
- Dependencies: `dbus`, `sys`; NM Settings.Connection `GetSettings()/Update()`.
- Integration role: In-place mutation example for saved profile settings.
- Risks: Uses `has_key` (Python 2 idiom, breaks on Python 3); weak arg validation for static mode count text vs checks.
- Study notes: Good migration-focused pattern: normalize and rewrite conflicting IPv4 fields before update.

### `sources/base-system/networkmanager/examples/python/dbus/update-secrets.py`
- Purpose: Find connection by id/uuid, prompt for new secrets, and write back via `Update()`.
- Important symbols/config: `find_connection()`, `change_secrets_in_one_setting()` using `GetSecrets(setting_name)` then per-key prompt.
- Dependencies: `dbus`, `sys`; interactive stdin (`raw_input`), NM Settings.Connection API.
- Integration role: Secret rotation workflow sample.
- Risks: Python 2-specific `raw_input`; `print("Current secrets:" + secrets)` type mismatch likely raises and gets swallowed; broad exception suppression hides failures.
- Study notes: Shows full-update semantics: secrets must be merged into full settings before `Update()`.

### `sources/base-system/networkmanager/examples/python/dbus/vpn.py`
- Purpose: Activate a specific preconfigured connection UUID (intended VPN example) if not already active.
- Important symbols/config: `CONNECTION_UUID` constant; helpers for list/find active path; selects first Wi-Fi device; async `ActivateConnection` with reply/error handlers + GLib loop.
- Dependencies: `dbus`, `sys`, `dbus.mainloop.glib`, `gi.repository.GLib`.
- Integration role: Activation flow with asynchronous callback handling.
- Risks: Hardcoded UUID; device selection assumes Wi-Fi; `ActivateConnection` argument pattern appears legacy/nonstandard and may fail against current API bindings.
- Study notes: Valuable for callback-based D-Bus invocation structure despite aging assumptions.

### `sources/base-system/networkmanager/examples/python/dbus/wifi-active-ap.py`
- Purpose: Report SSID/BSSID currently associated on a given Wi-Fi interface.
- Important symbols/config: `GetDeviceByIpIface(ifname)`, `Device.Wireless.ActiveAccessPoint`, AP `Ssid` + `HwAddress`, manual SSID byte-to-char conversion.
- Dependencies: `dbus`, `sys`; NM manager/device wireless/access point properties.
- Integration role: Point lookup utility for interface-to-current-AP mapping.
- Risks: Assumes ASCII SSID; manual decoding may mis-handle UTF-8/nonprintable bytes.
- Study notes: Clean example of moving from interface name to AP identity through NM object paths.

### `sources/base-system/networkmanager/examples/python/dbus/wifi-hotspot.py`
- Purpose: Create/reuse hotspot profile and bring it up/down on specified interface.
- Important symbols/config: Fixed `our_uuid`; AP mode settings (`mode=ap`, `band=bg`, `channel=1`), shared IPv4, WPA-PSK security; activation polling for state `2`.
- Dependencies: `dbus`, `sys`, `time`; NM Settings + NM manager + Device.
- Integration role: Lifecycle management example (provision + activate + deactivate) for local AP mode.
- Risks: Hardcoded SSID/password/channel; polling loop timeout only 10s; `down` uses device-wide disconnect (may impact non-hotspot usage).
- Study notes: Demonstrates idempotent profile creation by UUID and simple activation state polling.


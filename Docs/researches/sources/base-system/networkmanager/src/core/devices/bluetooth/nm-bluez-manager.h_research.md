# Research: sources/base-system/networkmanager/src/core/devices/bluetooth/nm-bluez-manager.h

Source group: `group-003951-c9a9268babdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/meson.build`
- **Purpose:** Builds the Bluetooth device plugin for NetworkManager as a static core (`nm-device-plugin-bluetooth-static`) plus loadable module (`nm-device-plugin-bluetooth`).
- **Important config/symbols:** `enable_bluez5_dun` conditionally includes `nm-bluez5-dun.c`; plugin installed to `nm_plugindir`; export check test `check-local-devices-bluetooth`.
- **Dependencies:** `core_default_dep`, `libnm_core_public_dep`, `libnm_wwan_dep`, `bluez5_dep`, plus plugin glue via `core_plugin_dep`.
- **Integration role:** Registers this plugin in `core_plugins`; provides optional test executable `nm-bt-test` linked against same static logic.
- **Risks:** Feature/behavior differs by build flag (`enable_bluez5_dun`), so runtime DUN support may silently disappear if disabled.
- **Study notes:** Verify compile-time matrix with and without DUN; plugin export test ensures symbol/interface compatibility.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/nm-bluez-common.h`
- **Purpose:** Shared BlueZ constants for D-Bus service names, interfaces, and internal signal names.
- **Important symbols:** `NM_BLUEZ_SERVICE` (`org.bluez`), interface strings (`Adapter1`, `Device1`, `Network1`, `NetworkServer1`), connect modes (`"dun"`, `"nap"`).
- **Dependencies:** Used by both manager and device logic; tied to BlueZ D-Bus API naming.
- **Integration role:** Centralizes protocol literals to avoid mismatches across modules.
- **Risks:** Interface string drift vs BlueZ upstream would break runtime discovery/connect.
- **Study notes:** Keep aligned with BlueZ D-Bus spec revisions.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/nm-bluez-manager.c`
- **Purpose:** Core Bluetooth orchestrator (`NMBluezManager`) implementing device discovery, capability tracking, connection lifecycle (NAP/DUN), and bridge registration for NAP server use.
- **Important symbols/configuration:**  
  - `BzDBusObj`: per-BlueZ object cache with D-Bus properties (`d_*`) and NM-managed state (`x_*`).  
  - `WITH_BLUEZ5_DUN` gates DUN support and capability mask.  
  - Connection tracking tables: `conn_data_heads`/`conn_data_elems` keyed by `(bt_type, bdaddr)` and `NMSettingsConnection`.  
  - Async request structs: `NetworkServerRegisterReqData`, `DeviceConnectReqData`.  
  - Idle reconciliation queue: `process_change_lst_head`, `_process_change_idle_*`.
- **Dependencies:** GLib/GObject, GDBus, NM settings manager, NM manager/device factory, `NMDeviceBt`, optional `nm-bluez5-dun`, BlueZ ObjectManager + `PropertiesChanged`.
- **Integration role:**  
  - Exports `nm_device_factory_create` for plugin loading.  
  - Emits/creates/removes `NMDeviceBt` objects from BlueZ D-Bus state.  
  - Provides `nm_bluez_manager_connect()/disconnect()` used by `NMDeviceBt` activation path.  
  - Exposes network-server vtable for bridge/NAP registration.
- **Risks:**  
  - Complex async + cancellation paths can leak stale state if not fully cleaned.  
  - Startup race intentionally ignores D-Bus change signals until `GetManagedObjects()` completes; mis-order bugs possible around owner flaps.  
  - `dispose()` contains explicit shutdown FIXME about missing stop hook; potential teardown edge cases.  
  - NAP/DUN connected-state inference mixes BlueZ signals and internal context, sensitive to timing.
- **Study notes:** Trace this sequence first: `start()` -> `name_owner_changed()` -> initial `GetManagedObjects` -> `_dbus_process_changes()` -> `_device_process_change()`. Then trace activation: `nm_bluez_manager_connect()` -> `_connect_*_cb` -> `_connect_returned()` -> device state notification.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/nm-bluez-manager.h`
- **Purpose:** Public interface for `NMBluezManager` type and connect/disconnect API.
- **Important symbols:** `NMBluezManagerConnectCb` with `is_completed` flag (supports early DUN path notification), `nm_bluez_manager_connect`, `nm_bluez_manager_disconnect`.
- **Dependencies:** GObject type system, `NMBluetoothCapabilities`, `GCancellable`, `GError`.
- **Integration role:** Bridge between Bluetooth manager internals and `NMDeviceBt` activation logic.
- **Risks:** Callback contract is subtle (`is_completed==FALSE` means early DUN notification), easy to misuse.
- **Study notes:** Keep callback semantics in mind when reading `connect_bz_cb()` in `nm-device-bt.c`.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/nm-bluez5-dun.c`
- **Purpose:** Implements BlueZ5 DUN transport setup using SDP discovery + RFCOMM socket/device creation.
- **Important symbols/configuration:**  
  - `NMBluez5DunContext` holds adapter/remote addresses, RFCOMM fds, tty path, callbacks.  
  - Async steps: `_connect_sdp_session_start` -> SDP callbacks -> `_connect_socket_connect` -> `RFCOMMCREATEDEV` ioctl -> open `/dev/rfcommN`.  
  - Retry behavior: SDP connect retries (`sdp_session_try_count=5`), tty-open retry window (~30s with 100ms polling).
- **Dependencies:** BlueZ/libbluetooth (`sdp_*`, RFCOMM ioctls), GLib main loop/cancellable, NM error domain `NM_BT_ERROR`.
- **Integration role:** Optional DUN backend called by `nm-bluez-manager.c`; returns early/complete connect notifications and hangup signal callbacks.
- **Risks:** Kernel/userspace timing races around RFCOMM device creation and tty readiness; low-level fd/ioctl failures are common failure points.
- **Study notes:** Distinguish “rfcomm path known” callback from “fully connected context” callback; manager relies on this for ModemManager race avoidance.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/nm-bluez5-dun.h`
- **Purpose:** Header for optional DUN API and context accessors.
- **Important symbols:** `NMBluez5DunConnectCb`, `NMBluez5DunNotifyTtyHangupCb`, `nm_bluez5_dun_connect/disconnect`, context getters.
- **Dependencies:** Compiled only under `WITH_BLUEZ5_DUN`.
- **Integration role:** Contract between manager and DUN implementation.
- **Risks:** Conditional compilation can hide symbols, so callers must be fully guarded.
- **Study notes:** Ensure all callsites preserve `#if WITH_BLUEZ5_DUN` symmetry.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/nm-bt-error.c`
- **Purpose:** Defines cached GLib error quark for Bluetooth error domain.
- **Important symbols:** `nm_bt_error_quark()` via `NM_CACHED_QUARK_FCN`.
- **Dependencies:** `nm-bt-error.h`, NM utility macros.
- **Integration role:** Shared error domain for manager/DUN failure reporting.
- **Risks:** Minimal; mostly ABI/API anchor.
- **Study notes:** Useful when mapping `GError` codes back to Bluetooth-specific failures.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/nm-bt-error.h`
- **Purpose:** Declares Bluetooth error enum and quark accessor.
- **Important symbols:** `NMBtError` values like `NM_BT_ERROR_DUN_CONNECT_FAILED`, macro `NM_BT_ERROR`.
- **Dependencies:** GLib `GQuark`.
- **Integration role:** Canonical error typing across Bluetooth modules.
- **Risks:** Enum growth requires compatibility care if serialized/exposed.
- **Study notes:** Check callers for precise code usage vs generic message-only handling.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/nm-device-bt.c`
- **Purpose:** Implements `NMDeviceBt`, the runtime NM device representing a Bluetooth endpoint, including activation, compatibility checks, and DUN/NAP-specific handling.
- **Important symbols/configuration:**  
  - Private state tracks BlueZ manager, modem manager, link/modem watchers, activation stage sub-states (`stage1_bt_state`, `stage1_modem_prepare_state`).  
  - Connection typing helpers: `get_connection_bt_type*()` map settings to `DUN`/`NAP`.  
  - Activation pipeline: `act_stage1_prepare` (BlueZ connect + modem claim for DUN), `act_stage2_config`, `act_stage3_ip_config`.  
  - Deactivation calls `nm_bluez_manager_disconnect`.
- **Dependencies:** `NMBluezManager`, NM core device framework, ModemManager integration (`NMModemManager`, `NMModem`), PPP/modem signals, platform link monitoring.
- **Integration role:** Consumes BlueZ-manager connectivity and exposes a standard NM device lifecycle to upper layers.
- **Risks:**  
  - DUN path depends on external ModemManager timing; includes explicit timeouts and transient failure reasons.  
  - Link-watch workaround for NAP disconnect detection indicates missing upstream event sources; potential false negatives/latency.  
  - Dual capability devices (NAP+DUN) have nuanced autoconnect/availability behavior.
- **Study notes:** Follow `connect_bz_cb()` and `act_stage1_prepare()` together; they form the core state machine handoff between BlueZ and modem phases.

### `sources/base-system/networkmanager/src/core/devices/bluetooth/nm-device-bt.h`
- **Purpose:** Public/internal declarations for `NMDeviceBt`.
- **Important symbols:** constructor `nm_device_bt_new`, capability getter, identity matcher `_nm_device_bt_for_same_device`, notify helpers for removed/name/connected.
- **Dependencies:** base `NMDevice`, `NMBluetoothCapabilities`, forward decls for manager/modem.
- **Integration role:** Interface used by BlueZ manager to create/update device instances and sync status.
- **Risks:** Contains declared `nm_device_bt_modem_added` symbol not shown in provided C file segment; verify implementation location to avoid dead declarations.
- **Study notes:** Treat underscore-prefixed helpers as manager-internal coordination APIs, not generic external API.


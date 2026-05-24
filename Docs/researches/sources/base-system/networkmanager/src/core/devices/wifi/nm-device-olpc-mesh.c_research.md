# Research: sources/base-system/networkmanager/src/core/devices/wifi/nm-device-olpc-mesh.c

Source group: `group-003956-9ba595076c9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/devices/wifi/meson.build`
- **Purpose**: Defines how Wi-Fi device plugin pieces are compiled/linked in NetworkManager core (static objects + shared plugin module), including optional IWD backend sources.
- **Important configuration/symbols**:
  - `enable_iwd` gates inclusion of `nm-device-iwd.c`, `nm-device-iwd-p2p.c`, `nm-iwd-manager.c`.
  - `libnm_device_plugin_wifi_static` bundles core Wi-Fi device logic.
  - `libnm_device_plugin_wifi` is the installable shared module (`nm_plugindir`), linked with linker script args.
  - `core_plugins += libnm_device_plugin_wifi` registers plugin in core build set.
- **Dependencies**: `core_plugin_dep`, linker script variables, test deps (`libNetworkManagerTest_dep`) when `enable_tests`.
- **Integration role**: Build-time composition point that controls whether IWD support is present and ensures both runtime plugin export checks and unit test execution.
- **Risks**:
  - Feature skew if `enable_iwd` differs across builds.
  - Linker script coupling can break module exports if symbol lists drift.
- **Study notes**: Start here to understand feature toggles and which C units are actually compiled in a given build profile.

## FILE: `sources/base-system/networkmanager/src/core/devices/wifi/nm-device-iwd-p2p.c`
- **Purpose**: Implements `NMDeviceIwdP2P`, the Wi-Fi Direct (P2P) device backend over IWD D-Bus.
- **Important symbols/flows**:
  - Core state in `NMDeviceIwdP2PPrivate`: D-Bus proxies, peer list, discovery timers/cancellables, `enabled`, `stage2_ready`, `wfd_registered`.
  - Activation:
    - `act_stage1_prepare()`: validates WFD IEs, registers WFD, ensures compatible peer (may start discovery + postpone).
    - `act_stage2_config()`: obtains peer/WSC proxies, invokes `PushButton`, postpones until callback.
  - Peer lifecycle: `nm_device_iwd_p2p_peer_add_remove()`, `peer_add_remove()`, WFD interface add/remove callbacks.
  - D-Bus API exposed: `StartFind`, `StopFind`, `PeerAdded`, `PeerRemoved`, `Peers` property.
- **Dependencies**: NM device activation framework, `nm_iwd_manager_*`, `nm_wifi_p2p_peer_*`, GLib/GDBus, Wi-Fi P2P settings and WFD IE parsing.
- **Integration role**: Bridges IWD P2P object model into NM device states, availability checks, and user-visible D-Bus objects/signals.
- **Risks**:
  - Async complexity (timeouts, cancellations, state transitions) can produce racey failures.
  - PIN WPS path is TODO/unimplemented (fails currently).
  - Compatibility relies on timely peer/WFD updates from IWD ObjectManager events.
- **Study notes**: Trace `StartFind` → peer arrival → `act_stage1_prepare`/`act_stage2_config` for end-to-end connect behavior.

## FILE: `sources/base-system/networkmanager/src/core/devices/wifi/nm-device-iwd-p2p.h`
- **Purpose**: Public/internal interface for the IWD P2P device type.
- **Important symbols**:
  - Type macros for `NMDeviceIwdP2P`.
  - Alias constants: `NM_DEVICE_IWD_P2P_PEERS`, `NM_DEVICE_IWD_P2P_GROUPS`.
  - Entry points: `nm_device_iwd_p2p_new`, `nm_device_iwd_p2p_remove`, `nm_device_iwd_p2p_peer_add_remove`.
- **Dependencies**: Base `NMDevice`, Wi-Fi P2P device definitions (`nm-device-wifi-p2p.h`), `GDBusObject`.
- **Integration role**: Contract used by IWD manager/device orchestration code to create/remove P2P device and feed peer add/remove events.
- **Risks**: Thin header; most risk is API misuse (e.g., wrong peer object lifecycle expectations).
- **Study notes**: Read with `.c` file; header mostly maps type/API surface.

## FILE: `sources/base-system/networkmanager/src/core/devices/wifi/nm-device-iwd.c`
- **Purpose**: Main IWD-backed Wi-Fi device implementation (`NMDeviceIwd`) for infra/AP/adhoc modes, scanning, activation, secrets, and optional IWD netconfig ingestion.
- **Important symbols/behaviors**:
  - Private state tracks IWD proxies (`Device/Station/AP/AdHoc`), AP list, scan/update timers, autoconnect policy flags (`nm_autoconnect`, `iwd_autoconnect`), assumption machinery, and pending L3 config data.
  - Connection gating:
    - `check_connection_compatible()` enforces UTF-8 SSID, MAC constraints, mode/security combinations, and IWD known-network requirements for 802.1x.
    - `check_connection_available()` requires compatible AP unless hidden/user-request exceptions apply.
  - Activation:
    - `act_stage1_prepare()` selects/creates AP (including fake AP for hidden/AP/adhoc).
    - `act_stage2_config()` dispatches `Network.Connect`, `ConnectHiddenNetwork`, or AP/adhoc mode-switch + start path.
    - `act_stage3_ip_config()` uses IWD netconfig path when enabled.
  - IWD agent/secrets bridge: `nm_device_iwd_agent_query()`, `try_reply_agent_request()`, `wifi_secrets_*`.
  - State sync handlers: `state_changed()`, `scanning_changed()`, `powered_changed()`, network add/remove hooks.
- **Dependencies**: NM core device/activation framework, IWD manager APIs, GDBus, Wi-Fi AP abstractions, settings/secrets subsystems, platform APIs, L3 config builder.
- **Integration role**: Primary runtime adapter between IWD daemon semantics and NM’s generic device/activation model.
- **Risks**:
  - High state-machine complexity with many async callbacks and dual autoconnect authorities (NM vs IWD).
  - Assumed-connection path is subtle; mismatch between IWD and NM states can trigger forced disconnect/fail paths.
  - Netconfig parser is strict; malformed D-Bus payload drops config (`Malformed netconfig DBus structure`).
  - Hidden-network/fake-AP behavior includes compatibility workarounds tied to IWD quirks.
- **Study notes**: Best read by flows:
  1. availability/compat checks,
  2. stage1/stage2 activation,
  3. agent secret exchange,
  4. station `State` transitions and assumption logic.

## FILE: `sources/base-system/networkmanager/src/core/devices/wifi/nm-device-iwd.h`
- **Purpose**: Declares `NMDeviceIwd` type and functions used by manager/backend glue.
- **Important symbols**:
  - Type macros and Wi-Fi property-name aliases (`MODE`, `BITRATE`, `ACCESS_POINTS`, etc.).
  - Public hooks: `nm_device_iwd_set_dbus_object`, `nm_device_iwd_agent_query`, `_nm_device_iwd_request_scan`, `nm_device_iwd_network_add_remove`, `nm_device_iwd_set_netconfig`.
- **Dependencies**: `NMDevice`, Wi-Fi AP/device headers, GDBus invocation/variant types.
- **Integration role**: Defines callable surface for external orchestration (IWD manager feeding object/agent/network/netconfig events into device instance).
- **Risks**: Underscore-prefixed APIs imply internal-only coupling; callers must respect device state assumptions.
- **Study notes**: Use as index for key entry points into the large `.c` state machine.

## FILE: `sources/base-system/networkmanager/src/core/devices/wifi/nm-device-olpc-mesh.c`
- **Purpose**: Implements OLPC mesh device support (`NMDeviceOlpcMesh`) including companion Wi-Fi coordination and mesh channel/SSID setup.
- **Important symbols/flows**:
  - Private state: `companion` Wi-Fi device, `manager`, `stage1_waiting`.
  - `complete_connection()` seeds defaults (`ssid=olpc-mesh`, DHCP anycast `c0:27:c0:27:c0:27`) and generic connection completion.
  - Activation:
    - `act_stage1_prepare()` disconnects companion if active, postpones until companion scan finishes.
    - `act_stage2_config()` sets mesh SSID and channel via platform APIs.
  - Companion tracking via NM manager device add/remove callbacks; compatibility check is matching HW address.
  - State coupling: mesh activation can prohibit companion scans; companion connectivity can force mesh disconnect.
- **Dependencies**: NM manager/device APIs, NM platform mesh ops (`nm_platform_mesh_set_ssid/channel/get_channel`), Wi-Fi companion device hooks.
- **Integration role**: Legacy/specialized device backend coordinating mesh and regular Wi-Fi interfaces sharing hardware.
- **Risks**:
  - Tight coupling to companion device state can cause frequent disconnect/reconnect churn.
  - Assumes correct companion discovery by MAC match; unusual hardware setups may break expectation.
  - Uses synchronous state forcing patterns (`nm_device_state_changed`) noted by FIXME comments.
- **Study notes**: Focus on companion lifecycle (`find_companion`, callbacks) and stage1 wait logic for scan conflict avoidance.

## FILE: `sources/base-system/networkmanager/src/core/devices/wifi/nm-device-olpc-mesh.h`
- **Purpose**: Header for OLPC mesh device type and constructor.
- **Important symbols**:
  - Type macros for `NMDeviceOlpcMesh`.
  - DBus/property keys: `NM_DEVICE_OLPC_MESH_COMPANION`, `NM_DEVICE_OLPC_MESH_ACTIVE_CHANNEL`.
  - Constructor: `nm_device_olpc_mesh_new`.
- **Dependencies**: Base `NMDevice` type system.
- **Integration role**: Minimal API surface for creating/registering OLPC mesh device instances.
- **Risks**: None beyond legacy API stability constraints.
- **Study notes**: Pair with `.c` for behavior; header is straightforward type/property declaration only.


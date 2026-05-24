# Research: sources/base-system/networkmanager/src/core/devices/wifi/nm-device-wifi-p2p.c

Source group: `group-003957-31e078ea4884`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [nm-device-wifi-p2p.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/wifi/nm-device-wifi-p2p.c)
- **Purpose:** Implements `NMDeviceWifiP2P` (`NMDevice` subclass) for Wi‑Fi Direct peer discovery, connect/disconnect flow, and P2P D-Bus surface.
- **Important symbols/config:** `NMDeviceWifiP2PPrivate` (supplicant manager, management/group ifaces, peer list, timers, enabled/waiting flags); activation stages `act_stage1_prepare` / `act_stage2_config` / `act_stage3_ip_config`; D-Bus methods `StartFind`/`StopFind`; signals `PeerAdded`/`PeerRemoved`; property `Peers`.
- **Behavioral flow:** Stage1 waits for target peer (or starts 10s find + timeout), Stage2 sets WFD IEs and calls P2P connect (45s timeout), Stage3 derives IP behavior from group-owner status and possible assigned IPv4 from supplicant.
- **Dependencies:** Strongly coupled to `NMSupplicantInterface`/`NMSupplicantManager`, `NMWifiP2PPeer`, NM device-state machine, and platform Wi-Fi addressing indicators.
- **Integration role:** Receives management iface from regular Wi-Fi device, tracks peer objects as exported D-Bus children, reacts to supplicant group start/finish/state to drive NM activation state transitions.
- **Risks/limitations:** Hardcoded WPS method `"pbc"`; magic timeouts (5/10/45s); only “specific peer” connection model is supported; explicit note that standalone P2P iface is not supported; asynchronous peer/group events can race state changes (mitigated via timeout/source cleanup).
- **Study notes:** Trace `supplicant_iface_group_started_cb -> supplicant_group_iface_is_ready -> check_group_iface_ready`; review `update_disconnect_on_connection_peer_missing()` for failure behavior during IP_CONFIG/ACTIVATED window.

### [nm-device-wifi-p2p.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/wifi/nm-device-wifi-p2p.h)
- **Purpose:** Public type/interface declaration for the Wi‑Fi P2P device class.
- **Important symbols:** GObject type macros, property keys `NM_DEVICE_WIFI_P2P_PEERS`/`NM_DEVICE_WIFI_P2P_GROUPS`, ctor `nm_device_wifi_p2p_new()`, management iface getter/setter, and removal API `nm_device_wifi_p2p_remove()`.
- **Integration role:** Defines the minimal API used by `nm-device-wifi.c` to create/destroy P2P child devices and attach/detach supplicant management iface.
- **Risk note:** Header exposes `GROUPS` macro but this source set only shows active use of `PEERS`; verify cross-file usage to avoid dead API surface.

### [nm-device-wifi.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/wifi/nm-device-wifi.c)
- **Purpose:** Main Wi‑Fi device implementation: supplicant lifecycle, AP cache/listing, scan scheduling, activation pipeline, secrets/WPS handling, roaming updates, and optional P2P child-device orchestration.
- **Important symbols/config:** `NMDeviceWifiPrivate` (AP index/list, scan state/timers/cancellable, supplicant handles, auth timeouts, capabilities, `p2p_device`); scan constants (`SCAN_INTERVAL_*`, rate limits, hidden-SSID tracking limits, random-scan-MAC expiry); activation stages (`act_stage1_prepare`, `act_stage2_config`, `act_stage3_ip_config`).
- **Scan subsystem highlights:** Explicit + periodic scan policy gates (`_scan_notify_allowed`), request throttling (`_scan_kickoff`), hidden-profile SSID probing (caps and recency), and privacy warning for active hidden scans.
- **Dependencies:** Supplicant manager/interface/config APIs, NM settings store/connection metadata, platform Wi‑Fi controls (mode/powersave/WoWLAN/station stats), AP model (`NMWifiAP`), and P2P device module.
- **Integration role:** Core `NMDevice` Wi‑Fi backend; emits `p2p-device-created`; passes supplicant iface into P2P device when P2P capability appears; coordinates D-Bus scan requests with auth permission `NM_AUTH_PERMISSION_WIFI_SCAN`.
- **Risks/complexity points:** Dense async state machine with many timers and callbacks (scan, association, link loss, WPS, reacquire); race-sensitive AP/current-BSS transitions; retry logic branches for secret renewal can be hard to reason about; supplicant reacquire gives up after repeated failures.
- **Study notes:** Map control paths around `supplicant_iface_state()`, `_scan_kickoff()`, and `handle_auth_or_fail()` first; then inspect `recheck_p2p_availability()` to understand child P2P device lifecycle boundaries.

### [nm-device-wifi.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/wifi/nm-device-wifi.h)
- **Purpose:** Public declaration for the Wi‑Fi device class APIs and exported property/signal names.
- **Important symbols:** Property keys (`mode`, `bitrate`, `access-points`, `active-access-point`, `wireless-capabilities`, `scanning`, `last-scan`), signal key `p2p-device-created`, constructor, scan request entrypoint, AP list accessor, scan-state/query helpers.
- **Integration role:** Defines interfaces consumed by other core components (manager/settings/tests) and ties D-Bus-visible properties/signals to class implementation.
- **Risk note:** `_nm_*` prefixed APIs indicate internal coupling; caller misuse can bypass higher-level policy if used outside intended core paths.


# Folder Research: sources/base-system/bluez/doc

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 118
- Recursive files: 152
- Direct child folders: 1

## Direct Child Folders

- `sources/base-system/bluez/doc/qualification`

## Direct File Signals

### `sources/base-system/bluez/doc/assigned-numbers.rst`

- Status: `OK`
- - Purpose: Defines the pre-allocated RFCOMM channel map (1-31) for common classic Bluetooth profiles to avoid channel conflicts.
- - Important symbols/config: Single `csv-table` mapping profile names (e.g., DUN, SPP, HFP HF/AG, PBAP, MAP) to numeric channel IDs.

### `sources/base-system/bluez/doc/bdaddr.rst`

- Status: `OK`
- - Purpose: Man page for `bdaddr(1)`, a vendor-specific tool to query or set local Bluetooth controller BD_ADDR.
- - Important symbols/config: CLI forms `-i <dev>`, `-r`, `-t`; optional `new_bdaddr`; optional OUI owner lookup via `/usr/share/misc/oui.txt`.

### `sources/base-system/bluez/doc/bluetooth-meshd.rst.in`

- Status: `OK`
- - Purpose: Man page template for `bluetooth-meshd(8)`, the BlueZ Bluetooth Mesh daemon.
- - Important symbols/config: Options `--io` (auto/generic/unit), `--config`, `--storage`, `--nodetach`, `--debug`, `--dbus-debug`; template paths `@CONFIGDIR@` and `@MESH_STORAGEDIR@`.

### `sources/base-system/bluez/doc/bluetoothctl-admin.rst`

- Status: `OK`
- - Purpose: Documents `bluetoothctl` admin submenu for service allow-list policy control.
- - Important symbols/config: `allow [clear/uuid...]`; maps to `org.bluez.AdminPolicySet(5)` `ServiceAllowList`; references `AdminPolicyStatus`.

### `sources/base-system/bluez/doc/bluetoothctl-advertise.rst`

- Status: `OK`
- - Purpose: Comprehensive command reference for `bluetoothctl` advertising submenu (LE advertising + scan response configuration).
- - Important symbols/config: Commands include `uuids`, `solicit`, `service`, `manufacturer`, `data`, `sr-*` variants, `discoverable`, `discoverable-timeout`, `tx-power`, `name`, `appearance`, `duration`, `timeout`, `se...

### `sources/base-system/bluez/doc/bluetoothctl-assistant.rst`

- Status: `OK`
- - Purpose: Documents BAP Broadcast Assistant operations in `bluetoothctl`.
- - Important symbols/config: `list`, `show`, `push`; `push` collects metadata LTV input and optional broadcast code handling (auto vs explicit value).

### `sources/base-system/bluez/doc/bluetoothctl-bredr.rst`

- Status: `OK`
- - Purpose: Documents BR/EDR bearer management submenu in `bluetoothctl`.
- - Important symbols/config: `list`, `show`, `connect`, `disconnect` for classic bearer link control.

### `sources/base-system/bluez/doc/bluetoothctl-endpoint.rst`

- Status: `OK`
- - Purpose: Endpoint submenu reference for media endpoint registration, configuration, and LE Audio preset management.
- - Important symbols/config: `list`, `show`, `register`, `unregister`, `config`, `presets`; extensive LC3/BAP examples (unicast/broadcast, QoS fields, custom preset prompts).

### `sources/base-system/bluez/doc/bluetoothctl-gatt.rst`

- Status: `OK`
- - Purpose: Full GATT submenu reference for browsing, selecting, reading/writing, notifying, and local GATT database construction.
- - Important symbols/config: High-value commands: `list-attributes`, `select-attribute`, `read`, `write`, `notify`, fd flows (`acquire-*` / `release-*`), plus application/service/characteristic/descriptor register/unre...

### `sources/base-system/bluez/doc/bluetoothctl-hci.rst`

- Status: `OK`
- - Purpose: Documents direct HCI submenu commands in `bluetoothctl` for raw controller interaction.
- - Important symbols/config: `open`, `cmd`, `send`, `register`, `unregister`, `close`; explicit note that this bypasses BlueZ D-Bus API via HCI socket.

### `sources/base-system/bluez/doc/bluetoothctl-le.rst`

- Status: `OK`
- - Purpose: LE bearer management submenu documentation.
- - Important symbols/config: `list`, `show`, `connect`, `disconnect`; explicitly documents scan report requirement before LE connect.

### `sources/base-system/bluez/doc/bluetoothctl-mgmt.rst`

- Status: `OK`
- - Purpose: Large command reference for the mgmt submenu that talks directly to kernel Bluetooth Management API.
- - Important symbols/config: Covers controller state toggles, discovery/pairing/security, OOB, key loading, UUID/class, advertising instances (legacy/extended), PHY/appearance, experimental features, sysconfig, device...

### `sources/base-system/bluez/doc/bluetoothctl-monitor.rst`

- Status: `OK`
- - Purpose: Advertisement monitor submenu reference for pattern/RSSI-based monitoring.
- - Important symbols/config: RSSI thresholds/timeouts/sampling; `add-or-pattern`, `get-pattern`, `remove-pattern`, `get-supported-info`, `print-usage`.

### `sources/base-system/bluez/doc/bluetoothctl-player.rst`

- Status: `OK`
- - Purpose: Media player submenu documentation for transport-independent playback and browse control.
- - Important symbols/config: Playback controls (`play/pause/stop/next/previous`), transport controls (`fast-forward/rewind`), mode toggles (`repeat/shuffle/scan/equalizer`), browsing (`change-folder`, `list-items`, `se...

### `sources/base-system/bluez/doc/bluetoothctl-scan.rst`

- Status: `OK`
- - Purpose: Scan submenu reference for discovery filter management.
- - Important symbols/config: Filters for `uuids`, `rssi`, `pathloss`, `transport`, `duplicate-data`, `discoverable`, `pattern`, `auto-connect`, plus `clear`.

### `sources/base-system/bluez/doc/bluetoothctl-telephony.rst`

- Status: `OK`
- - Purpose: Telephony submenu reference for HFP-like call control in `bluetoothctl`.
- - Important symbols/config: `list`, `show`, `select`, `dial`, `hangup-all`, `list-calls`, `show-call`, `answer`, `hangup`.

### `sources/base-system/bluez/doc/bluetoothctl-transport.rst`

- Status: `OK`
- - Purpose: Media transport submenu docs for acquiring/releasing stream transports and moving broadcast sink transports through select/unselect states.
- - Important symbols/config: `list`, `show`, `acquire`, `select`, `unselect`, `release`, `send`, `receive`, `volume`, `metadata`.

### `sources/base-system/bluez/doc/bluetoothctl.rst`

- Status: `OK`
- - Purpose: Top-level manual for `bluetoothctl(1)` interactive shell and common adapter/device operations.
- - Important symbols/config: Global flags (`-a`, `-e`, `-m`, `-t`) and core commands (`list/show/select/devices/power/scan/pair/agent/connect/disconnect/info/bearer`), plus pointers to all submenus.

### `sources/base-system/bluez/doc/bluetoothd.rst.in`

- Status: `OK`
- - Purpose: Man page template for `bluetoothd(8)`, the core BlueZ daemon.
- - Important symbols/config: Runtime flags include `--nodetach`, `--configfile`, `--debug`, `--plugin`, `--noplugin`, `--compat`, `--experimental`, `--testing`, `--kernel`.

### `sources/base-system/bluez/doc/btattach.rst`

- Status: `OK`
- - Purpose: Man page for attaching serial UART-based Bluetooth controllers to BlueZ stack.
- - Important symbols/config: Controller attach modes (`--bredr`, `--amp`), protocol selection (`h4`, `bcsp`, `3wire`, `h4ds`, `ll`, `ath3k`, `intel`, `bcm`, `qca`), baud rate, flow control.

### `sources/base-system/bluez/doc/btmgmt.rst`

- Status: `OK`
- - Purpose: Man page for `btmgmt`, the interactive kernel management socket tool.
- - Important symbols/config: Options include index selection, monitor mode, timeout, init script; commands delegated to `bluetoothctl-mgmt(1)` and monitor command set.

### `sources/base-system/bluez/doc/btmon-a2dp.rst`

- Status: `OK`
- - Purpose: Deep protocol walkthrough of A2DP/AVDTP/AVRCP flows as decoded by `btmon`.
- - Important symbols/config: Covers SEP discovery, codec capability negotiation (SBC/AAC/vendor codecs), Set Configuration/Open/Start/Suspend/Close/Abort, delay reporting, AVRCP control/metadata/notifications.

### `sources/base-system/bluez/doc/btmon-advertising.rst`

- Status: `OK`
- - Purpose: Explains how btmon decodes LE advertising/scanning and periodic advertising payloads.
- - Important symbols/config: AD type decoding table, extended advertising setup command sequence, LE Audio periodic advertising/Base announcement examples, grep automation snippets.

### `sources/base-system/bluez/doc/btmon-classic-audio.rst`

- Status: `OK`
- - Purpose: Top-level classic audio overview and include-point for A2DP and HFP protocol flow docs.
- - Important symbols/config: Contains conceptual split: A2DP over L2CAP/AVDTP for media, HFP over SCO/eSCO for voice; includes `btmon-a2dp.rst` and `btmon-hfp.rst`.

### `sources/base-system/bluez/doc/btmon-connections.rst`

- Status: `OK`
- - Purpose: Connection-handle and HCI disconnect/error interpretation guide for btmon traces.
- - Important symbols/config: Handle type mapping (ACL/LE/CIS/BIS/SCO), buffer tracking indicator `[used/total]`, curated disconnect reason table with diagnostics.

### `sources/base-system/bluez/doc/btmon-cs.rst`

- Status: `OK`
- - Purpose: Extensive channel sounding (CS) and RAS/RAP protocol flow guide for btmon, from HCI capability/config/procedure to GATT data transfer.
- - Important symbols/config: HCI CS command/event lifecycle (`Read*Capabilities`, `Security Enable`, `Create/Remove Config`, `Set Procedure Params`, `Procedure Enable`, result/continue events), step modes 0-3 semantics...

### `sources/base-system/bluez/doc/btmon-gatt.rst`

- Status: `OK`
- - Purpose: Teaches reconstruction of remote GATT databases from ATT traces in btmon output.
- - Important symbols/config: Six-phase discovery model (primary/secondary/include/characteristic/descriptor/read), request/response examples, property bitmask interpretation, bidirectional client/server trace interpret...

### `sources/base-system/bluez/doc/btmon-hci-init.rst`

- Status: `OK`
- Explains how Linux initializes Bluetooth controllers during power-on, as observed in btmon traces. It maps trace traffic to kernel sync init stages (`hci_power_on_sync` -> `hci_dev_open_sync` -> `hci_init_sync`) so st...
- - Stage model: Stage 0 (unconfigured-only), Stages 1-4 (full init), post-init (`hci_powered_update_sync`).

### `sources/base-system/bluez/doc/btmon-hfp.rst`

- Status: `OK`
- Documents Hands-Free Profile (HFP) traffic interpretation in btmon across SDP discovery, RFCOMM setup, AT command exchange, and SCO/eSCO audio establishment.
- - UUIDs and profile IDs: HF `0x111e`, AG `0x111f`.

### `sources/base-system/bluez/doc/btmon-l2cap.rst`

- Status: `OK`
- Describes how btmon tracks L2CAP channels across fixed CIDs, BR/EDR dynamic channels, and LE credit-based channels, with emphasis on protocol multiplexing and throughput interpretation.
- - Fixed CIDs: signaling (BR/EDR `0x0001`, LE `0x0005`), ATT `0x0004`, SMP `0x0006/0x0007`.

### `sources/base-system/bluez/doc/btmon-le-audio.rst`

- Status: `OK`
- Provides a full LE Audio trace interpretation guide in btmon, spanning PACS/ASCS ATT control, CIS setup, ISO data path activation, BIG broadcast flows, and PAST-assisted synchronization.
- - PACS capabilities: LC3, sampling frequency, frame duration, frame length, channel allocation.

### `sources/base-system/bluez/doc/btmon-mgmt.rst`

- Status: `OK`
- Explains BlueZ MGMT command/event flows visible in btmon, covering daemon handshake, adapter setup, discovery, pairing, connection lifecycle, advertising control, and status-code troubleshooting.
- - MGMT channel marker `@` and socket identifier (`{0xNNNN}`).

### `sources/base-system/bluez/doc/btmon-smp.rst`

- Status: `OK`
- Documents SMP pairing analysis in btmon, including phase breakdown, Secure Connections vs Legacy flows, key distribution, failure reasons, and reconnect expectations.
- - SMP phases:

### `sources/base-system/bluez/doc/btmon.rst`

- Status: `OK`
- Primary btmon manual and analysis guide: CLI options, output grammar (`<`, `>`, `@`, `=`), timestamp modes, frame metadata, analyze mode, protocol error references, and automated trace analysis workflows.
- - Capture/read/write/analyze options: `-w`, `-r`, `-a`.

### `sources/base-system/bluez/doc/btsnoop-protocol.rst`

- Status: `OK`
- Specifies BTSnoop/Monitor recording and transport formats consumed by btmon, including opcode taxonomy, TTY framing, and extensible header fields.
- - Opcode table (`BTSNOOP_OPCODE_*`) covering controller lifecycle, HCI packet directions/types, control channel packets, ISO TX/RX, diagnostics, and logging.

### `sources/base-system/bluez/doc/ci.config`

- Status: `OK`
- Kernel `.config` fragment used for Bluetooth build/testing environments (CI-oriented), enabling broad protocol and transport coverage plus debug features.
- - Core stack: `CONFIG_BT`, `CONFIG_BT_BREDR`, `CONFIG_BT_LE`, `CONFIG_BT_FEATURE_DEBUG`.

### `sources/base-system/bluez/doc/ciptool.rst`

- Status: `OK`
- Manual for `ciptool`, a legacy utility for Bluetooth Common ISDN Access Profile (CIP) management and testing.
- - Key commands: `show`, `search`, `connect`, `release`, `loopback`.

### `sources/base-system/bluez/doc/coding-assistants.rst`

- Status: `OK`
- Policy note for AI-assisted BlueZ contributions: process adherence, licensing responsibility, and attribution format.
- - Required process references: `doc/coding-style.rst`, `doc/maintainer-guidelines.rst`.

### `sources/base-system/bluez/doc/coding-style.rst`

- Status: `OK`
- Defines BlueZ-specific coding style on top of Linux kernel style, including mandatory (`M*`) and optional (`O*`) conventions.
- - Kernel-style baseline + `checkpatch.pl --no-tree` usage.

### `sources/base-system/bluez/doc/errors.txt`

- Status: `OK`
- Maps context-specific D-Bus-facing connection failures to errno values for BR/EDR and LE workflows to improve client metrics and recovery logic.
- - BR/EDR and LE error families: already connected, timeout, refused, busy, not powered, not supported, memory/resource limits, protocol errors, unknown.

### `sources/base-system/bluez/doc/hci-protocol.rst`

- Status: `OK`
- Describes Linux Bluetooth HCI socket programming model: address struct, channels, and key socket options.
- - Socket creation: `socket(PF_BLUETOOTH, SOCK_RAW, BTPROTO_HCI)`.

### `sources/base-system/bluez/doc/hciattach.rst`

- Status: `OK`
- Manual for attaching UART-based Bluetooth controllers to the kernel HCI stack.
- - Invocation pattern: `hciattach [opts] <tty> <type|id> [speed] [flow] [sleep] [bdaddr]`.

### `sources/base-system/bluez/doc/hciconfig.rst`

- Status: `OK`
- Legacy command reference for configuring local HCI adapters and link-level settings.
- - Device lifecycle commands: `up`, `down`, `reset`, `rstat`.

### `sources/base-system/bluez/doc/hcitool.rst`

- Status: `OK`
- Manual for `hcitool`, a broad legacy utility for connection management, inquiry, low-level HCI command injection, and LE operations.
- - Discovery/info commands: `dev`, `inq`, `scan`, `name`, `info`.

### `sources/base-system/bluez/doc/hid2hci.rst`

- Status: `OK`
- Documents `hid2hci`, a vendor-method utility for switching compatible Bluetooth USB devices between HID and HCI modes.
- - Mode toggle: `--mode=hid|hci`.

### `sources/base-system/bluez/doc/intel-variants.txt`

- Status: `OK`
- Inventory of Intel Bluetooth hardware variants, USB IDs, boot/ROM classes, quirks, and associated linux-firmware file names with sampled tested firmware revisions.
- - Variant families: WP/StP/SdP/SfP/WsP/JfP/ThP/QsR/HrP/CcP/TyP/GfP.

### `sources/base-system/bluez/doc/iso-protocol.rst`

- Status: `OK`
- API reference for Linux Bluetooth ISO sockets (`BTPROTO_ISO`) supporting LE Audio unicast (CIG/CIS) and broadcast (BIG/BIS) transport.
- - Socket type: `SOCK_SEQPACKET` with `struct sockaddr_iso` and optional broadcast extension (`sockaddr_iso_bc`).

### `sources/base-system/bluez/doc/isotest.rst`

- Status: `OK`
- Manual for `isotest`, a BlueZ test utility for CIS/BIS send/receive/dump/reconnect workflows and QoS parameter experimentation.
- - Modes: dump/receive/send/silent plus reconnect/multiple-connect options.

### `sources/base-system/bluez/doc/l2cap-protocol.rst`

- Status: `OK`
- Comprehensive Linux L2CAP socket API reference with address schema, Bluetooth-specific socket options, and timestamp/ioctl capabilities.
- - Socket API: `socket(PF_BLUETOOTH, SOCK_SEQPACKET, BTPROTO_L2CAP)`.

### `sources/base-system/bluez/doc/l2ping.rst`

- Status: `OK`
- Manual for `l2ping`, an L2CAP echo diagnostic tool for reachability and payload verification.
- - Core controls: interface selection (`-i`), packet size (`-s`), count (`-c`), timeout (`-t`), delay (`-d`).

### `sources/base-system/bluez/doc/maintainer-guidelines.rst`

- Status: `OK`
- Defines maintainer operational rules for BlueZ repositories: history hygiene, commit message quality, coding style enforcement, file-introduction checks, and mailing-list synchronization.
- - Rule 1: strict linear history (`NO merges`, `NO branches`, `NO tags`) on primary trees.

### `sources/base-system/bluez/doc/mesh-api.txt`

- Status: `OK`
- Defines BlueZ D-Bus Mesh API surface for provisioning, node attachment, message transport, key management, model configuration, and agent/provisioner callbacks.
- - Service/object roots:

### `sources/base-system/bluez/doc/mgmt-protocol.rst`

- Status: `OK`
- Defines the Linux Bluetooth Management (`mgmt`) control-plane protocol used over HCI control sockets (`HCI_CHANNEL_CONTROL`) between user space and kernel.
- - Socket setup requires raw HCI socket bound to `HCI_DEV_NONE` + `HCI_CHANNEL_CONTROL`.

### `sources/base-system/bluez/doc/org.bluez.Adapter.rst`

- Status: `OK`
- Documents `org.bluez.Adapter1`, the primary per-controller D-Bus API for discovery, adapter mode control, and local adapter metadata.
- - Methods: `StartDiscovery`, `StopDiscovery`, `RemoveDevice`, `SetDiscoveryFilter`, `GetDiscoveryFilters`, experimental `ConnectDevice`.

### `sources/base-system/bluez/doc/org.bluez.AdminPolicySet.rst`

- Status: `OK`
- Defines admin policy write API (`org.bluez.AdminPolicySet1`) for persistent, system-wide bluetoothd policy.
- - Method: `SetServiceAllowList(array{string} UUIDs)`.

### `sources/base-system/bluez/doc/org.bluez.AdminPolicyStatus.rst`

- Status: `OK`
- Documents read-only admin policy status interface (`org.bluez.AdminPolicyStatus1`) on adapter and device objects.
- - Adapter property: `ServiceAllowList`.

### `sources/base-system/bluez/doc/org.bluez.AdvertisementMonitor.rst`

- Status: `OK`
- Defines per-monitor object API (`org.bluez.AdvertisementMonitor1`) for passive advertisement matching jobs.
- - Lifecycle/match callbacks: `Activate`, `Release`, `DeviceFound(device)`, `DeviceLost(device)`.

### `sources/base-system/bluez/doc/org.bluez.AdvertisementMonitorManager.rst`

- Status: `OK`
- Documents manager API (`org.bluez.AdvertisementMonitorManager1`) for registering/unregistering monitor hierarchies.
- - Methods: `RegisterMonitor(application)`, `UnregisterMonitor(application)`.

### `sources/base-system/bluez/doc/org.bluez.Agent.rst`

- Status: `OK`
- Defines `org.bluez.Agent1` callback contract for user interaction during pairing/auth flows.
- - Core callbacks: `RequestPinCode`, `DisplayPinCode`, `RequestPasskey`, `DisplayPasskey`, `RequestConfirmation`, `RequestAuthorization`, `AuthorizeService`, `Cancel`, `Release`.

### `sources/base-system/bluez/doc/org.bluez.AgentManager.rst`

- Status: `OK`
- Documents `org.bluez.AgentManager1` for registering pairing agents and selecting default agent.
- - Methods: `RegisterAgent(agent, capability)`, `UnregisterAgent(agent)`, `RequestDefaultAgent(agent)`.

### `sources/base-system/bluez/doc/org.bluez.Battery.rst`

- Status: `OK`
- Defines `org.bluez.Battery1` device battery reporting interface.
- - Properties: `Percentage` (byte), optional `Source` string.

### `sources/base-system/bluez/doc/org.bluez.BatteryProvider.rst`

- Status: `OK`
- Defines application-provided battery objects via `org.bluez.BatteryProvider1`.
- - Must expose same battery properties as `Battery1` plus mandatory `Device` object path.

### `sources/base-system/bluez/doc/org.bluez.BatteryProviderManager.rst`

- Status: `OK`
- Documents manager API (`org.bluez.BatteryProviderManager1`) for external battery provider registration.
- - Methods: `RegisterBatteryProvider(provider)`, `UnregisterBatteryProvider(provider)`.

### `sources/base-system/bluez/doc/org.bluez.Bearer.BREDR.rst`

- Status: `OK`
- Defines experimental bearer-specific BR/EDR connection control via `org.bluez.Bearer.BREDR1`.
- - Methods: `Connect()`, `Disconnect()`.

### `sources/base-system/bluez/doc/org.bluez.Bearer.LE.rst`

- Status: `OK`
- Defines experimental LE-bearer specific control interface `org.bluez.Bearer.LE1`.
- - Methods: `Connect()`, `Disconnect()`.

### `sources/base-system/bluez/doc/org.bluez.Call.rst`

- Status: `OK`
- Documents experimental telephony call object API `org.bluez.Call1` for HFP call state control and metadata.
- - Methods: `Answer()`, `Hangup()` with state-sensitive validity.

### `sources/base-system/bluez/doc/org.bluez.Device.rst`

- Status: `OK`
- Defines `org.bluez.Device1`, the core remote-device object API for connectivity, pairing, profile control, and runtime metadata.
- - Methods: `Connect`, `Disconnect`, `ConnectProfile`, `DisconnectProfile`, `Pair`, `CancelPairing`, experimental `GetServiceRecords`.

### `sources/base-system/bluez/doc/org.bluez.DeviceSet.rst`

- Status: `OK`
- Defines experimental grouped-device API `org.bluez.DeviceSet1` for coordinated connect/disconnect of set members.
- - Methods: `Connect()`, `Disconnect()` over member device list in sequence.

### `sources/base-system/bluez/doc/org.bluez.GattCharacteristic.rst`

- Status: `OK`
- Specifies `org.bluez.GattCharacteristic1` for both remote-client and local-server characteristic attributes.
- - Methods: `ReadValue`, `WriteValue`, optional `AcquireWrite`, `AcquireNotify`, `StartNotify`, `StopNotify`, optional server `Confirm`.

### `sources/base-system/bluez/doc/org.bluez.GattDescriptor.rst`

- Status: `OK`
- Defines `org.bluez.GattDescriptor1` for remote and local descriptor attributes.
- - Methods: `ReadValue(flags)`, `WriteValue(value, flags)`.

### `sources/base-system/bluez/doc/org.bluez.GattManager.rst`

- Status: `OK`
- Documents `org.bluez.GattManager1` used by external apps to register local GATT services and client profiles.
- - Methods: `RegisterApplication(application, options)`, `UnregisterApplication(application)`.

### `sources/base-system/bluez/doc/org.bluez.GattProfile.rst`

- Status: `OK`
- Defines `org.bluez.GattProfile1` local profile object for client-side auto-connect profile declaration.
- - Method: `Release()` cleanup callback.

### `sources/base-system/bluez/doc/org.bluez.GattService.rst`

- Status: `OK`
- Defines `org.bluez.GattService1` for both remote (client-view) and local (server-exported) GATT services.
- - Properties: `UUID`, `Primary`, optional `Device`, optional `Includes`, `Handle` (role-dependent mutability).

### `sources/base-system/bluez/doc/org.bluez.Input.rst`

- Status: `OK`
- Documents `org.bluez.Input1` HID-related reconnect behavior metadata.
- - Property: `ReconnectMode` with enum `none|host|device|any` derived from HID profile SDP attributes.

### `sources/base-system/bluez/doc/org.bluez.LEAdvertisement.rst`

- Status: `OK`
- Defines advertisement object schema `org.bluez.LEAdvertisement1` used by clients to describe LE advertising and scan-response payloads.
- - Lifecycle method: `Release()`.

### `sources/base-system/bluez/doc/org.bluez.LEAdvertisingManager.rst`

- Status: `OK`
- Documents `org.bluez.LEAdvertisingManager1` for registration and capability discovery of LE advertising instances.
- - Methods: `RegisterAdvertisement(advertisement, options)`, `UnregisterAdvertisement(advertisement)`.

### `sources/base-system/bluez/doc/org.bluez.Media.rst`

- Status: `OK`
- Defines `org.bluez.Media1` for registering media endpoints, players, and object-manager applications.
- - Methods: `RegisterEndpoint`, `UnregisterEndpoint`, `RegisterPlayer`, `UnregisterPlayer`, `RegisterApplication`, `UnregisterApplication`.

### `sources/base-system/bluez/doc/org.bluez.MediaAssistant.rst`

- Status: `OK`
- Documents `org.bluez.MediaAssistant1` experimental interface for pushing broadcast stream metadata/QoS to peers (ISO contexts).
- - Method: `Push(dict properties)`; optional target `Device` for local-state ISO push.

### `sources/base-system/bluez/doc/org.bluez.MediaControl.rst`

- Status: `OK`
- Defines legacy `org.bluez.MediaControl1` device media transport control surface.
- - Methods are all marked deprecated: `Play`, `Pause`, `Stop`, `Next`, `Previous`, `VolumeUp`, `VolumeDown`, `FastForward`, `Rewind`.

### `sources/base-system/bluez/doc/org.bluez.MediaEndpoint.rst`

- Status: `OK`
- Defines the `org.bluez.MediaEndpoint1` D-Bus contract for codec endpoint implementations used by BlueZ media transport setup (A2DP and LE Audio/BAP flows).
- - Methods: `SetConfiguration`, `SelectConfiguration`, `SelectProperties`, `ClearConfiguration`, `Reconfigure`, `Release`.

- ... 38 more direct files omitted from this compact folder note.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

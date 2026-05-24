# Folder Research: sources/base-system/bluez/test

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 41
- Recursive files: 41
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/test/agent.py`

- Status: `OK`
- Implements a Bluetooth Mesh provisioning agent (`org.bluez.mesh.ProvisionAgent1`) used by mesh test apps to satisfy OOB/authentication callbacks during join/provision flows.
- - `AGENT_IFACE`, `AGENT_PATH`: exported D-Bus interface and object path.

### `sources/base-system/bluez/test/bluezutils.py`

- Status: `OK`
- Shared helper module that locates BlueZ adapter/device objects from ObjectManager data.
- - Constants: `SERVICE_NAME`, `ADAPTER_INTERFACE`, `DEVICE_INTERFACE`.

### `sources/base-system/bluez/test/dbusdef.py`

- Status: `OK`
- Minimal scratch/test script for quick D-Bus object access and adapter lookup validation.
- - Creates `dummy` Introspectable interface for `org.bluez` root object.

### `sources/base-system/bluez/test/example-adv-monitor`

- Status: `OK`
- Demonstrates dynamic registration/removal of LE advertisement monitors via `org.bluez.AdvertisementMonitorManager1`.
- - `AdvMonitor` exposes `org.bluez.AdvertisementMonitor1` properties and callbacks (`Activate`, `Release`, `DeviceFound`, `DeviceLost`).

### `sources/base-system/bluez/test/example-advertisement`

- Status: `OK`
- Reference LE advertiser implementation registering a `org.bluez.LEAdvertisement1` object and optional timed shutdown.
- - `Advertisement` base object supports Service UUIDs, ManufacturerData, ServiceData, LocalName, Includes, custom Data.

### `sources/base-system/bluez/test/example-battery-provider`

- Status: `OK`
- Simulates a battery provider app implementing `org.bluez.BatteryProvider1` devices under `BatteryProviderManager1`.
- - `Application` exports ObjectManager with `InterfacesAdded/Removed` signals.

### `sources/base-system/bluez/test/example-endpoint`

- Status: `OK`
- Media endpoint application example using `org.bluez.MediaEndpoint1` through `Media1.RegisterApplication()`.
- - Declares A2DP source/sink UUIDs and SBC/MP3 codec capability/configuration payloads.

### `sources/base-system/bluez/test/example-gatt-client`

- Status: `OK`
- Simple GATT client that locates Heart Rate service/characteristics and subscribes to HR measurement notifications.
- - UUID constants for HR service, measurement, body sensor location, control point.

### `sources/base-system/bluez/test/example-gatt-server`

- Status: `OK`
- Comprehensive fake GATT server app implementing multiple services, characteristics, and descriptors for API exercise.
- - Core abstractions: `Application`, `Service`, `Characteristic`, `Descriptor`.

### `sources/base-system/bluez/test/example-player`

- Status: `OK`
- Media player test application exposing MPRIS-style player interface via BlueZ media registration.
- - `Player` object implements `GetAll`, `Set`, and `PropertiesChanged` signal.

### `sources/base-system/bluez/test/exchange-business-cards`

- Status: `OK`
- Tiny OBEX Object Push example for exchanging vCards with a peer.
- - Creates OBEX session with target `OPP` via `org.bluez.obex.Client`.

### `sources/base-system/bluez/test/ftp-client`

- Status: `OK`
- **Purpose**
- Command-line OBEX FTP client covering directory traversal/listing and file get/put/move/copy/delete operations.

### `sources/base-system/bluez/test/get-managed-objects`

- Status: `OK`
- **Purpose**
- Dumps the full BlueZ object tree and interface/property map from `ObjectManager.GetManagedObjects()`.

### `sources/base-system/bluez/test/get-obex-capabilities`

- Status: `OK`
- **Purpose**
- Simple OBEX session utility to fetch peer capabilities string via `Session.GetCapabilities()`.

### `sources/base-system/bluez/test/list-devices`

- Status: `OK`
- **Purpose**
- Enumerates adapters and their child `Device1` objects with formatted key properties and UUID simplification.

### `sources/base-system/bluez/test/list-folders`

- Status: `OK`
- **Purpose**
- Lists remote OBEX FTP directory entries, optionally changing into a provided subpath first.

### `sources/base-system/bluez/test/map-client`

- Status: `OK`
- **Purpose**
- Feature-complete OBEX MAP client for folder navigation, message listing/retrieval, push operations, property toggles (read/deleted), and inbox updates.

### `sources/base-system/bluez/test/monitor-bluetooth`

- Status: `OK`
- **Purpose**
- Live monitor for adapter/device add/remove and property change events emitted by BlueZ ObjectManager/Properties.

### `sources/base-system/bluez/test/opp-client`

- Status: `OK`
- **Purpose**
- OBEX OPP CLI for sending files and pulling remote business cards with progress reporting.

### `sources/base-system/bluez/test/pbap-client`

- Status: `OK`
- **Purpose**
- OBEX PBAP client that selects phonebook repositories, lists entries, pulls individual/all vCards, and sequences async transfers.

### `sources/base-system/bluez/test/service-did.xml`

- Status: `OK`
- **Purpose**
- Static SDP service record for Device ID profile (`uuid 0x1200`) used in profile-registration tests.

### `sources/base-system/bluez/test/service-ftp.xml`

- Status: `OK`
- **Purpose**
- SDP record template advertising OBEX File Transfer service (`0x1106`).

### `sources/base-system/bluez/test/service-opp.xml`

- Status: `OK`
- **Purpose**
- SDP record template for OBEX Object Push (`0x1105`) including supported formats list.

### `sources/base-system/bluez/test/service-record.dtd`

- Status: `OK`
- **Purpose**
- Defines DTD grammar for XML Bluetooth SDP service records used by test record files in this directory.

### `sources/base-system/bluez/test/service-spp.xml`

- Status: `OK`
- **Purpose**
- SDP record template for Serial Port Profile (`0x1101`) using RFCOMM channel 23.

### `sources/base-system/bluez/test/simple-agent`

- Status: `OK`
- **Purpose**
- Interactive pairing agent implementing `org.bluez.Agent1` and optionally initiating pairing with a target device.

### `sources/base-system/bluez/test/simple-asha`

- Status: `OK`
- **Purpose**
- Audio streaming demo for ASHA-like hearing aid transport: acquires BlueZ media transport FD and writes G.722 framed packets.

### `sources/base-system/bluez/test/simple-endpoint`

- Status: `OK`
- **Purpose**
- Direct endpoint registration utility (`Media1.RegisterEndpoint`) supporting A2DP, HFP/HSP, and LC3 PAC endpoint modes.

### `sources/base-system/bluez/test/simple-obex-agent`

- Status: `OK`
- **Purpose**
- Interactive OBEX push authorization agent implementing `org.bluez.obex.Agent1`.

### `sources/base-system/bluez/test/simple-player`

- Status: `OK`
- **Purpose**
- Registers a basic media player object with `Media1.RegisterPlayer`, optionally mirroring a remote `MediaPlayer1` object or exposing synthetic local metadata.

### `sources/base-system/bluez/test/test-adapter`

- Status: `OK`
- Command-line utility to inspect and modify `Adapter1` properties and list available adapters.
- - Commands: `address`, `list`, `name`, `alias`, `powered`, `pairable`, `pairabletimeout`, `discoverable`, `discoverabletimeout`, `discovering`.

### `sources/base-system/bluez/test/test-device`

- Status: `OK`
- CLI management tool for `Device1` objects: list/create/remove/connect/disconnect and property get/set.
- - Commands include `list`, `create`, `remove`, `connect`, `disconnect`, `class`, `name`, `alias`, `trusted`, `blocked`.

### `sources/base-system/bluez/test/test-discovery`

- Status: `OK`
- Runs discovery with optional scan filters and prints found/updated devices in compact or detailed format.
- - Supports filters: `UUIDs`, `RSSI`, `Pathloss`, `Transport` via `SetDiscoveryFilter`.

### `sources/base-system/bluez/test/test-gatt-profile`

- Status: `OK`
- Registers a minimal `GattProfile1` object inside a local application for profile advertisement/testing.
- - `Profile` exposes `UUIDs` property and `Release()` callback.

### `sources/base-system/bluez/test/test-hfp`

- Status: `OK`
- Hands-Free Profile (HF) test profile implementing `Profile1` and basic Service Level Connection (SLC) AT command flow; optionally listens for SCO audio.
- - Feature bitmasks for HF and AG capabilities.

### `sources/base-system/bluez/test/test-join`

- Status: `OK`
- Focused Bluetooth Mesh join/attach sample with one element and OnOff server model.
- - Mesh interfaces: `Network1`, `Node1`, `Application1`, `Element1`.

### `sources/base-system/bluez/test/test-manager`

- Status: `OK`
- Monitors adapter add/remove events from BlueZ object manager.
- - Signal handlers for `InterfacesAdded`/`InterfacesRemoved`, filtering `org.bluez.Adapter1`.

### `sources/base-system/bluez/test/test-mesh`

- Status: `OK`
- Comprehensive interactive Bluetooth Mesh test console covering join/attach/remove, addressing/appkey setup, vendor messaging, and OnOff client/server model exercises.
- - Rich menu system (`MainMenu`, `ClientMenu`) with nonblocking stdin handling (`GLib.io_add_watch`).

### `sources/base-system/bluez/test/test-nap`

- Status: `OK`
- Registers a PAN Network Access Point (NAP) server on an adapter using `NetworkServer1`.
- - Service fixed to `nap`; bridge defaults to `tether` unless argument provided.

### `sources/base-system/bluez/test/test-network`

- Status: `OK`
- Connects to remote PAN service (`panu` by default) through `org.bluez.Network1` and later disconnects.
- - Inputs: device address and optional service.

### `sources/base-system/bluez/test/test-profile`

- Status: `OK`
- Generic custom profile registration tool implementing `org.bluez.Profile1` callbacks and exposing registration options.
- - `Profile` methods: `NewConnection`, `RequestDisconnection`, `Release`, `Cancel`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

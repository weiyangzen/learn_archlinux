# Folder Research: sources/base-system/bluez/src

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 64
- Recursive files: 158
- Direct child folders: 1

## Direct Child Folders

- `sources/base-system/bluez/src/shared`

## Direct File Signals

### `sources/base-system/bluez/src/adapter.c`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bluez/src/adapter.c`

### `sources/base-system/bluez/src/adapter.h`

- Status: `OK`
- Public API surface for BlueZ adapter lifecycle, discovery, pairing, authorization, and feature/capability checks. It is the central cross-module contract around `struct btd_adapter`.
- - Core adapter access/lifecycle: `adapter_init/cleanup/shutdown`, `btd_adapter_get_default`, `adapter_find*`.

### `sources/base-system/bluez/src/adv_monitor.c`

- Status: `OK`
- Implements `org.bluez.AdvertisementMonitorManager1` and monitor orchestration between D-Bus apps and kernel mgmt advertisement monitor offload. It validates remote monitor definitions, merges compatible monitor patter...
- - D-Bus interfaces: `org.bluez.AdvertisementMonitor1`, `org.bluez.AdvertisementMonitorManager1`.

### `sources/base-system/bluez/src/adv_monitor.h`

- Status: `OK`
- Header contract for advertisement monitor manager creation and event/filter entry points used by discovery pipeline.
- - Opaque type: `struct btd_adv_monitor_manager`.

### `sources/base-system/bluez/src/advertising.c`

- Status: `OK`
- Implements LE advertising manager (`org.bluez.LEAdvertisingManager1`) and per-client advertisement ingestion from `org.bluez.LEAdvertisement1`; translates D-Bus properties into kernel mgmt advertising commands (legacy...
- - Manager/client structures: `btd_adv_manager`, `btd_adv_client`.

### `sources/base-system/bluez/src/advertising.h`

- Status: `OK`
- Minimal public API for LE advertising manager lifecycle and refresh operations.
- - Opaque manager type: `struct btd_adv_manager`.

### `sources/base-system/bluez/src/agent.c`

- Status: `OK`
- Implements agent manager (`org.bluez.AgentManager1`) and runtime pairing/security interaction with external D-Bus agents (`org.bluez.Agent1`). Handles request dispatch, callback demux, default-agent selection, and tim...
- - Global stores: `agent_list` hash table and `default_agents` queue.

### `sources/base-system/bluez/src/agent.h`

- Status: `OK`
- Declares agent-facing APIs and callback signatures used by pairing/authorization flows.
- - Callback typedefs: `agent_cb`, `agent_pincode_cb`, `agent_passkey_cb`.

### `sources/base-system/bluez/src/backtrace.c`

- Status: `OK`
- Optional diagnostic backtrace helper with symbol/source resolution via elfutils, plus assertion reporting integration.
- - Feature guard: `HAVE_BACKTRACE_SUPPORT`.

### `sources/base-system/bluez/src/backtrace.h`

- Status: `OK`
- Public declarations and assertion macro for BlueZ backtrace/assert diagnostics.
- - APIs: `btd_backtrace_init`, `btd_backtrace`, `btd_assertion_message_expr`.

### `sources/base-system/bluez/src/battery.c`

- Status: `OK`
- Implements local `org.bluez.Battery1` objects and `org.bluez.BatteryProviderManager1` registration flow for external battery providers (`org.bluez.BatteryProvider1`). Handles provider lifecycle and property-change pro...
- - Interfaces: `Battery1`, `BatteryProvider1`, `BatteryProviderManager1`.

### `sources/base-system/bluez/src/battery.h`

- Status: `OK`
- Declares battery object and battery provider manager APIs for adapter-level integration.
- - `btd_battery_register/unregister/update`.

### `sources/base-system/bluez/src/bearer.c`

- Status: `OK`
- Implements experimental bearer-specific D-Bus interfaces for BR/EDR and LE (`org.bluez.Bearer.BREDR1`, `org.bluez.Bearer.LE1`) with Connect/Disconnect methods and paired/bonded/connected state exposure.
- - Core type: `struct btd_bearer` with pending `connect` message and queued disconnect messages.

### `sources/base-system/bluez/src/bearer.h`

- Status: `OK`
- Header for experimental bearer interfaces and bearer lifecycle/event hooks.
- - Interface constants:

### `sources/base-system/bluez/src/bluetooth.conf`

- Status: `OK`
- System bus policy file granting D-Bus permissions required by `bluetoothd` (`org.bluez`) and selected client interfaces.
- - `policy user="root"` allows owning/sending to `org.bluez` plus specific interfaces:

### `sources/base-system/bluez/src/bluetooth.service.in`

- Status: `OK`
- Systemd unit template for `bluetoothd` service, including capability set and sandbox hardening directives.
- - Service identity: `Type=dbus`, `BusName=org.bluez`, `ExecStart=@PKGLIBEXECDIR@/bluetoothd`.

### `sources/base-system/bluez/src/bluetooth.ver`

- Status: `OK`
- Linker version script controlling exported symbols from BlueZ shared objects/binaries.
- - Global exports patterns: `btd_*`, `g_dbus_*`, logging funcs (`info/error/debug`), address helpers (`baswap`, `ba2str`), sanitizer symbols (`__asan*`, etc.).

### `sources/base-system/bluez/src/btd.h`

- Status: `OK`
- Global daemon configuration/types header containing runtime option structs, feature enums, and top-level daemon/plugin entry points.
- - Mode/cache enums: `bt_mode_t`, `bt_gatt_cache_t`, secure-connection and MPS modes, GATT export mode.

### `sources/base-system/bluez/src/dbus-common.c`

- Status: `OK`
- Small shared D-Bus utility layer: dictionary append wrappers, global bus connection storage, and icon mapping helpers from class/appearance values.
- - Connection singleton functions: `set_dbus_connection`, `btd_get_dbus_connection`.

### `sources/base-system/bluez/src/dbus-common.h`

- Status: `OK`
- Declarations for shared D-Bus helper functions used across daemon modules.
- - Dict append APIs (`dict_append_entry`, `dict_append_array`).

### `sources/base-system/bluez/src/device.c`

- Status: `OK`
- `device.c` is the core implementation of BlueZ `org.bluez.Device1` behavior and internal per-remote-device lifecycle management. It owns discovery, connection/disconnection, pairing/authentication workflows, GATT/SDP...
- - `struct btd_device`: central state container (addressing/privacy, bearer state, services, auth/bonding state, ATT/GATT handles, storage-related fields, wake flags, current/pending mgmt flags).

### `sources/base-system/bluez/src/device.h`

- Status: `OK`
- `device.h` is the public interface for the BlueZ device subsystem. It exposes constructors, lifecycle operations, property/state mutators, connection and pairing APIs, service-discovery hooks, GATT accessors, and util...
- - `DEVICE_INTERFACE` macro: `org.bluez.Device1` canonical interface name.

### `sources/base-system/bluez/src/eir.c`

- Status: `OK`
- `eir.c` parses and generates Extended Inquiry Response / advertising payload data used for Bluetooth device metadata exchange (names, UUIDs, tx power, class, appearance, manufacturer data, service data, OOB payloads).
- - Parsing/free entry points:

### `sources/base-system/bluez/src/eir.h`

- Status: `OK`
- `eir.h` defines EIR/AD type constants, parsed data structures, and function prototypes for parsing/freeing/generating EIR and OOB payloads.
- - AD/EIR type constants (`EIR_FLAGS`, `EIR_NAME_COMPLETE`, `EIR_SVC_DATA16/32/128`, `EIR_TRANSPORT_DISCOVERY`, `EIR_MANUFACTURER_DATA`, etc.).

### `sources/base-system/bluez/src/error.c`

- Status: `OK`
- `error.c` centralizes creation of BlueZ D-Bus error replies, including generic `org.bluez.Error.*` helpers and errno-to-domain-specific connection failure string mapping for BR/EDR and LE connect paths.
- - Generic error builders:

### `sources/base-system/bluez/src/error.h`

- Status: `OK`
- `error.h` declares BlueZ D-Bus error interface constants, standardized BR/EDR and LE connection error reason string macros, and prototypes for all error reply helper functions.
- - Interface constants:

### `sources/base-system/bluez/src/gatt-client.c`

- Status: `OK`
- Implements BlueZ's remote GATT client object model export: it maps a connected peer's GATT DB into D-Bus `org.bluez.GattService1`, `GattCharacteristic1`, and `GattDescriptor1` objects and brokers read/write/notify ope...
- - Core types: `btd_gatt_client`, `service`, `characteristic`, `descriptor`, `notify_client`, `async_dbus_op`, `sock_io`.

### `sources/base-system/bluez/src/gatt-client.h`

- Status: `OK`
- Declares the public lifecycle/API surface for the internal BlueZ GATT client export module.
- - Opaque type: `struct btd_gatt_client`.

### `sources/base-system/bluez/src/gatt-database.c`

- Status: `OK`
- Implements BlueZ local GATT database management for an adapter, including:
- - Core GAP/GATT/DIS service population.

### `sources/base-system/bluez/src/gatt-database.h`

- Status: `OK`
- Declares public entry points for BlueZ's adapter-scoped local GATT database manager.
- - Opaque type: `struct btd_gatt_database`.

### `sources/base-system/bluez/src/genbuiltin`

- Status: `OK`
- Build helper script that emits C declarations and a static array for builtin plugin descriptors.
- - Emits `extern const struct bluetooth_plugin_desc __bluetooth_builtin_<name>;` for each argument.

### `sources/base-system/bluez/src/log.c`

- Status: `OK`
- Implements daemon logging wrappers that mirror messages to syslog and BlueZ monitor logging, and configures runtime debug filtering.
- - Public log APIs: `info`, `btd_log`, `btd_error`, `btd_warn`, `btd_info`, `btd_debug`.

### `sources/base-system/bluez/src/log.h`

- Status: `OK`
- Declares logging APIs and defines debug/error convenience macros used throughout bluetoothd sources.
- - Function declarations with printf-format attributes for compile-time checking.

### `sources/base-system/bluez/src/main.c`

- Status: `OK`
- Entry point for `bluetoothd`: initializes defaults, parses CLI and `main.conf`, sets up D-Bus, adapters/devices/profiles/plugins, runs mainloop, and performs ordered shutdown.
- - Global runtime options: `struct btd_opts btd_opts`.

### `sources/base-system/bluez/src/main.conf`

- Status: `OK`
- Template/default configuration file for `bluetoothd`, documenting supported keys, value domains, and operational semantics across daemon feature groups.
- - `[General]`: identity, discoverability/pairability timeouts, privacy, secure connections, experimental/testing toggles, kernel experimental UUIDs.

### `sources/base-system/bluez/src/org.bluez.service`

- Status: `OK`
- D-Bus service activation descriptor for `org.bluez`.
- - `Name=org.bluez`

### `sources/base-system/bluez/src/oui.c`

- Status: `OK`
- Provides vendor/company lookup from Bluetooth address OUI using udev hwdb when available.
- - `batocomp(const bdaddr_t *ba)`:

### `sources/base-system/bluez/src/oui.h`

- Status: `OK`
- Declares OUI-to-company lookup helper.
- - `char *batocomp(const bdaddr_t *ba);`

### `sources/base-system/bluez/src/plugin.c`

- Status: `OK`
- Implements plugin loading/unloading for bluetoothd, supporting builtin plugins (primary path) and optional external shared-object plugins.
- - Runtime list: `GSList *plugins` storing `struct bluetooth_plugin { handle, desc }`.

### `sources/base-system/bluez/src/plugin.h`

- Status: `OK`
- Defines plugin descriptor ABI and compile-time registration macros for builtin or external BlueZ plugins.
- - `enum bluetooth_plugin_priority` (`LOW`, `DEFAULT`, `HIGH`).

### `sources/base-system/bluez/src/profile.c`

- Status: `OK`
- Implements BlueZ `org.bluez.ProfileManager1` and the runtime machinery for external profiles (`org.bluez.Profile1`): registration, defaults, SDP record generation, inbound listener setup, outbound connection orchestra...
- - `struct ext_profile`, `struct ext_io`, `struct ext_record`: core state for profile definitions, active sockets/connections, and adapter-specific SDP record handles.

### `sources/base-system/bluez/src/profile.h`

- Status: `OK`
- Declares the BlueZ profile abstraction (`struct btd_profile`) and profile manager APIs used by core and external modules.
- - Priority constants: `BTD_PROFILE_PRIORITY_LOW/MEDIUM/HIGH`.

### `sources/base-system/bluez/src/rfkill.c`

- Status: `OK`
- Monitors `/dev/rfkill` and synchronizes adapter power-block state with kernel RFKill events.
- - Kernel event layout: `struct rfkill_event`, `RFKILL_EVENT_SIZE_V1`.

### `sources/base-system/bluez/src/sdp-client.c`

- Status: `OK`
- Implements asynchronous SDP discovery client utilities with lightweight session caching and cancellation support.
- - Cache TTL: `CACHE_TIMEOUT` (2 seconds).

### `sources/base-system/bluez/src/sdp-client.h`

- Status: `OK`
- Public interface for asynchronous SDP search/cancel operations.
- - Callback signatures: `bt_callback_t`, `bt_destroy_t`.

### `sources/base-system/bluez/src/sdp-xml.c`

- Status: `OK`
- Bidirectional translation between SDP record structures and XML representation used by profile registration/config tooling.
- - Parser context: `struct context_data`, stack nodes `struct sdp_xml_data`.

### `sources/base-system/bluez/src/sdp-xml.h`

- Status: `OK`
- Declares SDP/XML conversion routines.
- - `convert_sdp_record_to_xml(...)`: stream-style emitter via callback appender.

### `sources/base-system/bluez/src/sdpd-database.c`

- Status: `OK`
- Maintains in-memory SDP service database, access control mapping, and socket-indexed collectability metadata.
- - Databases: `service_db` (records), `access_db` (record-owner bdaddr), `socket_index` (record-to-socket map).

### `sources/base-system/bluez/src/sdpd-request.c`

- Status: `OK`
- Implements SDP server-side PDU request parsing/dispatch for search, attribute retrieval, combined search+attr, and local register/update/remove operations.
- - Continuation machinery: `sdp_cont_state_t`, `sdp_cont_info_t`, `cstates`, `sdp_cstate_*` helpers.

### `sources/base-system/bluez/src/sdpd-server.c`

- Status: `OK`
- Bootstraps and runs SDP server sockets (Bluetooth L2CAP and optional UNIX compatibility socket), accepts sessions, and forwards PDUs to request handlers.
- - Startup/shutdown APIs: `start_sdp_server`, `stop_sdp_server`.

### `sources/base-system/bluez/src/sdpd-service.c`

- Status: `OK`
- Implements SDP server service-record lifecycle utilities, built-in record registration (server/public browse/device ID/MPS), database timestamp updates, and local register/update/remove request handlers.
- - DB timestamp support: `sdp_get_time`, `set_fixed_db_timestamp`, `update_db_timestamp`.

### `sources/base-system/bluez/src/sdpd.h`

- Status: `OK`
- Shared declarations for SDP daemon modules (request, server, service, database).
- - `sdp_req_t`: canonical request context (peer/device addresses, socket, MTU, opcode, payload pointers).

### `sources/base-system/bluez/src/service.c`

- Status: `OK`
- Implements per-device per-profile service state machine and dependency-aware connect/disconnect coordination.
- - Core struct: `struct btd_service` with refs, state, error, initiator flag, allowed flag, dependency queues.

### `sources/base-system/bluez/src/service.h`

- Status: `OK`
- Declares `btd_service` state enum and APIs for service lifecycle, connection control, callbacks, and profile-facing completion hooks.
- - `btd_service_state_t` enum.

### `sources/base-system/bluez/src/set.c`

- Status: `OK`
- Implements experimental CSIP-style Device Set object (`org.bluez.DeviceSet1`) management: grouping devices by SIRK, publishing D-Bus properties, and assisting coordinated LE connection attempts.
- - Core struct: `struct btd_device_set` with adapter/path/SIRK/size/autoconnect/device queue.

### `sources/base-system/bluez/src/set.h`

- Status: `OK`
- Declares Device Set interface constants and public set management APIs.
- - D-Bus interface string: `BTD_DEVICE_SET_INTERFACE` (`org.bluez.DeviceSet1`).

### `sources/base-system/bluez/src/settings.c`

- Status: `OK`
- Loads and stores GATT database attributes to/from INI-like key files (`GKeyFile`) for persistence.
- - Attribute type tags: `2800`/`2801`/`2802`/`2803` constants for service/include/characteristic.

### `sources/base-system/bluez/src/settings.h`

- Status: `OK`
- Declares public GATT DB persistence APIs.
- - `btd_settings_gatt_db_load(struct gatt_db *db, const char *filename)`

### `sources/base-system/bluez/src/storage.c`

- Status: `OK`
- Legacy helper utilities for reading text-backed adapter settings and converting SDP record string forms.
- - Text setting readers: `read_discoverable_timeout`, `read_pairable_timeout`, `read_on_mode`, `read_local_name`.

### `sources/base-system/bluez/src/storage.h`

- Status: `OK`
- Declares legacy storage/config read helpers and SDP record conversion utilities.
- - Timeout/mode/name readers for adapter config.

### `sources/base-system/bluez/src/textfile.c`

- Status: `OK`
- Implements low-level key/value text file storage primitives with file locking, mmap-based parsing, and in-place key update/delete behavior.
- - Path helpers: `create_filename`, `create_name`, `create_file` with `STATE_DIRECTORY` override and `STORAGEDIR` fallback.

### `sources/base-system/bluez/src/textfile.h`

- Status: `OK`
- Declares file/path helpers and key/value text storage API.
- - `create_filename`, `create_file`, `create_name` path creation utilities.

### `sources/base-system/bluez/src/uuid-helper.c`

- Status: `OK`
- Provides helper conversions between UUIDs, friendly service names, textual forms, and modalias strings.
- - `bt_modalias`: maps source/vendor/product/version to modalias (`bluetooth:` or `usb:` patterns).

### `sources/base-system/bluez/src/uuid-helper.h`

- Status: `OK`
- Declares UUID and modalias helper conversion APIs.
- - `bt_modalias`, `bt_uuid2string`, `bt_name2string`, `bt_string2uuid`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

# Research: sources/base-system/bluez/src/adapter.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bluez/src/adapter.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bluez/src/adapter.c/chunk-512a3a21359f-00001-of-00002_research.md` |
| 2 | 262144-278108 | `Docs/researches/chunks/sources/base-system/bluez/src/adapter.c/chunk-512a3a21359f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-512a3a21359f-00001-of-00002`

# Chunk Research Report

- Worker slot: `24`
- Chunk id: `chunk-512a3a21359f-00001-of-00002`
- Source: `sources/base-system/bluez/src/adapter.c`
- Byte range: `0-262144`
- Line span (approx): `1-10400`
- Scope note: analysis is restricted to this byte slice only.
- Boundary note: chunk starts at file head and ends mid-function (`read_info_complete`).

## 1) High-level contents

This chunk contains most of BlueZ adapter runtime logic for discovery, properties, persistence, key loading/storage, pairing/auth, connection management, and adapter object registration.

Major areas covered in this slice:
- Adapter state model and global adapter registries.
- D-Bus `org.bluez.Adapter1` methods and property handlers.
- Discovery orchestration (regular, filtered, passive scanning, suspend/resume).
- Device ingestion path from MGMT `device found/connected/disconnected` events.
- Persistent storage migration/loading (`textfile` -> `GKeyFile`) and per-device key material handling.
- Pairing and authentication queues, agent authorization, PIN/passkey/confirm flows.
- Kernel feature-dependent paths (connection control, defaults, privacy, blocked keys, experimental features).

## 2) Visible APIs, config, and data contracts

## 2.1 Public/non-static APIs visible in this chunk

Representative exported functions (non-exhaustive categories):

- Adapter lookup/lifecycle references:
- `btd_adapter_get_default`, `btd_adapter_is_default`, `btd_adapter_get_index`
- `adapter_find`, `adapter_find_by_id`, `btd_adapter_foreach`
- `btd_adapter_ref`, `btd_adapter_unref`

- Adapter identity/settings accessors:
- `btd_adapter_set_class`, `btd_adapter_set_name`
- `btd_adapter_get_storage_dir`, `btd_adapter_get_address_type`, `btd_adapter_get_address`
- `btd_adapter_get_pairable`, `btd_adapter_get_powered`, `btd_adapter_get_connectable`, `btd_adapter_get_discoverable`, `btd_adapter_get_bredr`
- `btd_adapter_get_database`, `btd_adapter_get_class`, `btd_adapter_get_name`

- Device and service APIs:
- `btd_adapter_find_device`, `btd_adapter_get_device`, `btd_adapter_find_device_by_path`, `btd_adapter_find_device_by_fd`
- `btd_adapter_remove_device`
- `adapter_service_add`, `adapter_service_remove`

- Discovery/connectivity controls:
- `adapter_connect_list_add/remove`, `adapter_auto_connect_add/remove`
- `adapter_accept_list_add/remove`
- `btd_adapter_device_found`

- Pairing/auth and security:
- `btd_request_authorization`, `btd_request_authorization_cable_configured`, `btd_cancel_authorization`
- `adapter_create_bonding`, `adapter_bonding_attempt`, `adapter_cancel_bonding`
- `btd_adapter_pincode_reply`, `btd_adapter_confirm_reply`, `btd_adapter_passkey_reply`
- `btd_adapter_remove_bonding`, `btd_adapter_disconnect_device`
- `btd_adapter_add_remote_oob_data`, `btd_adapter_remove_remote_oob_data`, `btd_adapter_read_local_oob_data`

- Driver callback registration:
- `btd_register_adapter_driver`, `btd_unregister_adapter_driver`
- `btd_add_disconnect_cb`, `btd_remove_disconnect_cb`
- `btd_add_conn_fail_cb`, `btd_remove_conn_fail_cb`
- `btd_adapter_register_pin_cb`, `btd_adapter_unregister_pin_cb`
- `btd_adapter_register_msd_cb`, `btd_adapter_unregister_msd_cb`

## 2.2 D-Bus API contracts in this chunk

`adapter_methods` defines:
- `StartDiscovery` (async)
- `SetDiscoveryFilter`
- `StopDiscovery` (async)
- `RemoveDevice` (async)
- `GetDiscoveryFilters`
- `ConnectDevice` (experimental async)

`adapter_properties` defines:
- `Address`, `AddressType`, `Name`, `Alias`, `Class`
- `Connectable`, `Powered`, `PowerState`, `Discoverable`
- `DiscoverableTimeout`, `Pairable`, `PairableTimeout`, `Discovering`
- `UUIDs`, `Modalias`, `Roles`, `ExperimentalFeatures`
- `Manufacturer`, `Version`

Property setters route through async MGMT operations and use pending-setting masks to avoid conflicting writes.

## 2.3 Core state/data structures

- `struct btd_adapter`: central mutable adapter state (mgmt handles, settings bitfields, discovery state, device lists, auth queue, managers, profiles/drivers, feature queues).
- Discovery structs:
- `discovery_filter`, `discovery_client`

- Security/key structs:
- `link_key_info`, `smp_ltk_info`, `irk_info`, `conn_param`

- Auth/pairing structs:
- `service_auth`, `btd_adapter_pin_cb_iter`, `pair_device_data`

- Experimental feature metadata:
- `mgmt_exp_uuid`, `exp_pending`, `exp_table`

## 2.4 Constants and feature gates

Key constants/macros:
- Discovery and timeout constants: `CONN_SCAN_TIMEOUT`, `IDLE_DISCOV_TIMEOUT`, `TEMP_DEV_TIMEOUT`, `BONDING_TIMEOUT`
- Scan type masks: `SCAN_TYPE_BREDR`, `SCAN_TYPE_LE`, `SCAN_TYPE_DUAL`
- Sentinel values: `HCI_RSSI_INVALID`, `DISTANCE_VAL_INVALID`, `PATHLOSS_MAX`

Runtime gates:
- MGMT version checks (`MGMT_VERSION(...)`) for capabilities such as UUID type support, discovery filter, and connection parameter updates.
- Kernel feature checks via `btd_has_kernel_features(...)` for connection control/system config behavior.
- Global options (`btd_opts.*`) drive mode, class, name, timeouts, pairability, privacy, defaults, filtering, debug key loading.

## 3) Control flow and behavior

## 3.1 Power/mode/property path

- Property writes call `property_set_mode` / `property_set_discoverable` / etc.
- These emit MGMT operations (`SET_POWERED`, `SET_CONNECTABLE`, `SET_DISCOVERABLE`, `SET_BONDABLE`) and track `pending_settings`.
- Completion handlers call shared setting-update paths (`new_settings_callback` -> `settings_changed`) and emit D-Bus property changes.
- Power transitions also update explicit `power_state` (`off`, `on`, `off-enabling`, `on-disabling`, `off-blocked`).

## 3.2 Discovery orchestration

- Discovery has two lists:
- active clients (`discovery_list`)
- pre-set filter clients (`set_filter_list`)

- Filtered discovery parameters are parsed from D-Bus dictionaries and merged across clients.
- `update_discovery_filter` computes kernel cp payload and triggers restart when needed.
- `trigger_start_discovery` and timeout callback coordinate stop/start transitions to avoid MGMT busy races.
- Passive scanning runs only when appropriate (LE-capable, no active discovery clients, not suspended, connect list non-empty, no kernel background control).
- Suspend/resume integrates with pairing lifecycle.

## 3.3 Device found and connection path

- `btd_adapter_device_found` parses EIR/AD data and applies discoverability/filter logic.
- It can create temporary devices, update RSSI/tx power/name/services/MSD, and optionally auto-connect on pattern-filter matches.
- If no active discovery clients, path can pivot into LE auto-connect flow (`connect_le` + stop passive scanning).
- Connected/disconnected callbacks maintain `adapter->connections` and inform registered listeners.

## 3.4 Storage migration/loading and kernel state seeding

- Legacy text storage is converted into key-file layout (`convert_*`, `fix_storage`, `load_config`).
- `load_devices` scans adapter storage directories, restores device objects, and builds lists of keys/IRKs/LTKs/conn params.
- Seed operations send loaded data into kernel:
- `MGMT_OP_LOAD_LINK_KEYS`
- `MGMT_OP_LOAD_LONG_TERM_KEYS`
- `MGMT_OP_LOAD_IRKS`
- `MGMT_OP_LOAD_CONN_PARAM`

- Default BR/EDR and LE system configuration can be set via TLVs when supported.

## 3.5 Pairing/auth path

- Authorization requests are queued (`service_auth`) and serialized through idle processing.
- Agent interaction is deferred until service resolution and UUID allowlist checks pass.
- Pairing flow uses `MGMT_OP_PAIR_DEVICE` with timeout workaround for kernel non-response cases.
- PIN/passkey/confirm callbacks map MGMT events to device-facing prompts/replies.
- Bonding completion handles retry logic (`pincode_requested` path), discovery resume, OOB callbacks, and persistence.

## 3.6 Adapter registration lifecycle in this chunk

- `adapter_register` allocates D-Bus path, registers interface, sets default adapter flag, probes drivers/profiles, loads config/devices/defaults, and initializes optional managers.
- `adapter_unregister` detaches from global lists, handles default adapter reassignment, removes runtime state, and unrefs.
- `adapter_free` performs final cleanup of queues, timers, mgmt callbacks/requests, services, and strings.

## 4) Dependencies visible in this chunk

Internal BlueZ dependencies:
- MGMT wrapper (`mgmt_send`, `mgmt_reply`, `mgmt_send_timeout`, `mgmt_register`, `mgmt_cancel*`, `mgmt_unregister_index`, `mgmt_get_mtu`)
- Device subsystem (`device_*`, `btd_device_*`)
- Profile/driver hooks (`btd_profile_foreach`, adapter driver callbacks)
- GATT/advertising/adv-monitor/battery manager modules
- Storage helpers (`create_filename`, `create_file`, `textfile_*`)
- UUID/EIR/AD parsers and helpers

External/library dependencies:
- GLib collections and utilities (`GSList`, `GList`, `GQueue`, `GHashTable`, timers)
- D-Bus (`gdbus`, `DBusMessageIter` parsing/emission)
- Bluetooth stack headers (`hci`, `sdp`, `mgmt`)

## 5) Risks and edge cases observed in this slice

1. Potential blocked-key type mismatch for IRK filtering.
- In `get_irk_info`, `is_blocked_key` is invoked with `HCI_BLOCKED_KEY_TYPE_LINKKEY` while processing IRK material.
- This appears inconsistent with IRK semantics and can weaken intended blocked-key policy behavior for IRKs.

2. Shared static buffer in `btd_adapter_get_storage_dir`.
- Returns a pointer to a static `char dir[25]` reused on each call.
- Callers that keep the pointer across subsequent calls risk stale/overwritten content.

3. High complexity/race-sensitive discovery state machine.
- Discovery uses multiple booleans/lists/timeouts (`discovering`, `discovery_enable`, `filtered_discovery`, `no_scan_restart_delay`, `discovery_idle_timeout`, `client` msg ownership).
- The code includes explicit race workarounds for kernel timing; regressions here can be subtle.

4. Storage load failures are frequently logged and then tolerated.
- Several paths continue with partially loaded key files after load errors.
- This is pragmatic for robustness but can mask persistent storage corruption until later behavior diverges.

5. Conversion and compatibility logic breadth.
- Old-format migration spans many files (`names`, `aliases`, `trusts`, `linkkeys`, `longtermkeys`, `gatt`, etc.).
- Any mismatch between converter assumptions and actual on-disk states can silently alter restored state.

## 6) Unresolved cross-chunk references

Items that are not fully resolvable within this byte range and require later chunk context:

- `read_info_complete` is truncated at the chunk boundary; post-registration steps and failure cleanup branch (`failed:` path) are incomplete in this slice.
- `exp_complete` is declared (`static void exp_complete(void *user_data);`) and used as destroy callback in `exp_mgmt_send`, but its implementation is outside this chunk.
- Final adapter bring-up sequencing after `read_info_complete` (including full event-registration/initial-mode sequence) continues beyond this boundary.

## 7) Boundary observations

- Start boundary is full file start, so all includes/macros/global declarations in this source are visible here.
- End boundary cuts inside `read_info_complete` after mode/privacy/default registration decisions and before the function completes.

### Chunk 2: `chunk-512a3a21359f-00002-of-00002`

# Chunk Research Report

- Worker slot: `72`
- Chunk id: `chunk-512a3a21359f-00002-of-00002`
- Source: `sources/base-system/bluez/src/adapter.c`
- Byte range: `262144-278108`
- Line span (approx): `10400-11049`
- Scope note: analysis is restricted to this byte slice only.
- Boundary note: chunk starts mid-function and ends at file EOF.

## 1) High-level contents

This terminal chunk covers late-stage adapter initialization and global management bootstrap/teardown paths for BlueZ adapter handling.

Key themes in this slice:
- Finishing per-adapter post-`read_info` setup: registering many MGMT event callbacks and setting initial controller modes.
- Management bootstrap sequence: read MGMT version, infer kernel feature flags from supported commands/events, register index add/remove handlers, and enumerate existing controllers.
- Adapter lifecycle helpers: init, cleanup, shutdown.
- Small query/utility APIs exported to the rest of `src/`.
- A synchronous HCI command wrapper (`MGMT_OP_HCI_CMD_SYNC`).

## 2) Visible APIs, config, and data contracts

## 2.1 Exposed/non-static functions in this chunk

- `int adapter_init(void)`
- `void adapter_cleanup(void)`
- `void adapter_shutdown(void)`
- `bool btd_le_connect_before_pairing(void)`
- `bool btd_adapter_has_settings(struct btd_adapter *adapter, uint32_t settings)`
- `bool btd_has_kernel_features(uint32_t features)`
- `bool btd_adapter_has_exp_feature(struct btd_adapter *adapter, uint32_t feature)`
- `void btd_adapter_cancel_service_auth(struct btd_adapter *adapter, struct btd_device *device)`
- `unsigned int btd_adapter_send_cmd_event_sync(struct btd_adapter *adapter, uint16_t opcode, uint16_t length, const void *param, uint8_t event, btd_adapter_reply_event_t callback, void *user_data, btd_adapter_destroy_func_t destroy, uint8_t timeout)`

## 2.2 Static callback/control functions introduced in this slice

- `reset_adv_monitors_complete`
- `reset_adv_monitors`
- `read_info`
- `exp_complete`
- `index_added`
- `index_removed`
- `read_index_list_complete`
- `read_commands_complete`
- `read_version_complete`
- `mgmt_debug`

## 2.3 MGMT operations/events used as contracts

Operations sent:
- `MGMT_OP_READ_VERSION`
- `MGMT_OP_READ_COMMANDS`
- `MGMT_OP_READ_INDEX_LIST`
- `MGMT_OP_READ_INFO`
- `MGMT_OP_REMOVE_ADV_MONITOR`
- `MGMT_OP_HCI_CMD_SYNC`
- Mode/config ops referenced in flow: `MGMT_OP_SET_BONDABLE`, `MGMT_OP_SET_CONNECTABLE`, `MGMT_OP_SET_POWERED`

Events registered per-adapter in this chunk tail:
- `MGMT_EV_NEW_SETTINGS`
- `MGMT_EV_CLASS_OF_DEV_CHANGED`
- `MGMT_EV_LOCAL_NAME_CHANGED`
- `MGMT_EV_DISCOVERING`
- `MGMT_EV_DEVICE_FOUND`
- `MGMT_EV_DEVICE_DISCONNECTED`
- `MGMT_EV_DEVICE_CONNECTED`
- `MGMT_EV_CONNECT_FAILED`
- `MGMT_EV_DEVICE_UNPAIRED`
- `MGMT_EV_AUTH_FAILED`
- `MGMT_EV_NEW_LINK_KEY`
- `MGMT_EV_NEW_LONG_TERM_KEY`
- `MGMT_EV_NEW_CSRK`
- `MGMT_EV_NEW_IRK`
- `MGMT_EV_NEW_CONN_PARAM`
- `MGMT_EV_DEVICE_BLOCKED`
- `MGMT_EV_DEVICE_UNBLOCKED`
- `MGMT_EV_PIN_CODE_REQUEST`
- `MGMT_EV_USER_CONFIRM_REQUEST`
- `MGMT_EV_USER_PASSKEY_REQUEST`
- `MGMT_EV_PASSKEY_NOTIFY`
- `MGMT_EV_CONTROLLER_RESUME`

Global events registered on primary mgmt socket:
- `MGMT_EV_INDEX_ADDED`
- `MGMT_EV_INDEX_REMOVED`

## 2.4 Feature flags and settings gates visible

- `kernel_features` bits set from supported commands/events:
- `KERNEL_CONN_CONTROL`
- `KERNEL_BLOCKED_KEYS_SUPPORTED`
- `KERNEL_SET_SYSTEM_CONFIG`
- `KERNEL_EXP_FEATURES`
- `KERNEL_HAS_EXT_ADV_ADD_CMDS`
- `KERNEL_HAS_CONTROLLER_CAP_CMD`
- `KERNEL_HAS_RESUME_EVT`

Settings checked/applied:
- `MGMT_SETTING_BONDABLE`
- `MGMT_SETTING_CONNECTABLE`
- `MGMT_SETTING_POWERED`

Runtime config gates:
- `btd_opts.pairable`
- `btd_opts.max_adapters`

Data structure contracts seen:
- `struct mgmt_rp_remove_adv_monitor`
- `struct mgmt_cp_remove_adv_monitor`
- `struct mgmt_rp_read_index_list`
- `struct mgmt_rp_read_commands`
- `struct mgmt_rp_read_version`
- `struct mgmt_cp_hci_cmd_sync`

## 3) Control flow and sequencing

## 3.1 Adapter creation flow from mgmt index events

- `index_added` is invoked by kernel event or by synthetic replay from `read_index_list_complete`.
- It ignores duplicate adapters and enforces `btd_opts.max_adapters` limit.
- It proactively calls `reset_adv_monitors(index)` (best-effort cleanup of kernel Adv Monitor state).
- It creates adapter via `btd_adapter_new(index)`.
- If experimental features are supported (`KERNEL_EXP_FEATURES`), it requests exp feature discovery via `read_exp_features(adapter)`.
- It appends adapter to `adapter_list` before controller-info read to avoid duplicate read/init races.
- If no pending experimental requests (`queue_isempty(adapter->exp_pending)`), it calls `read_info(adapter)` immediately; otherwise `exp_complete` eventually triggers `read_info` when the pending queue drains.

## 3.2 Mgmt bootstrap flow

- `adapter_init` acquires DBus connection and allocates `mgmt_primary`.
- It sends `MGMT_OP_READ_VERSION`.
- `read_version_complete` validates version response, stores `mgmt_version/mgmt_revision`, enforces minimum major version (`>=1`), then:
- sends `MGMT_OP_READ_COMMANDS` (non-fatal if it fails; code comments state safe defaults are assumed),
- registers global index add/remove handlers,
- sends `MGMT_OP_READ_INDEX_LIST`.
- `read_index_list_complete` validates packet shape and loops controllers, calling `index_added` for each found index.

## 3.3 Kernel capability discovery

- `read_commands_complete` parses supported opcode/event tables from mgmt response.
- It maps specific opcodes/events to `kernel_features` bits.
- Later logic in this chunk consults those bits, e.g.:
- per-adapter connectable behavior (`KERNEL_CONN_CONTROL`),
- blocked-keys setup (`KERNEL_BLOCKED_KEYS_SUPPORTED`),
- exp-feature read gating (`KERNEL_EXP_FEATURES`).

## 3.4 Adapter shutdown/cleanup flow

- `adapter_shutdown` marks global `powering_down = true`, iterates live adapters, and for powered adapters:
- clears discoverable state,
- removes temporary devices,
- requests power-off (`MGMT_OP_SET_POWERED`, value `0x00`),
- increments `adapter_remaining`.
- If no powered adapters required shutdown (`adapter_remaining == 0`), it calls `btd_exit()` immediately.

- `adapter_cleanup` frees `adapter_list`, removes/unrefs adapters from `adapters`, unregisters/cancels global mgmt callbacks, unrefs `mgmt_primary`, and nulls globals.

## 4) Dependencies in this chunk

Internal/project dependencies (defined outside this slice):
- Adapter/object lifecycle: `btd_adapter_new`, `btd_adapter_lookup`, `btd_adapter_unref`, `adapter_remove`, `adapter_unregister`, `adapter_start`.
- Controller setup helpers: `set_dev_class`, `set_name`, `set_blocked_keys`, `set_mode`, `set_discoverable`, `clear_discoverable`, `remove_temporary_devices`.
- Exp feature machinery: `read_exp_features`, `exp_table`, `struct exp_pending`.
- Read-info completion path: `read_info_complete` (callback target for `MGMT_OP_READ_INFO`).
- Auth cleanup: `service_auth_cancel`.
- Process exit: `btd_exit`.

External/library dependencies:
- BlueZ mgmt API: `mgmt_new_default`, `mgmt_send`, `mgmt_register`, `mgmt_unregister_index`, `mgmt_cancel_index`, `mgmt_set_debug`, `mgmt_unref`, `mgmt_errstr`.
- GLib containers and utilities: `GList`, `GSList`, `GQueue`, `g_list_*`, `g_slist_*`, `g_queue_delete_link`, `g_free`.
- Endian/helpers/macros: `btohs`, `cpu_to_le16`, `get_le16`, `ARRAY_SIZE`, `MGMT_VERSION`.

## 5) Risks and edge cases visible in this slice

1. Potential size-safety issue in `btd_adapter_send_cmd_event_sync`.
- Local packet buffer has `uint8_t data[UINT8_MAX]`.
- `memcpy(pkt.data, param, length)` is guarded only by `if (length)`, with no visible `length <= UINT8_MAX` check in this function.
- If callers pass larger `length`, stack overwrite is possible unless upstream contracts prevent it.

2. `reset_adv_monitors` failure is non-fatal.
- On send failure it logs error and continues adapter bring-up.
- This can leave stale kernel advertising monitors, potentially causing behavior drift after daemon restart.

3. Cleanup robustness assumes initialized globals.
- `adapter_cleanup` unconditionally calls mgmt unregister/cancel/unref on `mgmt_primary`.
- If cleanup is invoked in unusual partial-init paths, null-safety depends on mgmt API semantics outside this slice.

4. Null-contract assumptions in helper APIs.
- `btd_adapter_has_exp_feature` and `btd_adapter_cancel_service_auth` do not null-check all nested fields (`adapter`, `adapter->exps`, `adapter->auths`).
- Correctness relies on callers passing fully initialized adapter objects.

5. Queue cancellation ownership ambiguity in `exp_complete`.
- If `pending->adapter` is null, function returns early without freeing `pending`.
- This may be intentional if cancellation path frees the object elsewhere, but that ownership is not provable within this chunk alone.

## 6) Unresolved cross-chunk references

The following symbols are used here but not defined in this byte range; their semantics must be confirmed in other chunks/files:

- `read_info_complete` (completion handler that continues adapter initialization).
- `read_exp_features` and lifecycle of `adapter->exp_pending` entries.
- `set_blocked_keys` return semantics and fallback behavior.
- `set_mode` async completion/error semantics for power/connectable/bondable updates.
- `adapter_start` side effects and readiness conditions.
- `adapter_unregister` vs `adapter_remove` teardown differences.
- `service_auth_cancel` ownership and free behavior.
- Global variable lifetimes and initial states: `mgmt_primary`, `adapter_list`, `adapters`, `kernel_features`, `adapter_remaining`, `powering_down`, `mgmt_version`, `mgmt_revision`.

## 7) Notable boundary observations

- Start boundary (`~line 10400`) is mid-comment/mid-function; the function prologue and exact callback registration context begin in prior chunk.
- End boundary matches file EOF at line `11049`; this chunk contains the terminal exported helper `btd_adapter_send_cmd_event_sync` implementation end.

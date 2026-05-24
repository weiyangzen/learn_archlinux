# Folder Research: sources/base-system/bluez/mesh

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 61
- Recursive files: 61
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/mesh/README`

- Status: `OK`
- Project-level note for the Bluetooth Mesh daemon build, runtime prerequisites, storage layout, and known platform constraints.
- - Build switch: `--enable-mesh`.

### `sources/base-system/bluez/mesh/agent.c`

- Status: `OK`
- Implements provisioning-agent request orchestration over D-Bus, including capability discovery and interactive OOB/public/private key prompts.
- - Core structs: `mesh_agent`, `agent_request`, `prov_action`, `oob_info`.

### `sources/base-system/bluez/mesh/agent.h`

- Status: `OK`
- Public API for provisioning-agent mediation between mesh core and app-provided D-Bus ProvisionAgent implementation.
- - `struct mesh_agent_prov_caps` stores URI hash, OOB flags/actions, pub/static support, sizes.

### `sources/base-system/bluez/mesh/appkey.c`

- Status: `OK`
- Maintains in-memory AppKey table, computes AIDs (`k4`), enforces net/app binding validity, and persists updates via mesh config backend.
- - `struct mesh_app_key` carries old/new keys and AIDs for KR transitions.

### `sources/base-system/bluez/mesh/appkey.h`

- Status: `OK`
- Declares application-key lifecycle APIs and list/export helpers used by config server and net/key management.
- - Capacity constant: `MAX_APP_KEYS` (currently hardcoded 32).

### `sources/base-system/bluez/mesh/bluetooth-mesh.conf`

- Status: `OK`
- D-Bus system-bus policy fragment for `org.bluez.mesh` service.
- - Root policy allows `user="root"` to own/send to `org.bluez.mesh`.

### `sources/base-system/bluez/mesh/bluetooth-mesh.service.in`

- Status: `OK`
- Systemd unit template for launching `bluetooth-meshd` as a D-Bus-activated service.
- - `Type=dbus`, `BusName=org.bluez.mesh`.

### `sources/base-system/bluez/mesh/cfgmod-server.c`

- Status: `OK`
- Implements the Bluetooth Mesh Configuration Server model receive handler and status message generation.
- - Dispatcher: `cfg_srv_pkt` parses opcode and validates message sizes.

### `sources/base-system/bluez/mesh/cfgmod.h`

- Status: `OK`
- Configuration model opcode constants and init entrypoint for Config Server integration.
- - Defines SIG model IDs: `CONFIG_SRV_MODEL`, `CONFIG_CLI_MODEL`.

### `sources/base-system/bluez/mesh/crypto.c`

- Status: `OK`
- Implements mesh cryptography: key derivation, nonce construction, network obfuscation, packet encryption/decryption, and CRC/FCS checks.
- - Core wrappers: `aes_ecb_one`, `aes_cmac_one`, `mesh_crypto_aes_ccm_encrypt/decrypt`.

### `sources/base-system/bluez/mesh/crypto.h`

- Status: `OK`
- Declares cryptographic primitives used across provisioning, network transport, key derivation, and packet encode/decode.
- - AES-CCM/CMAC APIs and KDFs: `k1/k2/k3/k4/s1`, identity/beacon/private/device helpers.

### `sources/base-system/bluez/mesh/dbus.c`

- Status: `OK`
- Implements mesh daemon D-Bus bootstrap and helper logic, including mesh error-to-D-Bus mapping and timeout-enforced RPC sending.
- - Global bus handle via `dbus_get_bus`.

### `sources/base-system/bluez/mesh/dbus.h`

- Status: `OK`
- Declares mesh daemon D-Bus utility surface for bus access, error mapping, payload helpers, and timeout-aware calls.
- - Constants: `BLUEZ_MESH_PATH`, `BLUEZ_MESH_SERVICE`, `DEFAULT_DBUS_TIMEOUT`.

### `sources/base-system/bluez/mesh/error.h`

- Status: `OK`
- Defines internal mesh error enumeration used across daemon logic and D-Bus error translation.
- - `enum mesh_error` values: `NONE`, `FAILED`, `NOT_AUTHORIZED`, `NOT_FOUND`, `INVALID_ARGS`, `IN_PROGRESS`, `BUSY`, `ALREADY_EXISTS`, `DOES_NOT_EXIST`, `CANCELED`, `NOT_IMPLEMENTED`.

### `sources/base-system/bluez/mesh/friend.c`

- Status: `OK`
- Implements Low Power Node (LPN) friendship negotiation, maintenance, polling response, clear/retry handling, and subscription list updates.
- - Tuning constants: relay window/cache/sublist sizes and response timing bounds.

### `sources/base-system/bluez/mesh/friend.h`

- Status: `OK`
- Declares friend-feature control opcodes and public friend-processing entrypoints.
- - Friend opcodes: request/inquiry/confirm/sub-list add/remove/negotiate/clear.

### `sources/base-system/bluez/mesh/keyring.c`

- Status: `OK`
- Implements filesystem-backed key storage (`net_keys`, `app_keys`, `dev_keys`) and D-Bus export formatting.
- - Directory constants: `/dev_keys`, `/app_keys`, `/net_keys` under node storage path.

### `sources/base-system/bluez/mesh/keyring.h`

- Status: `OK`
- Declares on-disk keyring structures and APIs for net/app/remote-device key persistence and export.
- - Persisted structs: `keyring_net_key` (phase + old/new key), `keyring_app_key` (bound net idx + old/new key).

### `sources/base-system/bluez/mesh/main.c`

- Status: `OK`
- Daemon entrypoint: parses CLI options, selects IO backend, initializes D-Bus + mesh core, and manages process lifecycle/signals.
- - CLI options: `--io`, `--storage`, `--config`, `--nodetach`, `--debug`, `--dbus-debug`.

### `sources/base-system/bluez/mesh/manager.c`

- Status: `OK`
- Implements `org.bluez.mesh.Management1` methods for provisioning workflows, scanning, and key lifecycle operations.
- - State structs: `prov_remote_data` (pending provisioning/reprovision) and `scan_req`.

### `sources/base-system/bluez/mesh/manager.h`

- Status: `OK`
- Minimal public manager interface for D-Bus registration and scan cancellation.
- - `manager_dbus_init(struct l_dbus *)`

### `sources/base-system/bluez/mesh/mesh-config-json.c`

- Status: `OK`
- JSON-backed persistence engine for mesh node configuration (`node.json`), including load/parse/validate, incremental updates, atomic save strategy, and node directory lifecycle.
- - Core state: `struct mesh_config` holds JSON object, node path, uuid, write cache state, pending idle saves.

### `sources/base-system/bluez/mesh/mesh-config.h`

- Status: `OK`
- Defines mesh configuration data model structs and public persistence API used by runtime components.
- - Struct graph: node -> elements -> models, plus net/app keys, comp pages, modes, publish/subscription state.

### `sources/base-system/bluez/mesh/mesh-defs.h`

- Status: `OK`
- Central constants/macros for mesh addressing, feature modes, key phases, status codes, packet limits, and index bounds.
- - Address classes and predicates: `IS_UNICAST`, `IS_GROUP`, `IS_VIRTUAL`, etc.

### `sources/base-system/bluez/mesh/mesh-io-api.h`

- Status: `OK`
- Defines backend IO vtable and shared registration structures for mesh radio transport adapters.
- - Function pointer types: init/destroy/caps/send/register/deregister/cancel.

### `sources/base-system/bluez/mesh/mesh-io-generic.c`

- Status: `OK`
- Raw HCI user-channel backend for mesh IO: receives LE advertising data, schedules TX bursts, manages scan mode, and handles TX cancellation.
- - Private state: `mesh_io_private` with HCI handle, tx queue/timeout, active scan flag.

### `sources/base-system/bluez/mesh/mesh-io-generic.h`

- Status: `OK`
- Exports the generic/raw-HCI mesh IO backend symbol.
- - `extern const struct mesh_io_api mesh_io_generic;`

### `sources/base-system/bluez/mesh/mesh-io-mgmt.c`

- Status: `OK`
- Implements the `MESH_IO_TYPE_MGMT` backend that uses Linux Bluetooth MGMT sockets/events for mesh advertising RX/TX. It is the production-oriented IO path when kernel mesh support is available.
- - `struct mesh_io_private`: backend runtime state (MGMT registrations, TX queue, duplicate filter queue, selected HCI send index).

### `sources/base-system/bluez/mesh/mesh-io-mgmt.h`

- Status: `OK`
- Declares the MGMT mesh IO backend API object.
- - `extern const struct mesh_io_api mesh_io_mgmt;`

### `sources/base-system/bluez/mesh/mesh-io-unit.c`

- Status: `OK`
- Implements `MESH_IO_TYPE_UNIT_TEST`, a local Unix datagram socket based IO backend used for controlled testing rather than controller hardware.
- - `struct mesh_io_private`: socket fd, `l_io` watcher, local RX/TX queues, dbus unique-name cache.

### `sources/base-system/bluez/mesh/mesh-io-unit.h`

- Status: `OK`
- Declares the unit-test mesh IO backend API object.
- - `extern const struct mesh_io_api mesh_io_unit;`

### `sources/base-system/bluez/mesh/mesh-io.c`

- Status: `OK`
- Core mesh IO facade that owns the single active IO instance, chooses backend API (`mgmt`, `generic`, `unit`), and provides common callback registration/send/cancel wrappers.
- - `table[]`: maps `enum mesh_io_type` to backend API objects.

### `sources/base-system/bluez/mesh/mesh-io.h`

- Status: `OK`
- Public mesh IO interface/types shared by mesh core and network/model layers.
- - `enum mesh_io_type`: backend choices (`UNIT_TEST`, `AUTO`, `MGMT`, `GENERIC`).

### `sources/base-system/bluez/mesh/mesh-main.conf`

- Status: `OK`
- Default configuration template for `meshd` global mesh behavior (`[General]` section).
- - `Beacon` (default true): default secure beacon behavior for local nodes.

### `sources/base-system/bluez/mesh/mesh-mgmt.c`

- Status: `OK`
- Wrapper around BlueZ MGMT control channel for controller discovery and mesh feature probing.
- - `struct mesh_controler`: tracks per-HCI index, mesh support, power status.

### `sources/base-system/bluez/mesh/mesh-mgmt.h`

- Status: `OK`
- Header for mesh MGMT controller discovery and command/notification wrapper API.
- - `mesh_mgmt_read_info_func_t`: callback signature for controller availability updates.

### `sources/base-system/bluez/mesh/mesh.c`

- Status: `OK`
- Top-level mesh daemon orchestration: initialization, settings parsing, DBus Network1 API handling, provisioning/join/create/import workflows, and global cleanup.
- - `struct bt_mesh mesh`: global runtime settings/state (IO, feature defaults, provisioning timeout, CRPL, etc.).

### `sources/base-system/bluez/mesh/mesh.h`

- Status: `OK`
- Public daemon-level mesh interface and DBus interface name constants.
- - DBus names: `MESH_NETWORK_INTERFACE`, `MESH_NODE_INTERFACE`, `MESH_ELEMENT_INTERFACE`, etc.

### `sources/base-system/bluez/mesh/model.c`

- Status: `OK`
- Implements mesh access/model layer logic: model registry, appkey bindings, subscriptions (group/virtual), publication state, opcode encode/decode, and inbound/outbound access message handling.
- - `struct mesh_model`: per-model runtime (callbacks, bindings, subs, virtual subs, publication config).

### `sources/base-system/bluez/mesh/model.h`

- Status: `OK`
- Declares model-layer constants, callback interfaces, publication struct, and model management APIs.
- - Limits: `MAX_MODEL_BINDINGS`, `MAX_MODEL_SUBS`.

### `sources/base-system/bluez/mesh/net-keys.c`

- Status: `OK`
- Manages network/friend key material, packet encrypt/decrypt lookup, and secure/private beacon compose/verify plus adaptive beacon scheduling.
- - `struct net_key`: keyset material (`nid`, enc/prv keys, snb/pvt keys, net_id), beacon state, refs.

### `sources/base-system/bluez/mesh/net-keys.h`

- Status: `OK`
- Header for net key and beacon management interfaces/constants.
- - Beacon constants: `BEACON_TYPE_SNB`, `BEACON_TYPE_MPB`, `BEACON_LEN_*`, `KEY_REFRESH`, `IV_INDEX_UPDATE`.

### `sources/base-system/bluez/mesh/net.c`

- Status: `OK`
- Implements mesh network layer core: subnet/key management, IV update/key refresh procedures, replay/message cache, segmentation/reassembly, friend queueing, heartbeat pub/sub, RX parse/decrypt/dispatch, and relaying.
- - `struct mesh_net`: central per-node network state (subnets, friends, sar queues, caches, IV/seq/relay settings).

### `sources/base-system/bluez/mesh/net.h`

- Status: `OK`
- Primary network-layer header: protocol bitfield macros, friend/message structs, heartbeat structs, and exported network APIs.
- - Packet header macros: segmentation/key/opcode/relay/SZMIC masks and shifts (`SEG_HDR_SHIFT`, `KEY_HDR_SHIFT`, `SEQ_ZERO_HDR_SHIFT`, etc.).

### `sources/base-system/bluez/mesh/node.c`

- Status: `OK`
- `node.c` is the core lifecycle and control-plane implementation for BlueZ mesh nodes. It owns node creation/loading, D-Bus attach/join/import/create workflows, local model setup, persistent config synchronization, and...
- - `struct mesh_node`: canonical in-memory node object (network pointer, composition/elements, owner/app paths, keys/tokens, feature modes, sequence state).

### `sources/base-system/bluez/mesh/node.h`

- Status: `OK`
- `node.h` defines the mesh node public API used across the BlueZ mesh daemon for node lookup, lifecycle operations, persistence coordination, mode/config accessors, and app attach/join flows.
- - Forward declarations: `mesh_node`, `mesh_net`, `mesh_io`, `mesh_agent`, `mesh_config`, `mesh_prov_node_info`.

### `sources/base-system/bluez/mesh/org.bluez.mesh.service`

- Status: `OK`
- `org.bluez.mesh.service` is the D-Bus service activation descriptor for `org.bluez.mesh`.
- - `[D-BUS Service]`

### `sources/base-system/bluez/mesh/pb-adv.c`

- Status: `OK`
- `pb-adv.c` implements PB-ADV transport for mesh provisioning over advertising, including link establishment, segmentation/reassembly, ACK/close handling, and optional local loopback between complementary sessions.
- - `struct pb_adv_session`: per-link state (callbacks, transaction counters, SAR buffers, link_id, UUID, timeout, role).

### `sources/base-system/bluez/mesh/pb-adv.h`

- Status: `OK`
- `pb-adv.h` exposes the PB-ADV transport registration API for provisioning users.
- - `pb_adv_reg(bool initiator, mesh_prov_open_func_t open_cb, mesh_prov_close_func_t close_cb, mesh_prov_receive_func_t rx_cb, mesh_prov_ack_func_t ack_cb, const uint8_t *uuid, void *user_data)`

### `sources/base-system/bluez/mesh/prov-acceptor.c`

- Status: `OK`
- `prov-acceptor.c` implements the provisioning acceptor (device side) state machine, from unprovisioned beaconing/link setup through cryptographic confirmation, provisioning data decrypt, and completion callback report...
- - Global singleton: `static struct mesh_prov_acceptor *prov`.

### `sources/base-system/bluez/mesh/prov-initiator.c`

- Status: `OK`
- `prov-initiator.c` implements the provisioning initiator (provisioner side) state machine and remote-provisioning client message handling, including OOB selection/auth, provisioning data encryption, and completion han...
- - Global singleton: `static struct mesh_prov_initiator *prov`.

### `sources/base-system/bluez/mesh/prov.h`

- Status: `OK`
- `prov.h` defines shared provisioning transport callback contracts and packed PDU structures used by initiator/acceptor transport integration code.
- - Callback typedefs:

### `sources/base-system/bluez/mesh/provision.h`

- Status: `OK`
- `provision.h` defines provisioning protocol constants (opcodes/error codes/actions/transports), shared node-info structures, and initiator/acceptor public APIs.
- - Message opcode constants: `PROV_INVITE`..`PROV_FAILED`, `PROV_NONE`.

### `sources/base-system/bluez/mesh/prv-beacon.h`

- Status: `OK`
- `prv-beacon.h` defines private beacon model IDs/opcodes and exposes private beacon server initialization.
- - Model IDs:

### `sources/base-system/bluez/mesh/prvbeac-server.c`

- Status: `OK`
- `prvbeac-server.c` implements the private beacon server model receive handler and registration.
- - Receive handler: `prvbec_srv_pkt(...)`.

### `sources/base-system/bluez/mesh/remprv-server.c`

- Status: `OK`
- `remprv-server.c` implements the Remote Provisioning Server model, including remote scan orchestration, remote link open/close/state handling, and PDU tunneling between client model messages and provisioning transport...
- - Core state singletons:

### `sources/base-system/bluez/mesh/remprv.h`

- Status: `OK`
- `remprv.h` declares Remote Provisioning model identifiers, state/error/opcode constants, scan queue limits, and server/client initialization APIs.
- - Model IDs:

### `sources/base-system/bluez/mesh/rpl.c`

- Status: `OK`
- `rpl.c` manages persistent Replay Protection List (RPL) storage for mesh nodes, storing per-source sequence/IV data on disk and loading/cleaning it across IV updates.
- - Storage root suffix: `static const char *rpl_dir = "/rpl"`.

### `sources/base-system/bluez/mesh/rpl.h`

- Status: `OK`
- `rpl.h` declares the minimal Replay Protection List persistence API and entry struct used by mesh node/network code.
- - `struct mesh_rpl { uint32_t iv_index; uint32_t seq; uint16_t src; }`

### `sources/base-system/bluez/mesh/util.c`

- Status: `OK`
- `util.c` provides common utility helpers for mesh daemon modules: packet debug logging, timestamping, hex conversion, directory creation/deletion, and optional basename compatibility.
- - Debug control:

### `sources/base-system/bluez/mesh/util.h`

- Status: `OK`
- `util.h` declares mesh utility helpers shared across modules.
- - Time/encoding/log helpers:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

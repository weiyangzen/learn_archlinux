# Folder Research: sources/base-system/bluez/tools/mesh-gatt

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 23
- Recursive files: 23
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/tools/mesh-gatt/README`

- Status: `OK`
- Introduces `meshctl` as a BlueZ GATT-based Bluetooth Mesh provisioner tool, build switch (`--enable-mesh`), and expected JSON configuration files.
- - Requires two JSON inputs: `local_node.json` and `prov_db.json`.

### `sources/base-system/bluez/tools/mesh-gatt/config-client.c`

- Status: `OK`
- Implements local Configuration Client model behavior and CLI submenu for configuring remote/local mesh nodes.
- - RX handler: `client_msg_recvd` processes many `OP_CONFIG_*`/`OP_MODEL_*` statuses.

### `sources/base-system/bluez/tools/mesh-gatt/config-server.c`

- Status: `OK`
- Implements minimal local Configuration Server model receive path for selected config opcodes.
- - Main handler: `server_msg_recvd` supports `DEFAULT_TTL_GET/SET` and `MODEL_PUB_SET`.

### `sources/base-system/bluez/tools/mesh-gatt/crypto.c`

- Status: `OK`
- Provides concrete cryptographic implementation for mesh-gatt, built on Linux `AF_ALG` sockets for AES-ECB, AES-CMAC, and mesh-specific CCM/KDF flows.
- - Kernel crypto setup helpers: `aes_ecb_setup`, `aes_cmac_setup`, `alg_new`, `alg_encrypt`.

### `sources/base-system/bluez/tools/mesh-gatt/crypto.h`

- Status: `OK`
- Declares Bluetooth Mesh cryptographic primitives: CCM, CMAC, key derivation (`k1`/`k2`/`k3`/`k4`), nonce generation, packet encode/decode, and identity/beacon helpers.
- - High-traffic APIs: `mesh_crypto_packet_encode/decode`, `mesh_crypto_application_encrypt/decrypt`, `mesh_crypto_network_encrypt/decrypt`.

### `sources/base-system/bluez/tools/mesh-gatt/gatt.c`

- Status: `OK`
- Implements mesh GATT transport over BlueZ DBus characteristics, including SAR framing, `AcquireWrite/AcquireNotify`, socket I/O, and dispatch into provisioning/network decoders.
- - Core globals: `write_io/write_mtu`, `notify_io/notify_mtu`.

### `sources/base-system/bluez/tools/mesh-gatt/gatt.h`

- Status: `OK`
- Defines GATT framing constants and API for packet segmentation/reassembly and DBus-based characteristic I/O.
- - `MAX_GATT_SIZE` sized for provisioning public key payloads.

### `sources/base-system/bluez/tools/mesh-gatt/keys.h`

- Status: `OK`
- Public key-management interface for app/net keys and key-refresh phase state.
- - KR phase constants: `KR_PHASE_NONE`, `KR_PHASE_ONE`, `KR_PHASE_TWO`, `KR_PHASE_INVALID`.

### `sources/base-system/bluez/tools/mesh-gatt/local_node.json`

- Status: `OK`
- Sample/default local node description including composition and local configuration state.
- - Contains `netKeys`, `appKeys`, `IVindex`, `IVupdate`, and `sequenceNumber` fields.

### `sources/base-system/bluez/tools/mesh-gatt/mesh-net.h`

- Status: `OK`
- Protocol constants and bitfield macros for Bluetooth Mesh proxy, network, transport, addressing, and status code handling.
- - Proxy types: `PROXY_NETWORK_PDU`, `PROXY_MESH_BEACON`, `PROXY_CONFIG_PDU`, `PROXY_PROVISIONING_PDU`.

### `sources/base-system/bluez/tools/mesh-gatt/net.c`

- Status: `OK`
- Implements mesh network transport engine: key store, beacon processing, address pool management, segmentation/reassembly (SAR), encryption/decryption, proxy filter setup, and outbound packet scheduling.
- - Global state: `struct mesh_net net` with IV/SEQ, proxy session, queues (`sar_in`, `msg_out`, `pkt_out`), and destination filter set.

### `sources/base-system/bluez/tools/mesh-gatt/net.h`

- Status: `OK`
- Public interface for mesh network/session lifecycle, state getters/setters, address allocation, and packet transmission.
- - Session APIs: `net_session_open`, `net_session_close`, `net_data_ready`.

### `sources/base-system/bluez/tools/mesh-gatt/node.c`

- Status: `OK`
- Manages in-memory mesh node topology/state, local node registration, model callback binding, and local inbound model dispatch.
- - Core structs: `mesh_node`, `mesh_element`, `mesh_model` with bindings/subscriptions/publication.

### `sources/base-system/bluez/tools/mesh-gatt/node.h`

- Status: `OK`
- Declares mesh node model/state structures and APIs for node registry, composition, model bindings/subscriptions, and local model callbacks.
- - Action enums: `ACTION_ADD`, `ACTION_UPDATE`, `ACTION_DELETE`.

### `sources/base-system/bluez/tools/mesh-gatt/onoff-model.c`

- Status: `OK`
- Implements Generic OnOff client model CLI and receive handler for testing/controlling remote on/off state.
- - State: `trans_id`, `onoff_app_idx`, `target`.

### `sources/base-system/bluez/tools/mesh-gatt/onoff-model.h`

- Status: `OK`
- Declares Generic OnOff model IDs, opcodes, and local helper entry points.
- - Model IDs: `GENERIC_ONOFF_SERVER_MODEL_ID` (`0x1000`), `GENERIC_ONOFF_CLIENT_MODEL_ID` (`0x1001`).

### `sources/base-system/bluez/tools/mesh-gatt/prov-db.c`

- Status: `OK`
- Implements JSON-backed persistence for mesh database and local node file: key material, composition, configuration, addresses, IV/SEQ, and model config fields.
- - File I/O: `prov_file_read`, `prov_file_write` with global filenames.

### `sources/base-system/bluez/tools/mesh-gatt/prov-db.h`

- Status: `OK`
- Declares persistence APIs for provisioning database and local-node JSON state synchronization.
- - Read/display: `prov_db_read`, `prov_db_read_local_node`, `prov_db_show`.

### `sources/base-system/bluez/tools/mesh-gatt/prov.c`

- Status: `OK`
- Implements provisioning protocol state machine over proxy provisioning PDUs, including capability negotiation, ECDH, OOB flow, confirmation, encrypted provisioning data, and completion.
- - State container: `struct prov_data` (keys, salts, randoms, addresses, callbacks).

### `sources/base-system/bluez/tools/mesh-gatt/prov.h`

- Status: `OK`
- Provisioning protocol public interface for session open, PDU ingestion, completion, and security-level control.
- - `provision_done_cb` callback signature.

### `sources/base-system/bluez/tools/mesh-gatt/prov_db.json`

- Status: `OK`
- Sample global provisioning database containing mesh-wide IV state, network/app keys, and provisioner address range.
- - Includes concrete `netKeys` and `appKeys` with embedded key material.

### `sources/base-system/bluez/tools/mesh-gatt/util.c`

- Status: `OK`
- Implements shared helpers for shell prompt updates, byte printing, hex conversion, opcode encode/decode, status strings, publication formatting, and 256-bit byte-order swapping.
- - Conversion helpers: `str2hex`, `hex2str`.

### `sources/base-system/bluez/tools/mesh-gatt/util.h`

- Status: `OK`
- Utility API declarations for formatting, hex conversion, opcode encoding/decoding, status text, publication printing, and byte swapping.
- - Conversion helpers: `str2hex`, `hex2str`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

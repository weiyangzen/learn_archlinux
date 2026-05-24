# Folder Research: sources/base-system/bluez/tools/mesh

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 15
- Recursive files: 15
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/tools/mesh/README`

- Status: `OK`
- Project-facing usage note for `mesh-cfgclient` (BlueZ PB-ADV mesh provisioner/configuration client). It documents build prerequisite, startup options, and config file behavior.
- - Build flag: `--enable-mesh` enables mesh tools including `mesh-cfgclient`.

### `sources/base-system/bluez/tools/mesh/agent.c`

- Status: `OK`
- Implements interactive OOB (out-of-band) agent I/O for mesh provisioning/config flows: prompts user for hexadecimal/decimal/ASCII input and reports responses back through callback hooks.
- - `struct input_request pending_request`: single global request state machine.

### `sources/base-system/bluez/tools/mesh/agent.h`

- Status: `OK`
- Defines the mesh-agent OOB input/output API and request type model consumed by mesh tooling.
- - Limits: `MAX_HEXADECIMAL_OOB_LEN`, `DECIMAL_OOB_LEN`, `MAX_ASCII_OOB_LEN`.

### `sources/base-system/bluez/tools/mesh/cfgcli.c`

- Status: `OK`
- Implements BlueZ mesh Configuration Client model command processor and CLI submenu. It builds/sends config opcodes, tracks pending responses/timeouts, parses incoming status messages, and persists resulting state to t...
- - Core command metadata:

### `sources/base-system/bluez/tools/mesh/cfgcli.h`

- Status: `OK`
- Declares initialization and lifecycle API for the mesh configuration client module and shared callback types for key send/remove-node integration.
- - `struct mesh_group` (address + 128-bit label).

### `sources/base-system/bluez/tools/mesh/config-model.h`

- Status: `OK`
- Holds configuration model constants: SIG model IDs and opcode assignments used by config server/client tooling.
- - Model IDs:

### `sources/base-system/bluez/tools/mesh/keys.c`

- Status: `OK`
- Maintains in-memory relationship between NetKeys and bound AppKeys (including key refresh phase) and syncs selected updates to persistent mesh DB.
- - `struct net_key { app_keys queue, idx, phase }`.

### `sources/base-system/bluez/tools/mesh/keys.h`

- Status: `OK`
- Public header for mesh key index/phase bookkeeping and key-binding lookup.
- - Net key lifecycle and phase APIs.

### `sources/base-system/bluez/tools/mesh/mesh-db.c`

- Status: `OK`
- Implements persistent JSON mesh configuration database lifecycle: create/load/save, node/key/group updates, composition ingestion, rejected-address tracking, and export formatting.
- - Persistent state:

### `sources/base-system/bluez/tools/mesh/mesh-db.h`

- Status: `OK`
- Declares full persistence API used by mesh tooling for creating/loading/updating/exporting mesh configuration DB content.
- - DB lifecycle: `mesh_db_create`, `mesh_db_load`.

### `sources/base-system/bluez/tools/mesh/model.h`

- Status: `OK`
- Defines generic model abstraction used by mesh tool components to register send/receive/bind/publication behavior.
- - `VENDOR_ID_INVALID` marker.

### `sources/base-system/bluez/tools/mesh/remote.c`

- Status: `OK`
- Tracks remote mesh node runtime state in memory: address ranges, element/model composition, associated keys, key-refresh flags, and recently rejected addresses.
- - `struct remote_node`: primary unicast, element count, per-element model queues, net/app key queues, composition-known flag, UUID.

### `sources/base-system/bluez/tools/mesh/remote.h`

- Status: `OK`
- Declares remote-node state management API for mesh-cfgclient tooling.
- - Remote iteration callback: `remote_foreach_t(user_data, dst, model)`.

### `sources/base-system/bluez/tools/mesh/util.c`

- Status: `OK`
- Utility helpers for mesh CLI/model code: prompt formatting, opcode encode/decode, status text mapping, byte-swap helper, and SIG model name lookup.
- - `set_menu_prompt(name, id)` for contextual shell prompt.

### `sources/base-system/bluez/tools/mesh/util.h`

- Status: `OK`
- Public declarations for shared mesh CLI utilities used across the tool modules.
- - Prompt helper: `set_menu_prompt`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

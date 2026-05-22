# Research: sources/base-system/bluez/tools/mesh-gatt/prov-db.c

## Purpose
Implements JSON-backed persistence for mesh database and local node file: key material, composition, configuration, addresses, IV/SEQ, and model config fields.

## Important Symbols / Config
- File I/O: `prov_file_read`, `prov_file_write` with global filenames.
- Parsing pipeline: `read_json_db` -> key loading, unicast ranges, provisioned nodes, local node parse.
- Node/config mutation writers: key lists, bindings/subscriptions, publication, TTL, IV/SEQ updates.
- Composition translation both directions: parse JSON into `node.c` and serialize from raw composition payload.

## Dependencies
- `json-c`, node/net/key/crypto modules, GLib containers.

## Integration Role
Durable state layer ensuring runtime mesh state survives restarts and remains operator-visible.

## Risks
- Uses nonstandard `fopen(..., "wr")` mode and permissive error handling paths.
- Multiple partial writes can cause consistency gaps if process exits mid-update.
- Implicit schema assumptions and weak validation for malformed files.

## Study Notes
This file is the best place to audit persistence correctness and schema compatibility.

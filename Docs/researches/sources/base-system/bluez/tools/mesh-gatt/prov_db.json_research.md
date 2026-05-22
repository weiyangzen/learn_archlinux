# Research: sources/base-system/bluez/tools/mesh-gatt/prov_db.json

## Purpose
Sample global provisioning database containing mesh-wide IV state, network/app keys, and provisioner address range.

## Important Symbols / Config
- Includes concrete `netKeys` and `appKeys` with embedded key material.
- Provisioner entry assigns unicast range `0x0100`-`0x7fff` and provisioner unicast `0x0077`.

## Dependencies
- Parsed by `prov_db_read` and consumed by key/address allocators in `net.c` and node loaders in `prov-db.c`.

## Integration Role
Initial source of key cache, IV/update flags, and address pool for provisioning operations.

## Risks
- Contains plaintext cryptographic keys; unsafe for production repositories.
- File ends with a trailing comma before closing brace (non-strict JSON risk, parser-dependent).

## Study Notes
Great for deterministic local testing, but key secrecy and JSON strictness should be hardened.

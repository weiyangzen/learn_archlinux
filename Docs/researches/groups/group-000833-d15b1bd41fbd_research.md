# Group Research Trace: group-000833-d15b1bd41fbd

## Scope Summary
This group covers the BlueZ `tools/mesh-gatt` stack: transport (`gatt.c`), network/security (`net.c`, `crypto.c`), node/model state (`node.c`), provisioning protocol (`prov.c`), persistence (`prov-db.c`), configuration/onoff models, and sample JSON state files.

## Cross-File Integration Highlights
- `gatt.c` bridges DBus characteristic sockets to provisioning/network decoders.
- `net.c` is the runtime protocol core and also implements `keys.h` APIs.
- `node.c` is the in-memory topology/model dispatch hub consumed by config/provisioning/net.
- `prov-db.c` persists and reloads runtime state from JSON files.
- `prov.c` drives provisioning state machine and cryptographic key derivations.

## Per-File Research Docs
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/README_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/config-client.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/config-server.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/crypto.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/crypto.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/gatt.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/gatt.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/keys.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/local_node.json_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/mesh-net.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/net.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/net.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/node.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/node.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/onoff-model.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/onoff-model.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/prov-db.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/prov-db.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/prov.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/prov.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/prov_db.json_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/util.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh-gatt/util.h_research.md`

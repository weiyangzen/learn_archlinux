# Group Research Trace: group-000788-d37a4f11323a (worker slot 13)

## Group summary
This group covers BlueZ mesh daemon core subsystems in `sources/base-system/bluez/mesh`: provisioning-agent mediation, configuration server opcode handling, crypto pipeline, friend feature state machine, keyring persistence, management D-Bus control plane, JSON configuration backend, and generic raw-HCI IO backend.

## Key integration themes
- Control-plane entrypoints (`manager.c`, `cfgmod-server.c`) mutate runtime state and immediately persist through config/keyring backends.
- Crypto and defs headers provide protocol-critical shared primitives/constants used across transport and provisioning.
- D-Bus helpers and service/policy files define how external applications can safely interact with daemon interfaces.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/mesh/README_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/agent.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/agent.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/appkey.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/appkey.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/bluetooth-mesh.conf_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/bluetooth-mesh.service.in_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/cfgmod-server.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/cfgmod.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/crypto.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/crypto.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/dbus.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/dbus.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/error.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/friend.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/friend.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/keyring.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/keyring.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/main.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/manager.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/manager.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/mesh-config-json.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/mesh-config.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/mesh-defs.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/mesh-io-api.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/mesh-io-generic.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/mesh-io-generic.h_research.md`

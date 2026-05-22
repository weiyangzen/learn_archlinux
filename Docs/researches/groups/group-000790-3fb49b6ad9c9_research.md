## Group Summary
Group `group-000790-3fb49b6ad9c9` covers BlueZ mesh node/provisioning internals centered on:
- node lifecycle and D-Bus API exposure (`node.c/.h`),
- provisioning transports/state machines (`pb-adv`, `prov-acceptor`, `prov-initiator`, `prov/provision` headers),
- remote provisioning model server/client contracts (`remprv*`),
- private beacon server model (`prv-beacon*`, `prvbeac-server.c`),
- replay protection persistence (`rpl*`),
- shared utilities and service activation glue (`util*`, `org.bluez.mesh.service`).

The codebase segment is highly stateful, callback-driven, and mostly singleton-based in provisioning/remote-provisioning paths. Major integration risks are state-transition coupling, timeout/cleanup ordering, and persistence consistency across node refresh and attach flows.

## Generated Per-File Research Docs
- `Docs/researches/sources/base-system/bluez/mesh/node.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/node.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/org.bluez.mesh.service_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/pb-adv.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/pb-adv.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/prov-acceptor.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/prov-initiator.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/prov.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/provision.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/prv-beacon.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/prvbeac-server.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/remprv-server.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/remprv.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/rpl.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/rpl.h_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/util.c_research.md`
- `Docs/researches/sources/base-system/bluez/mesh/util.h_research.md`


# Group Research Trace: group-000832-b19a4f040dcc

## Scope Summary
Reviewed 15 manifest files under `sources/base-system/bluez/tools/mesh` (README + headers + C modules). The group centers on BlueZ mesh configuration-client tooling with three major layers:
- CLI/protocol orchestration (`cfgcli.c`, `config-model.h`, `model.h`)
- Runtime state caches (`remote.c`, `keys.c`, `agent.c`, `util.c`)
- Persistent JSON CDB handling (`mesh-db.c`/`.h`)

Main integration pattern: config responses are parsed in `cfgcli.c`, reflected into in-memory queues (`remote`/`keys`), then persisted via `mesh-db` APIs.

## Per-File Docs Written
- `Docs/researches/sources/base-system/bluez/tools/mesh/README_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/agent.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/agent.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/cfgcli.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/cfgcli.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/config-model.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/keys.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/keys.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/mesh-db.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/mesh-db.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/model.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/remote.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/remote.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/util.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mesh/util.h_research.md`

## Notes
- All manifest files were readable text files; no binary/unreadable provenance reports were required.
- Output paths preserve full source tree shape under `Docs/researches/`.

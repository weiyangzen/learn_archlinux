# Group Research Trace: group-000797-8eb59f2b8095

- Scope: BlueZ peripheral runtime subset under `sources/base-system/bluez/peripheral/`.
- Coverage summary:
  - Controller attach path (`attach.*`) for UART BR/EDR setup.
  - EFI variable persistence (`efivars.*`) for static BLE address retention.
  - GAP/mgmt orchestrator (`gap.*`) configuring adapter, security, and advertising.
  - GATT ATT server (`gatt.*`) accepting LE peers and exposing local services.
  - Logging FD wrapper (`log.*`) and top-level process orchestration (`main.c`).
- Cross-cutting observations:
  - Design assumes embedded/init use case with global singletons and fixed device paths.
  - Multiple areas rely on permissive error handling (log and continue), which favors boot resilience over strict fail-fast semantics.
  - Notable correctness risks include command parsing/indexing in `gap.c` and name-length handling in `gatt.c`.

Per-file research docs written:
- `Docs/researches/sources/base-system/bluez/peripheral/attach.c_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/attach.h_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/efivars.c_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/efivars.h_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/gap.c_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/gap.h_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/gatt.c_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/gatt.h_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/log.c_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/log.h_research.md`
- `Docs/researches/sources/base-system/bluez/peripheral/main.c_research.md`

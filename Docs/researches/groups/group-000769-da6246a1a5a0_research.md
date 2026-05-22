# Group Research: group-000769-da6246a1a5a0

## Scope summary
This group covers BlueZ `client/btpclient` components implementing a BTP test daemon (`btpclient`), its interactive controller (`btpclientctl`), and modular BTP services for CORE, GAP, GATT, and BAP.

## Architecture snapshot
- `btpclient.c` is the central runtime and D-Bus object cache.
- `core.c` controls dynamic registration/unregistration of service modules.
- `gap.c` maps broad GAP control + eventing over BlueZ D-Bus and is the largest behavior surface.
- `gatt.c` and `bap.c` provide narrower protocol bridges based on cached objects/state.
- `btpclientctl.c` is a CLI-side transport peer and protocol inspector.

## Cross-cutting risks observed
- Several async callbacks rely on optimistic state/pointer lifetimes.
- Some queue removal and pointer-type mismatches suggest potential stale entries/leaks.
- Robustness against malformed/partial input is uneven (especially socket packet parsing in control tool).

## Per-file research docs
- `Docs/researches/sources/base-system/bluez/client/btpclient/bap.c_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/bap.h_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/btpclient.c_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/btpclient.h_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/btpclientctl.c_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/core.c_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/core.h_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/gap.c_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/gap.h_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/gatt.c_research.md`
- `Docs/researches/sources/base-system/bluez/client/btpclient/gatt.h_research.md`

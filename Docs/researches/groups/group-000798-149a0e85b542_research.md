# Group Research Trace: `group-000798-149a0e85b542`

## Scope summary
Reviewed six BlueZ plugin source files under `sources/base-system/bluez/plugins`:
- Admin policy enforcement (`admin.c`)
- Legacy PIN autopairing heuristics (`autopair.c`)
- Hostname/chassis propagation to adapters (`hostname.c`)
- neard NFC handover agent integration (`neard.c`)
- Connection/reconnection policy engine (`policy.c`)
- Sixaxis/DS4 cable pairing workflow (`sixaxis.c`)

Common themes across the group:
- Deep coupling to BlueZ adapter/device/service core APIs.
- Heavy event-driven behavior through D-Bus and GLib main loop callbacks.
- Reliability/security tradeoffs for compatibility (auto-PIN, reconnect policy, cable pairing automation).

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/plugins/admin.c_research.md`
- `Docs/researches/sources/base-system/bluez/plugins/autopair.c_research.md`
- `Docs/researches/sources/base-system/bluez/plugins/hostname.c_research.md`
- `Docs/researches/sources/base-system/bluez/plugins/neard.c_research.md`
- `Docs/researches/sources/base-system/bluez/plugins/policy.c_research.md`
- `Docs/researches/sources/base-system/bluez/plugins/sixaxis.c_research.md`

## Notable cross-file risks observed
- Lifetime/cleanup complexity in async callbacks appears repeatedly (notably a use-after-free hazard in `neard.c` registration callback).
- Global/static state is common in plugin files, which can constrain multi-adapter behavior and complicate teardown assumptions.
- Several heuristics are intentionally permissive for UX compatibility, which may reduce security or determinism.

# Group Research Trace: `group-000783-ccab221f1222`

## Group Summary
This group covers BlueZ `gdbus` helper internals for both service and client sides:
- Service path: object/interface registry, introspection, Properties/ObjectManager handling, and privilege gating (`object.c`, `polkit.c`, `mainloop.c`).
- Client path: remote service watches, ObjectManager-driven proxy graph, property cache and async operations (`client.c`, `watch.c`).
- Shared contract: exported API/types/macros in `gdbus.h`.

Cross-cutting themes include GLib mainloop integration, explicit signature validation, heavy async callback/state handling, and runtime feature gating for experimental/testing symbols.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/gdbus/client.c_research.md`
- `Docs/researches/sources/base-system/bluez/gdbus/gdbus.h_research.md`
- `Docs/researches/sources/base-system/bluez/gdbus/mainloop.c_research.md`
- `Docs/researches/sources/base-system/bluez/gdbus/object.c_research.md`
- `Docs/researches/sources/base-system/bluez/gdbus/polkit.c_research.md`
- `Docs/researches/sources/base-system/bluez/gdbus/watch.c_research.md`

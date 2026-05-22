# Group Research: group-000796-edf47cc39086

## Scope summary
This group covers `sources/base-system/bluez/obexd/src` core daemon pieces for BlueZ OBEX: process bootstrap, DBus management, protocol engine, plugin framework, service/transport registries, MIME dispatching, and activation/policy config templates.

## Architectural takeaways
- `main.c` orchestrates lifecycle and option policy, then delegates to manager/plugin/server/client subsystems.
- `obex.c` is the protocol data plane, routing each OBEX operation through selected service and MIME drivers with async suspend/resume behavior.
- `manager.c` is the D-Bus control plane exposing transfer/session objects and authorization via an external agent.
- `service.c` and `transport.c` are plugin-facing registries used by `server.c` to instantiate runtime listener combinations.
- `plugin.c` drives extension loading from generated built-ins and optional external `.so` modules.

## Cross-cutting risks noted
- Async and reentrancy complexity in transfer authorization and EAGAIN-driven streaming paths.
- Heavy dependence on ordering/ownership conventions in GSList registries.
- Build/deploy coupling across generated files and activation templates (`builtin.h`, systemd unit, D-Bus service file).

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/obexd/src/genbuiltin_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/log.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/log.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/logind.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/logind.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/main.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/manager.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/manager.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/map_ap.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/mimetype.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/mimetype.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/obex-priv.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/obex.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/obex.conf_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/obex.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/obex.service.in_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/obexd.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/org.bluez.obex.service.in_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/plugin.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/plugin.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/server.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/server.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/service.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/service.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/transport.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/src/transport.h_research.md`

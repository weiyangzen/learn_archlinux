# Group Research Trace: group-000817-ab4f15c85b3d

## Scope summary
This group covers BlueZ `src/` modules responsible for:
- Profile manager and external profile plumbing (`profile.*`, `service.*`, `set.*`).
- SDP client, XML conversion, daemon request/server/database/service layers (`sdp-*.c/h`, `sdpd-*.c/h`).
- Legacy text/config/UUID helpers (`storage.*`, `textfile.*`, `settings.*`, `uuid-helper.*`).
- RFKill integration for adapter block state (`rfkill.c`).

Overall architecture pattern:
- Event-driven GLib + D-Bus + socket watchers.
- SDP protocol split cleanly into transport (`sdpd-server`), request parser/continuation state (`sdpd-request`), DB (`sdpd-database`), and service policy/builders (`sdpd-service`).
- Profile orchestration bridges external D-Bus profile providers with internal `btd_service` state machine.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/src/profile.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/profile.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/rfkill.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/sdp-client.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/sdp-client.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/sdp-xml.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/sdp-xml.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/sdpd-database.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/sdpd-request.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/sdpd-server.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/sdpd-service.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/sdpd.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/service.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/service.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/set.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/set.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/settings.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/settings.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/storage.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/storage.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/textfile.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/textfile.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/uuid-helper.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/uuid-helper.h_research.md`

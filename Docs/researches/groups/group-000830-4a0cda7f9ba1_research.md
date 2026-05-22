# Group Research Trace: `group-000830-4a0cda7f9ba1`

## Summary
This group covers BlueZ tooling around media bridging (MPRIS proxy), OBEX interactive/test utilities, OOB pairing test harnesses, RFCOMM control/testing utilities, and two firmware analyzers (Nokia/Realtek) plus one Perl codegen helper. The set spans runtime services, interactive CLIs, protocol exercisers, and parser-style offline analyzers.

## Cross-File Integration Notes
- `mpris-proxy.c` + `mpris-proxy.service.in` provide a deployable user-session bridge between BlueZ media objects and MPRIS consumers.
- OBEX stack coverage is layered:
  - low-level client/server transport exercisers (`obex-client-tool.c`, `obex-server-tool.c`),
  - high-level daemon control shell (`obexctl.c`).
- RFCOMM coverage is also layered:
  - user-facing management utility (`rfcomm.c`),
  - legacy manual stress tool (`rctest.c`),
  - automated emulator-backed regression tests (`rfcomm-tester.c`).
- `oobtest.c` is management-plane heavy and mutates controller key/settings state; use in isolated test contexts.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/tools/mpris-proxy.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/mpris-proxy.service.in_research.md`
- `Docs/researches/sources/base-system/bluez/tools/nokfw.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/obex-client-tool.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/obex-server-tool.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/obexctl.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/oobtest.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parse_companies.pl_research.md`
- `Docs/researches/sources/base-system/bluez/tools/rctest.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/rfcomm-tester.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/rfcomm.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/rtlfw.c_research.md`

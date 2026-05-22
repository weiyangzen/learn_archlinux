# Group Research Trace: `group-000835-caee359b4ede` (worker slot 67)

## Scope Summary
Reviewed 12 parser-related BlueZ source/header files under `sources/base-system/bluez/tools/parser/`.
The group centers on Bluetooth trace decoding infrastructure: shared parser runtime, RFCOMM/SDP mapping, and protocol-specific dissectors (LMP, OBEX, PPP, SAP, SMP, TCP/IP helpers).

## Cross-File Integration Highlights
- `parser.h`/`parser.c` provide core frame cursor mechanics, output formatting, filters, and state tables.
- `sdp.c` infers protocol bindings (`set_proto`) from SDP descriptors.
- `rfcomm.c` consumes those bindings (`get_proto`) to route channel payloads to `obex.c`, `ppp.c`, and `sap.c`.
- `lmp.c` and `smp.c` decode security/link-management planes.
- `tcpip.c` provides generic network payload rendering used by higher-level tunnels.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/tools/parser/lmp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/obex.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/parser.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/parser.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/ppp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/rfcomm.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/rfcomm.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/sap.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/sdp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/sdp.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/smp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/tcpip.c_research.md`

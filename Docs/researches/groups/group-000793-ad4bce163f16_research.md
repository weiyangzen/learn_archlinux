# Group Research Trace: `group-000793-ad4bce163f16` (worker slot 27)

## Group summary
This group covers BlueZ `monitor/` protocol decode components centered on btmon data ingestion and layered Bluetooth protocol interpretation:
- Input/control edges: J-Link RTT, CLI/main wiring.
- Shared packet/state contracts: `packet.h`, `l2cap.h`.
- Core protocol decoders: L2CAP, LL/LLCP, LMP, RFCOMM, SDP, MSFT vendor extension.
- Supporting identity and vendor utilities: `keys`, `tty`, `vendor`.

Overall architecture is table-driven decoder dispatch with strong fallback hexdump behavior, explicit size checks, and substantial state tracking for channels/transactions/continuations.

## Per-file research docs written
1. `Docs/researches/sources/base-system/bluez/monitor/jlink.c_research.md`
2. `Docs/researches/sources/base-system/bluez/monitor/jlink.h_research.md`
3. `Docs/researches/sources/base-system/bluez/monitor/keys.c_research.md`
4. `Docs/researches/sources/base-system/bluez/monitor/keys.h_research.md`
5. `Docs/researches/sources/base-system/bluez/monitor/l2cap.c_research.md`
6. `Docs/researches/sources/base-system/bluez/monitor/l2cap.h_research.md`
7. `Docs/researches/sources/base-system/bluez/monitor/ll.c_research.md`
8. `Docs/researches/sources/base-system/bluez/monitor/ll.h_research.md`
9. `Docs/researches/sources/base-system/bluez/monitor/lmp.c_research.md`
10. `Docs/researches/sources/base-system/bluez/monitor/lmp.h_research.md`
11. `Docs/researches/sources/base-system/bluez/monitor/main.c_research.md`
12. `Docs/researches/sources/base-system/bluez/monitor/msft.c_research.md`
13. `Docs/researches/sources/base-system/bluez/monitor/msft.h_research.md`
14. `Docs/researches/sources/base-system/bluez/monitor/packet.h_research.md`
15. `Docs/researches/sources/base-system/bluez/monitor/rfcomm.c_research.md`
16. `Docs/researches/sources/base-system/bluez/monitor/rfcomm.h_research.md`
17. `Docs/researches/sources/base-system/bluez/monitor/sdp.c_research.md`
18. `Docs/researches/sources/base-system/bluez/monitor/sdp.h_research.md`
19. `Docs/researches/sources/base-system/bluez/monitor/tty.h_research.md`
20. `Docs/researches/sources/base-system/bluez/monitor/vendor.c_research.md`
21. `Docs/researches/sources/base-system/bluez/monitor/vendor.h_research.md`


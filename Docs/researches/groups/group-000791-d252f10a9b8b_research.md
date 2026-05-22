# Group Research: group-000791-d252f10a9b8b

## Scope Summary
This group covers BlueZ monitor protocol-analysis components focused on media/control and ATT/GATT decoding plus offline trace analytics:
- A2DP codec capability/config decoding (`a2dp.*`)
- AVCTP/AVRCP control+browsing decoding (`avctp.*`)
- ATT/GATT deep protocol and profile decoders (`att.*`)
- BTSnoop/HCI statistical trace analyzer (`analyze.*`)

All manifest files were readable text files and were reviewed locally.

## Cross-File Integration Notes
- `att.c` and `avctp.c` are runtime protocol decoders consuming `l2cap_frame` streams and producing structured monitor output.
- `a2dp.c` is a specialized helper decoder used by higher-level media signaling paths.
- `analyze.c` is distinct: it processes recorded traces and computes per-device/connection/channel metrics, including latency and throughput.
- The `*.h` files in this group intentionally expose small, stable entrypoints while implementation details stay in corresponding `*.c` files.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/monitor/a2dp.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/a2dp.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/analyze.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/analyze.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/att.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/att.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/avctp.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/avctp.h_research.md`

# Group Research: `group-000839-c97c468487f7`

## Scope
Manifest covered six BlueZ unit sources under `sources/base-system/bluez/unit`, focused on OBEX (`gobex`), HFP, HOG, shared SDP/util helpers, and MCP/MCS.

## Group Summary
- `test-gobex-transfer.c` and `test-gobex.c` together provide broad OBEX control+transfer coverage, including cancellation, timeout, SRM/SRMP, and stream/packet transport parity.
- `test-hfp.c` is a large scripted HFP conformance harness with significant call-state callback validation.
- `test-hog.c` is a compact, data-driven ATT script runner around `bt_hog_attach` behavior.
- `test-lib.c` validates lower-level helper correctness and SDP parser contract/error handling.
- `test-mcp.c` is a comprehensive MCP/MCS client+server script suite with both spec-style and BlueZ-specific edge-case tests.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/unit/test-gobex-transfer.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-gobex.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-hfp.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-hog.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-lib.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-mcp.c_research.md`

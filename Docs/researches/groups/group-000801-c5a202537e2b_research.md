# Group Research Trace: `group-000801-c5a202537e2b` (Worker slot 57)

## Scope summary
This group covers nine BlueZ audio profile source files under `sources/base-system/bluez/profiles/audio`, focused on LE Audio profile components (BAP, BASS, MCP, CSIP, GMAP, CCP), shared control glue (`control.c/.h`), and classic HFP HF behavior (`hfp-hf.c`).

## Cross-file integration highlights
- `bap.c` is the largest and central LE Audio stream lifecycle engine.
- `bass.c`, `mcp.c`, `csip.c`, and `gmap.c` provide complementary LE Audio control/capability surfaces consumed by the broader audio session model.
- `ccp.c` is a compact profile wiring module for call control integration.
- `control.c/.h` provide shared control-plane contracts used by profile modules.
- `hfp-hf.c` handles classic Bluetooth telephony (AT/SCO) and coexists with LE Audio components.

## Common risks across the group
- Async state-machine ordering and teardown correctness under disconnect/reconnect churn.
- Parser robustness for characteristic payloads and protocol responses.
- Interoperability sensitivity to peer-specific deviations from spec or optional field ordering.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/profiles/audio/bap.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/bass.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/ccp.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/control.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/control.h_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/csip.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/gmap.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/hfp-hf.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/mcp.c_research.md`


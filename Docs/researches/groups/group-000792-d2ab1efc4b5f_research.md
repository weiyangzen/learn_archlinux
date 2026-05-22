# Group Research: group-000792-d2ab1efc4b5f

## Scope Summary
This group covers BlueZ monitor protocol and transport-decoder components focused on:
- AVDTP/BNEP protocol parsing.
- Broadcom/Intel vendor command-event decoding.
- Core Bluetooth structure dictionary (`bt.h`).
- Monitor runtime transport plumbing (`control`, `hcidump`, `ellisys`, `display`, `crc`, `hwdb`).

The files collectively form the monitor’s ingestion-to-render pipeline: raw HCI/MGMT input sources -> parser dispatch -> protocol/vendor-specific interpretation -> formatted terminal output and optional external sinks.

## Key Cross-File Integration
- `control.c` is the orchestration center and drives packet ingress, btsnoop replay, and optional fallbacks.
- `display.[ch]` provides common rendering primitives used everywhere.
- `bt.h` supplies shared packet layouts/constants consumed by many decoders.
- Vendor modules (`broadcom.c`, `intel.c`) plug into generic vendor dispatch abstractions.
- Protocol modules (`avdtp.c`, `bnep.c`) depend on L2CAP frame utilities and output helpers.
- Optional enrichment/integration sidecars: `hwdb.c` (naming), `ellisys.c` (UDP injection), `hcidump.c` (legacy capture fallback).

## Risks Observed Across Group
- Multiple decoders rely on static tables of opcodes/subevents and fixed-length expectations; future firmware/spec drift is the main maintenance risk.
- Several modules intentionally hexdump unknown/unimplemented payloads; diagnostics remain possible, but semantic depth varies.
- Global-state patterns (display settings, tracing state, some protocol globals) limit multi-session isolation.

## Per-File Research Docs
- `Docs/researches/sources/base-system/bluez/monitor/avdtp.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/avdtp.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/bnep.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/bnep.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/broadcom.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/broadcom.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/bt.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/control.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/control.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/crc.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/crc.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/display.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/display.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/ellisys.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/ellisys.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/emulator.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/hcidump.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/hcidump.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/hwdb.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/hwdb.h_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/intel.c_research.md`
- `Docs/researches/sources/base-system/bluez/monitor/intel.h_research.md`

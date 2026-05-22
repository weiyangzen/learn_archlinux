# Research: sources/base-system/bluez/profiles/cups/cups.h

## Purpose
Shared interface header for the BlueZ CUPS Bluetooth backend profile code. It centralizes backend exit-code semantics and cross-module function prototypes for service discovery and print transport implementations.

## Important symbols/config
- `enum { CUPS_BACKEND_OK ... CUPS_BACKEND_RETRY }`: CUPS backend return contract. `CUPS_BACKEND_RETRY` is explicitly BlueZ-specific retry signaling.
- `sdp_search_spp(...)` / `sdp_search_hcrp(...)`: SDP query APIs for transport endpoint discovery.
- `spp_print(...)` / `hcrp_print(...)`: transport-specific print execution entry points.
- SPDX: `GPL-2.0-or-later`.

## Dependencies
- Requires Bluetooth SDP types from included C files (`sdp_session_t`, `bdaddr_t`, RFCOMM/L2CAP-related integral types).
- Consumed by `main.c`, `sdp.c`, `spp.c`, and `hcrp.c` to keep module boundaries consistent.

## Integration role
This file is the minimal ABI surface across the backend’s modules: discovery (`sdp.c`) feeds protocol parameters into printing implementations (`spp.c`, `hcrp.c`) under control of orchestration logic in `main.c`.

## Risks
- Header omits direct include guards in shown content; relies on include discipline or external build patterns.
- Any change to enum numeric values affects CUPS behavior contract and retry semantics across all call sites.

## Study notes
- Treat `CUPS_BACKEND_RETRY` distinctly from generic failure in control-flow analysis.
- Use this header first when tracing call graph between service lookup and print paths.

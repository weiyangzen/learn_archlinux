# Group Research Trace: `group-000811-bee85da32145`

## Scope Summary
This group covers BlueZ network profile PAN implementation components under `sources/base-system/bluez/profiles/network`. The set includes plugin orchestration (`manager.c`), client connection handling (`connection.c`), server-side adapter/service management (`server.c`), low-level BNEP/kernel operations (`bnep.c`), plus corresponding headers and default config.

## Cross-File Integration Notes
- `manager.c` is the composition layer: reads `network.conf`, initializes BNEP subsystem, and registers PANU/GN/NAP profiles.
- `connection.c` provides `org.bluez.Network1` device-facing API and outgoing PAN connection state machine.
- `server.c` provides `org.bluez.NetworkServer1` adapter-facing API, SDP advertisement, authorization, and inbound session setup.
- `bnep.c` is shared transport/kernel glue used by both client and server paths.
- Header files define narrow interfaces; behavior details are implementation-driven.

## Key Risks Across Group
- Heavy reliance on kernel BNEP features and ioctl behavior.
- Error flattening to generic codes in several paths reduces observability.
- Security posture can be weakened by `DisableSecurity=true`.
- Some API debt and maintenance artifacts exist (e.g., `bnep_send_unkown_rsp` typo, unused `SETUP_TIMEOUT`).

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/profiles/network/bnep.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/network/bnep.h_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/network/connection.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/network/connection.h_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/network/manager.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/network/network.conf_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/network/server.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/network/server.h_research.md`

# Group Research: group-000800-ccc8864dffcd

## Scope Summary
This group covers BlueZ audio control-plane internals for A2DP/AVDTP and AVRCP:
- AVDTP session/stream protocol core (`avdtp.c/.h`)
- AVRCP dual-role core (`avrcp.c/.h`)
- Local-player-to-AVRCP adapter bridge (`avrcp-player.c`)

Primary themes found:
- Heavy asynchronous state machines with timer-driven failover
- Extensive capability/version gating for interoperability
- Tight integration between protocol handlers and BlueZ media/service abstractions

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/profiles/audio/avdtp.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/avdtp.h_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/avrcp-player.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/avrcp.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/audio/avrcp.h_research.md`

## Cross-File Notes
- `avdtp.h` and `avrcp.h` define callback contracts that are concretely exercised in `avdtp.c` and `avrcp.c`.
- `avrcp-player.c` is a key glue layer: local media events become AVRCP notifications through APIs declared in `avrcp.h` and implemented in `avrcp.c`.
- Largest maintenance risk area is asynchronous interactions (control channel, browsing channel, queued requests, and timeouts) across both protocols.

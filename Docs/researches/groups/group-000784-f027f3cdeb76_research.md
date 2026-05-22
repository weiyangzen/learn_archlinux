# Group Research: group-000784-f027f3cdeb76

## Scope summary
This group covers the BlueZ `gobex` protocol stack core: application parameters, header/packet codecs, transfer orchestration, debug/error definitions, and top-level OBEX engine/public API. The files collectively implement a GLib-integrated OBEX state machine with optional SRM behavior, authentication challenge support, and high-level GET/PUT utilities.

## Cross-file integration highlights
- `gobex-defs.*` defines shared error/data-policy contracts used everywhere.
- `gobex-apparam.*` provides TLV tag storage used by auth/app-parameter headers.
- `gobex-header.*` maps typed header abstractions to wire format.
- `gobex-packet.*` composes full OBEX packets from headers/data/body callbacks.
- `gobex.c` drives I/O, queueing, dispatch, SRM negotiation, auth, and high-level commands.
- `gobex-transfer.c` layers transfer-specific multi-packet control over `gobex.c` request machinery.
- `gobex-debug.h` supplies diagnostics across all components.
- `gobex.h` publishes the subsystem API surface to consumers.

## Main risk themes
- Complex state transitions under SRM, suspend/resume, timeout, and cancellation.
- Ownership/lifetime sensitivity in `G_OBEX_DATA_REF` and callback-driven flow.
- Variadic header-building interfaces are convenient but type-unsafe.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/gobex/gobex-apparam.c_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex-apparam.h_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex-debug.h_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex-defs.c_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex-defs.h_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex-header.c_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex-header.h_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex-packet.c_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex-packet.h_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex-transfer.c_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex.c_research.md`
- `Docs/researches/sources/base-system/bluez/gobex/gobex.h_research.md`

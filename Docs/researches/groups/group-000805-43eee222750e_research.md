# Group Research Trace: group-000805-43eee222750e

## Scope summary
Worker slot 26 reviewed BlueZ CUPS backend profile sources under `sources/base-system/bluez/profiles/cups/`. The set covers shared backend contracts (`cups.h`), SDP endpoint discovery (`sdp.c`), two print transports (`hcrp.c`, `spp.c`), and top-level orchestration/discovery CLI behavior (`main.c`).

## Cross-file integration highlights
- `main.c` is the coordinator: parses invocation mode, discovers printers via D-Bus/BlueZ, resolves transport via SDP, and dispatches to transport modules.
- `sdp.c` provides protocol-specific endpoint lookup primitives consumed only by `main.c`.
- `hcrp.c` and `spp.c` implement alternate data planes with shared CUPS return semantics from `cups.h`.
- Error and retry policy is centralized primarily in `main.c` with class-aware behavior (`CLASS` env).

## Notable shared risks
- Multiple files contain conditional signal code paths referencing an `action` symbol not declared in visible local scope.
- Mixed/legacy BlueZ D-Bus interface assumptions in `main.c` may be version-fragile.
- Some parsing/IO paths (HCRP frame handling, URI decode source, SDP allocation cleanup) are brittle and warrant focused validation.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/profiles/cups/cups.h_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/cups/hcrp.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/cups/main.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/cups/sdp.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/cups/spp.c_research.md`

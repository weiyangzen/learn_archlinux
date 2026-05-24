# Research: sources/gaming/wine/include/zmouse.h

Source group: `group-019972-6ba56aa4561f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/zmouse.h`

### Purpose
Defines legacy Windows scroll-wheel mouse constants/messages used by Wine for compatibility with older wheel-mouse support conventions (notably the IntelliMouse/MSWHEEL message registration model).

### Important symbols / configuration
- `MSH_MOUSEWHEEL` = `"MSWHEEL_ROLLMSG"`  
  - Registered message name used to receive wheel movement notifications.
- `MOUSEZ_CLASSNAME` / `MOUSEZ_TITLE`  
  - `"MouseZ"` / `"Magellan MSWHEEL"` legacy window class/title identifiers.
- `MSH_WHEELMODULE_CLASS`, `MSH_WHEELMODULE_TITLE`  
  - Aliases to the above class/title constants.
- `MSH_WHEELSUPPORT` = `"MSH_WHEELSUPPORT_MSG"`  
  - Registered message name used to query wheel support.
- `MSH_SCROLL_LINES` = `"MSH_SCROLL_LINES_MSG"`  
  - Registered message name for wheel scroll-lines configuration query.
- `WHEEL_DELTA` = `120`  
  - Standard wheel notch delta unit expected by Win32 APIs.
- Fallback guards:
  - `WHEEL_PAGESCROLL` defaults to `UINT_MAX` if not already defined.
  - `SPI_SETWHEELSCROLLLINES` defaults to `105` if not already defined.

### Dependencies
- Relies on basic Win32-style types/macros (`UINT_MAX`) being available from prior includes.
- Pure macro header; no function or struct dependencies.

### Integration role
- Shared include for code paths that emulate or consume historical mouse-wheel messaging behavior.
- Provides stable constants so Wine components can interoperate with applications expecting legacy message names and wheel delta semantics.

### Risks / caveats
- Legacy message model may diverge from modern input handling expectations (`WM_MOUSEWHEEL`-centric paths), so misuse can cause inconsistent behavior across apps.
- Hardcoded fallback values must match platform conventions; if host headers change, duplicate definitions could mask discrepancies.
- `WHEEL_PAGESCROLL` using `UINT_MAX` is sentinel-style; consumers must handle it explicitly (not as a literal line count).

### Study notes
- This header is compatibility-focused and intentionally minimal.
- Key conceptual anchor: `WHEEL_DELTA=120` is the canonical unit many wheel calculations normalize against.
- Useful to compare with modern Wine/Win32 input flow to see where registered-message compatibility is still required versus standard window messages.


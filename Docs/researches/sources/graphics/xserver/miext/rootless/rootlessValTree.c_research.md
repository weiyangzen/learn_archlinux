# Research: sources/graphics/xserver/miext/rootless/rootlessValTree.c

Source group: `group-022510-6d90c1becfbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/miext/rootless/README.txt`
- **Purpose:** Design doc for the generic rootless layer: run X11 atop another native window server by mapping each top-level X window to a native “frame” instead of drawing a traditional root window.
- **Important symbols/config:** Describes compile-time knobs (`ROOTLESS_PROTECT_ALPHA`, `ROOTLESS_REDISPLAY_DELAY`) and runtime thresholds/offsets (`rootlessGlobalOffsetX/Y`, `rootless_CopyBytes_threshold`, `rootless_CopyWindow_threshold`).
- **Dependencies:** Assumes a platform-specific implementation provides frame lifecycle and drawing hooks via `rootless.h` callbacks (`CreateFrame`, `StartDrawing`, `DamageRects`, etc.).
- **Integration role:** Serves as contract between generic code and backend implementation; explains buffering/damage model and when implementation hooks are invoked.
- **Risks:** Backing-buffer assumption increases memory usage; correctness depends on strict `StartDrawing`/`StopDrawing` discipline; alpha protection must match actual pixel format or rendering artifacts occur.
- **Study notes:** Terminology is critical (“window” vs “frame”); Appendix A is effectively the ABI reference for backend ports.

## FILE: `sources/graphics/xserver/miext/rootless/meson.build`
- **Purpose:** Build definition for the rootless extension as a static library.
- **Important symbols/config:** `srcs_miext_rootless` list and `static_library('libxserver_miext_rootless', ...)`.
- **Dependencies:** Uses shared include dirs (`inc`) and `common_dep`; compiles `rootlessCommon`, `GC`, `Screen`, `ValTree`, `Window` modules.
- **Integration role:** Aggregates rootless core into xserver link graph.
- **Risks:** Missing source in list silently drops functionality; static-link ordering issues can surface if call sites assume symbols not linked.
- **Study notes:** File list mirrors architectural split; good entry point to map module responsibilities.

## FILE: `sources/graphics/xserver/miext/rootless/rootless.h`
- **Purpose:** Public interface for rootless implementations and xserver callers.
- **Important symbols/config:** `RootlessWindowRec`, `RootlessFrameProcsRec`, gravity enum, globals (`rootlessGlobalOffset*`, thresholds), API (`RootlessInit`, `RootlessStartDrawing`, `RootlessOrderAllWindows`, etc.).
- **Dependencies:** Pulls X server core types (`mi.h`, `gcstruct.h`), plus `rootlessConfig.h`.
- **Integration role:** Defines backend callback table and exported control functions used across rootless modules.
- **Risks:** `RootlessFrameID` is opaque `void*` cast to integer in places; ABI mismatches in callback implementations can cause hard-to-debug crashes.
- **Study notes:** Compare callback comments with implementation behavior in `rootlessWindow.c`/`rootlessScreen.c` to validate lifecycle assumptions.

## FILE: `sources/graphics/xserver/miext/rootless/rootlessCommon.c`
- **Purpose:** Shared runtime helpers: top-level detection, draw session setup/teardown, damage clipping/reporting, screen-wide redisplay/reposition helpers, colormap resolve.
- **Important symbols/config:** Globals for thresholds/offsets; `TopLevelParent`, `IsFramedWindow`, `RootlessStartDrawing/StopDrawing`, `RootlessDamageRegion`, `RootlessResolveColormap`, `rootlessHugeRoot`.
- **Dependencies:** Relies on devPrivates (`WINREC`, old pixmap private), implementation hooks via `SCREENREC(...)->imp`, region APIs, colormap internals.
- **Integration role:** Central glue between wrapped rendering paths and backend frame update API.
- **Risks:** Pixmap swap logic is stateful (`is_drawing`, old pixmap private); imbalance in start/stop or tree traversal can leave stale pixmaps or miss flushes.
- **Study notes:** Damage path aggressively avoids expensive intersections when possible; understand fast-path conditions before modifying.

## FILE: `sources/graphics/xserver/miext/rootless/rootlessCommon.h`
- **Purpose:** Internal rootless definitions/macros used by all rootless source files.
- **Important symbols/config:** `RootlessScreenRec` wrapper state, private keys, wrap/unwrap macros, root-size hacks (`HUGE_ROOT`/`NORMAL_ROOT`), box helpers, function declarations for internal services.
- **Dependencies:** X server internal headers (`scrnintstr.h`, `picturestr.h`, `fb.h`, etc.).
- **Integration role:** Encodes wrapping framework for screen/GC ops and per-screen/per-window private storage access.
- **Risks:** Macro-heavy code (`HUGE_ROOT`, wrapping macros) can hide control flow/state mutation; misuse can break clipping semantics globally.
- **Study notes:** `RootlessScreenRec` is the core state object; map each field to where it is initialized/consumed.

## FILE: `sources/graphics/xserver/miext/rootless/rootlessConfig.h`
- **Purpose:** Platform/rootless compile-time configuration defaults.
- **Important symbols/config:** `ROOTLESS_PROTECT_ALPHA TRUE`, `ROOTLESS_REDISPLAY_DELAY 10`, `RootlessAlphaMask(bpp)` (32bpp -> `0xFF000000`).
- **Dependencies:** Included by `rootless.h`; behavior consumed by GC and Render wrappers.
- **Integration role:** Controls alpha-safety and redisplay pacing across module boundaries.
- **Risks:** Incorrect alpha mask or delay tuning can cause compositor artifacts or excessive redraw latency/CPU wakeups.
- **Study notes:** This file is small but behavior-critical; verify against actual backend pixel formats.

## FILE: `sources/graphics/xserver/miext/rootless/rootlessGC.c`
- **Purpose:** Wraps GC funcs/ops so drawing to framed windows targets backing buffers and records damage regions.
- **Important symbols/config:** `rootlessGCFuncs`, `rootlessGCOps`, `GC_SAVE/GC_UNSET_PM/GC_RESTORE`, `canAccelBlit/canAccelFill`, wrappers for major primitives (spans, copy, text, glyphs, arcs, polygons).
- **Dependencies:** X11 GC internals, fb raster ops, rootless start/damage helpers, alpha mask config.
- **Integration role:** Main interception point for classic (non-Render) drawing; enforces alpha-preserving planemask policy and damage propagation.
- **Risks:** Bounding-box approximations may over-damage (performance hit) or under-damage if assumptions break; temporary depth/planemask mutation is subtle and error-prone.
- **Study notes:** Pattern is consistent: unwrap -> `RootlessStartDrawing` -> call original op -> compute damage -> wrap; useful for auditing missing primitives.

## FILE: `sources/graphics/xserver/miext/rootless/rootlessScreen.c`
- **Purpose:** Screen-level initialization and wrappers: resource setup, Render op interception, clip-tree behavior, colormap tracking, redisplay timer, block handler integration.
- **Important symbols/config:** `RootlessInit`, `RootlessWrap`, `RootlessUpdateScreenPixmap`, `RootlessQueueRedisplay`, `RootlessBlockHandler`, Render wrappers (`RootlessComposite/Glyphs/Trapezoids/Triangles/CompositeRects`), `RL_RENDER_SAVE_FORMAT`.
- **Dependencies:** Screen hooks, PictureScreen hooks, timer APIs (`TimerSet`), block/wakeup registration, rootless window/validate modules.
- **Integration role:** Bootstraps rootless mode on a screen and centralizes periodic flush scheduling.
- **Risks:** Wrap/unwrap correctness is critical; missed rewrap corrupts dispatch tables. Timer/block-handler coupling can delay flushes or create redraw churn.
- **Study notes:** Render alpha handling mirrors GC alpha protection but via temporary `PictFormat` upgrade (`x8r8g8b8` -> `a8r8g8b8`).

## FILE: `sources/graphics/xserver/miext/rootless/rootlessValTree.c`
- **Purpose:** Rootless-specific `ValidateTree` algorithm adapted from `mivaltree.c`; prevents top-level windows from clipping each other or being clipped by root.
- **Important symbols/config:** `RootlessMiValidateTree`, `RootlessComputeClips`, `RootlessTreeObscured`.
- **Dependencies:** Region math, visibility events, window validation internals, shaped-window helpers.
- **Integration role:** Enables rootless stacking semantics while preserving DIX visibility/exposure behavior for descendants.
- **Risks:** Highly stateful/legacy algorithm; subtle region/visibility regressions likely if modified. Contains explicit “hack” comments and broken-region fallback warning.
- **Study notes:** Treat as a forked core algorithm; diffing against upstream `mivaltree.c` is key before changes.

## FILE: `sources/graphics/xserver/miext/rootless/rootlessWindow.c`
- **Purpose:** Window lifecycle and frame management: create/destroy/move/resize/restack/reparent/shaping/hide/show and frame synchronization with native backend.
- **Important symbols/config:** `RootlessEnsureFrame`, `RootlessReorderWindow`, `RootlessMoveWindow`, `RootlessResizeWindow`, `RootlessCopyWindow`, `RootlessPaintWindow`, `RootlessOrderAllWindows`, `windows_hidden`, Apple-specific native callbacks.
- **Dependencies:** Backend procs (`imp->*`), screen wrap hooks, rootless damage/redisplay helpers, X window properties/atoms (`_NATIVE_WINDOW_ID`), DIX geometry/validate behavior.
- **Integration role:** Core policy layer translating X11 window operations into native frame operations and preserving visual consistency.
- **Risks:** Complex sequencing around resize/move (`StartFrameResize`/`FinishFrameResize`, temporary `CopyWindow` replacement) can desync frame/pixmap state. Reparent path has destructive fallback when target already framed.
- **Study notes:** Coordinate systems are mixed (inner window, outer frame, screen-global); most bugs here are coordinate or lifecycle-order bugs.

## FILE: `sources/graphics/xserver/miext/rootless/rootlessWindow.h`
- **Purpose:** Internal header declaring rootless window wrapper entry points.
- **Important symbols/config:** Prototypes for wrapped screen window hooks plus Apple-only native notification hooks.
- **Dependencies:** `rootlessCommon.h` types (`WindowPtr`, `VTKind`, regions).
- **Integration role:** Connects `rootlessScreen.c` wrapping setup to implementations in `rootlessWindow.c`.
- **Risks:** Signature drift between declarations and wrapped screen ABI can fail at compile/runtime integration.
- **Study notes:** Minimal file; use as checklist of window hooks rootless overrides.


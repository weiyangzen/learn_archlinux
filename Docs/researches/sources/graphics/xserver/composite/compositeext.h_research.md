# Research: sources/graphics/xserver/composite/compositeext.h

Source group: `group-022336-96070a05b2e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/composite/compalloc.c`
- **Purpose:** Owns Composite redirection lifecycle for windows/subwindows and backing pixmap allocation/reallocation; wires Damage callbacks to deferred repaint.
- **Important symbols/config:**
  - `compRedirectWindow` / `compUnredirectWindow` and `compRedirectSubwindows` / `compUnredirectSubwindows`.
  - `compAllocPixmap`, `compReallocPixmap`, `compSetParentPixmap`, `compRestoreWindow`.
  - Damage callbacks: `compReportDamage`, `compDestroyDamage`; work queue hook via `compScreenUpdate`.
  - Manual redirect exclusivity (`CompositeRedirectManual` only once per target set).
- **Dependencies:** DIX resources (`AddResource`, `FreeResource`, `FakeClientID`), Damage extension, Render/Picture APIs (`CreatePicture`, `CompositePicture`), GC copy paths, screen hooks (`MarkOverlappedWindows`, `ValidateTree`, `GetWindowPixmap`).
- **Integration role:** Core state mutator for `CompWindowRec`/`CompSubwindowsRec`; called by extension request handlers (`compext.c`) and by screen/window wrapper logic (`compwindow.c`).
- **Risks:**
  - Error unwinding is complex (partial subwindow redirect loops, resource add failures).
  - Redirection mode transitions can desync if `damageRegistered`/`redirectDraw` invariants drift.
  - Pixmap copy/restore paths rely on depth/format correctness and can expose stale content if sequencing breaks.
- **Study notes:** Track invariants per window: `cw exists` -> `clients list non-empty`; automatic mode implies damage registration when redirected; `pendingScreenUpdate` coalesces damage work.

### `sources/graphics/xserver/composite/compext.c`
- **Purpose:** Implements Composite extension protocol dispatch, byte-swapped handlers, resource types, and extension init.
- **Important symbols/config:**
  - Request handlers: `ProcComposite*` and `SProcComposite*` vectors.
  - Resource types: `CompositeClientWindowType`, `CompositeClientSubwindowsType`, `CompositeClientOverlayType`.
  - Per-client version state: `CompositeClientRec` (`major_version`, `minor_version`).
  - Init gate in `CompositeExtensionInit` (reject pseudocolor roots; require Render on every screen).
- **Dependencies:** X11 request machinery/macros (`REQUEST`, `REQUEST_SIZE_MATCH`), XACE security hooks, XFixes region copy, DIX private keys, extension registration (`AddExtension`), PanoramiX conditional handlers.
- **Integration role:** External API boundary from client protocol to internal composite engine (`compalloc.c`, `compoverlay.c`, `compinit.c`).
- **Risks:**
  - Init is all-or-nothing; one unsupported screen disables Composite globally.
  - `NameWindowPixmap` refcount/resource behavior must stay balanced across error paths.
  - PanoramiX wrappers duplicate logic; divergence risk vs non-PanoramiX code path.
- **Study notes:** Good entry point for request-to-core mapping; follow each `ProcComposite*` into corresponding internal function for behavior tracing.

### `sources/graphics/xserver/composite/compinit.c`
- **Purpose:** Per-screen composite bootstrap/teardown and hook installation into `ScreenPtr` function table.
- **Important symbols/config:**
  - `compScreenInit` installs wrappers (`PositionWindow`, `CreateWindow`, `ConfigNotify`, etc.).
  - `compCloseScreen` restores original hooks and frees composite screen state.
  - Alternate visuals registration (`compAddAlternateVisuals`, `CompositeRegisterAlternateVisuals`).
  - Implicit redirect exceptions API (`CompositeRegisterImplicitRedirectionException`).
  - Backing-store emulation via redirection (`compChangeWindowAttributes`, `compCheckBackingStore`).
- **Dependencies:** Render format matching (`PictureMatchFormat`), visual/depth structures, private-key subsystem, global `disableBackingStore`.
- **Integration role:** Connects extension/core logic to server lifecycle; establishes `CompScreenRec` as central per-screen state.
- **Risks:**
  - Hook chaining must be perfectly restored to avoid recursion/corruption.
  - Alternate visual injection depends on depth/format assumptions; mismatch can break colormap/visual behavior.
  - Partial init failures can leave mixed state if not carefully sequenced.
- **Study notes:** Understand this file first for control flow; it explains where Composite intercepts the normal X server pipeline.

### `sources/graphics/xserver/composite/compint.h`
- **Purpose:** Internal composite module contract: private structs, keys, macros, and cross-file function declarations.
- **Important symbols/config:**
  - Core structs: `CompWindowRec`, `CompSubwindowsRec`, `CompScreenRec`, `CompOverlayClientRec`.
  - Lookup macros: `GetCompScreen`, `GetCompWindow`, `GetCompSubwindows`.
  - Sentinel/config macros: `COMP_ORIGIN_INVALID`, `COMP_INCLUDE_RGB24_VISUAL`.
- **Dependencies:** Broad Xserver internals (`windowstr.h`, `picturestr.h`, `damage.h`, `xfixes.h`, etc.), showing tight coupling with DIX/DDX internals.
- **Integration role:** Shared ABI for `compalloc.c`, `compwindow.c`, `compext.c`, `compoverlay.c`, `compinit.c`.
- **Risks:**
  - High coupling means small struct changes can cascade across module behavior.
  - Many invariants are implicit (e.g., damage and redirect state relationships) rather than type-enforced.
- **Study notes:** Treat this as the state model reference; map each field to writers/readers in `.c` files during deeper analysis.

### `sources/graphics/xserver/composite/compositeext.h`
- **Purpose:** Public(ish) composite extension header for other server components/modules.
- **Important symbols/config:**
  - Exported registration APIs for alternate visuals and implicit redirect exceptions.
  - Query helpers: `compIsAlternateVisual`, `CompositeIsImplicitRedirectException`.
  - Exported `CompositeClientWindowType`.
- **Dependencies:** Minimal includes (`misc.h`, `scrnintstr.h`) to keep interface thin.
- **Integration role:** External integration seam used outside the composite directory to configure composite behavior.
- **Risks:** API surface is small but behavior-sensitive; callers can alter implicit redirect policy globally per screen.
- **Study notes:** Distinguish this from `compint.h`: this header is for cross-module consumers, not internal implementation details.

### `sources/graphics/xserver/composite/compoverlay.c`
- **Purpose:** Manages overlay window lifecycle and per-client overlay references.
- **Important symbols/config:**
  - `compCreateOverlayClient`, `compFindOverlayClient`, `compFreeOverlayClient`.
  - `compCreateOverlayWindow`, `compDestroyOverlayWindow`.
  - Uses `CompositeClientOverlayType` resource for automatic cleanup on client teardown.
- **Dependencies:** Core window creation/mapping (`CreateWindow`, `MapWindow`), XACE checks (indirect via callers), PanoramiX geometry handling.
- **Integration role:** Backing implementation for `GetOverlayWindow`/`ReleaseOverlayWindow` protocol in `compext.c`; state anchored in `CompScreenRec`.
- **Risks:**
  - AddResource failure path in `compCreateOverlayClient` can leak the allocated node unless caller frees on NULL.
  - Overlay destruction tied to client list emptiness; correctness depends on robust resource cleanup semantics.
- **Study notes:** Overlay is a shared singleton per screen with ref-like client records; useful to inspect when debugging compositors relying on overlay semantics.

### `sources/graphics/xserver/composite/compwindow.c`
- **Purpose:** Screen/window hook implementations for runtime redirect behavior, pixmap switching, damage-driven repaint, and implicit redirect policy.
- **Important symbols/config:**
  - Hook wrappers: `compCreateWindow`, `compDestroyWindow`, `compReparentWindow`, `compCopyWindow`, `compConfigNotify`, etc.
  - Pixmap propagation: `compSetPixmap` with tree traversal and border repaint work proc.
  - Redirect decision core: `compCheckRedirect`.
  - Automatic repaint pipeline: `compPaintChildrenToWindow` -> `compWindowUpdateAutomatic`.
  - Implicit redirect logic based on visual mismatch + alternate visual list/exceptions.
- **Dependencies:** DIX window tree traversal, Damage, Render pictures, screen pixmap hooks, optional PanoramiX geometry.
- **Integration role:** Operational engine tying state in `CompWindowRec` to real drawing/validation events; executes policy configured in `compinit.c` and requests from `compext.c`.
- **Risks:**
  - Hook reentrancy/restore pattern is error-prone under future edits.
  - Coordinate transforms (`oldx/oldy`, border clips, region translation) are subtle; easy source of rendering artifacts.
  - Copy/resize paths depend on strict ordering with `compReallocPixmap` and `compFreeOldPixmap`.
- **Study notes:** For debugging rendering issues, trace `compConfigNotify` + `compCopyWindow` + damage region transforms first.

### `sources/graphics/xserver/composite/meson.build`
- **Purpose:** Build definition for composite module static library.
- **Important symbols/config:**
  - `srcs_composite` lists five C implementation units.
  - Produces `libxserver_composite` static library with `common_dep`.
  - Installs only `compositeext.h` to SDK when `build_xorg` is enabled.
- **Dependencies:** Meson `inc`, `common_dep`, global `build_xorg` option.
- **Integration role:** Packaging boundary: internal headers stay private; `compositeext.h` is the exposed integration header.
- **Risks:** Missing source/header here silently drops functionality from builds; install gating may affect downstream module consumers.
- **Study notes:** Confirms intended public API (`compositeext.h`) and implementation file set for this subsystem.


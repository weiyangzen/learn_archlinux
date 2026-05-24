# Research: sources/graphics/xserver/dix/window.c

Source group: `group-022346-6254b6620873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/dix/window.c`

- **Purpose**: Core DIX window lifecycle and tree-management implementation for Xorg server. It handles creation, destruction, attributes, stacking, reparenting, mapping/unmapping, geometry changes, visibility notifications, root clipping, screensaver windowing, and device-specific cursors.
- **Primary data/control model**: Operates on `WindowPtr` trees (`parent/firstChild/lastChild/nextSib/prevSib`) plus region state (`winSize`, `borderSize`, `clipList`, `borderClip`) and optional per-window state (`WindowOptRec`).
- **Important symbols/configuration**:
  - Globals/flags: `bgNoneRoot`, `screenIsSaved`, `disableBackingStore`, `enableBackingStore`, `whiteRoot`, `party_like_its_1989`.
  - Macros: `INPUTONLY_LEGAL_MASK`, `BOXES_OVERLAP`, `RedirectSend/SubSend/StrSend/SubStrSend`, `ChangeMask`.
  - Extension gates: `#ifdef COMPOSITE`, `#ifdef PANORAMIX`, `#ifdef ROOTLESS`.
  - Root/optional helpers: `SetWindowToDefaults`, `CreateRootWindow`, `InitRootWindow`, `MakeWindowOptional`, `CheckWindowOptionalNeed`, `DisposeWindowOptional`.
  - Lifecycle entry points: `CreateWindow`, `DeleteWindow`, `DestroySubwindows`, `MapWindow`, `UnmapWindow`, `MapSubwindows`, `UnmapSubwindows`, `ConfigureWindow`, `ReparentWindow`, `CirculateWindow`.
  - Geometry/stacking: `SetWinSize`, `SetBorderSize`, `GravityTranslate`, `ResizeChildrenWinSize`, `WhereDoIGoInTheStack`, `MoveWindowInStack`, `ReflectStackChange`.
  - Debug/introspection: `PrintWindowTree`, `PrintPassiveGrabs`.
  - Screensaver path: `dixSaveScreens`, `TileScreenSaver`, `SetRootClip`.
  - Device cursor path: `ChangeWindowDeviceCursor`, `WindowGetDeviceCursor`, `WindowSeekDeviceCursor`, `WindowParentHasDeviceCursor`.
- **Dependencies**:
  - DIX core: resources (`AddResource/FreeResource`), event delivery (`DeliverEvents`, redirect checks), security (`XaceHook*`), selections/save-set/event cleanup.
  - Region/shape system: heavy use of `Region*` APIs and optional shape regions (`wBoundingShape`, `wClipShape`, `wInputShape`).
  - DDX screen hooks: calls through `ScreenPtr` vtable (`CreateWindow`, `PositionWindow`, `ValidateTree`, `HandleExposures`, `ResizeWindow`, `MoveWindow`, `RestackWindow`, `SaveScreen`, etc.).
  - Input/XI: passive grab inspection and XI2 mask logging.
- **Integration role**: This is the DIX “policy and orchestration” layer between protocol requests and DDX rendering/window-system backends. It enforces protocol semantics, sends required events (`CreateNotify`, `ConfigureNotify`, `Map/Unmap`, etc.), then drives backend hooks and exposure/validation passes.
- **Key behavioral patterns**:
  - Window operations are usually: validate protocol/security -> mutate tree/state -> notify clients -> invoke DDX hooks -> mark/validate/expose -> possibly `WindowsRestructured()`.
  - Optional records are lazily allocated and aggressively reclaimed when values match inherited defaults.
  - Mapping and configuring respect redirection (`SubstructureRedirect`, `ResizeRedirect`) and may convert actions into request events instead of state changes.
- **Risks / tricky areas**:
  - High complexity and state coupling across tree links, regions, and flags; ordering mistakes can cause visual/event regressions.
  - Manual memory/refcount handling (`malloc/free`, cursor/pixmap refs, optional/device-cursor lists) is error-prone.
  - Protocol-vs-optimization mismatch explicitly noted in `DestroySubwindows` (UnmapNotify/DestroyNotify order deviation).
  - Extension-conditional branches (`COMPOSITE`, `PANORAMIX`, `ROOTLESS`) create divergent behavior paths that are easy to miss in testing.
  - Several paths include “SHOULD check error value” comments, indicating weak error propagation in backend calls.
- **Study notes**:
  - Best reading flow: root init (`CreateRootWindow`/`InitRootWindow`) -> normal create (`CreateWindow`) -> map/unmap -> configure/restack -> destroy.
  - Track invariants: sibling chain integrity, realized/viewable/mapped transitions, and region recalculation after every geometry/stack change.
  - For debugging: use `PrintWindowTree` and passive grab dump; correlate with `ValidateTree/HandleExposures` invocations.
  - For extension behavior, read `COMPOSITE` and `PANORAMIX` guarded sections in parallel with base paths to spot semantic overrides.


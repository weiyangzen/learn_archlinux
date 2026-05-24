# Research: sources/graphics/xserver/dix/extension.c

Source group: `group-022343-f460a436031e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/dix/events.c`

- **Purpose:** Core DIX input/event engine for X server: event filtering, delivery, grabs (active/passive), focus routing, sprite/cursor movement/confine logic, and many protocol handlers (`Grab*`, `Ungrab*`, `AllowEvents`, `WarpPointer`, `SendEvent`, etc.).
- **Key symbols/state:** `inputInfo`, `syncEvents`, `lastEvent`, `event_filters[MAXDEVICES][MAXEVENTS]`, `default_filter`, `lastDeviceEventTime[]`, `criticalEvents`, `DontPropagateMasks[]`.
- **Important conversion/filter helpers:** `core_get_type`, `xi2_get_type`, `GetEventFilter`, `GetEventMask`, `EventIsDeliverable`, `FixUpEventFromWindow`.
- **Delivery pipeline:** `DeliverDeviceEvents` -> `DeliverOneEvent` (`EventToXI2/XI/Core`) -> `DeliverEvent` -> `DeliverEventsToWindow` -> `TryClientEvents` -> `WriteEventsToClient`.
- **Grab/sync machinery:** `Activate/DeactivatePointerGrab`, `Activate/DeactivateKeyboardGrab`, `CheckPassiveGrabsOnWindow`, `CheckDeviceGrabs`, `FreezeThaw`, `ComputeFreezes`, `EnqueueEvent`, `PlayReleasedEvents`, `AllowSome`.
- **Pointer/sprite path:** `CheckMotion`, `ConfineCursorToWindow`, `CheckPhysLimits`, `PostNewCursor`, `XYToWindow`, plus multi-screen/PanoramiX branches.
- **Protocol integration role:** Implements server-side behavior for core requests (`ProcSetInputFocus`, `ProcGrabPointer`, `ProcQueryPointer`, etc.), and enforces access hooks (`XaceHook*`) during send/receive/device actions.
- **Dependencies:** Deep coupling to `dixgrabs`, `eventconvert`, `exevents/XI/XI2`, `xkb`, window/resource lookup, screen DDX hooks (`SetCursorPosition`, `DisplayCursor`, `ConstrainCursor`), and optional `PANORAMIX`, `RANDR`, `XSERVER_DTRACE`.
- **Risks/hotspots:** Extremely stateful code with many side effects; freeze/replay and implicit-grab ordering are fragile; multiple coordinate spaces (screen/root/window, PanoramiX transforms); mixed core/XI/XI2 semantics; potential regression surface is high.
- **Study notes:** Trace one end-to-end case per path: (1) pointer motion under active grab, (2) passive grab activation on button press, (3) replay via `AllowEvents`, (4) XI2 raw event delivery differences (2.0 vs 2.1+).

## `sources/graphics/xserver/dix/extension.c`

- **Purpose:** Runtime extension registry/lifecycle manager (add, query, list, teardown) with event/error opcode allocation.
- **Key symbols/state:** `extensions[]`, `NumExtensions`, `lastEvent`, `lastError`; `LAST_ERROR=255`.
- **Core API:** `AddExtension`, `CheckExtension`, `GetExtensionEntry`, `CloseDownExtensions`, `ProcQueryExtension`, `ProcListExtensions`.
- **Allocation semantics:** `AddExtension` reserves major opcode (`EXTENSION_BASE + index`), event range (`eventBase..eventLast`), error range (`errorBase..errorLast`), and installs dispatch vectors.
- **Security/access integration:** `ExtensionAvailable()` gates visibility via `XaceHookExtAccess`; query/list replies are per-client filtered.
- **Dependencies:** `dispatch` vectors (`ProcVector`, `SwappedProcVector`), private storage (`dixAllocatePrivates`), registry hooks (`RegisterExtensionNames`), XACE.
- **Risks/hotspots:** Hard capacity limits for extension events/errors; failure paths around realloc/alloc are handled but any mismatch in registered proc pointers is fatal to extension usability.
- **Study notes:** Correlate this with each extension’s init path to confirm `NumEvents/NumErrors` budgeting and teardown ordering assumptions.

## `sources/graphics/xserver/dix/gc.c`

- **Purpose:** DIX-side GC lifecycle and mutation logic: create/change/copy/free GC objects, scratch GC cache, clip/dash management, default tile/stipple generation.
- **Key symbols/functions:** `ChangeGC`, `ChangeGCXIDs`, `CreateGC`, `CopyGC`, `FreeGC`, `ValidateGC`, `GetScratchGC`, `FreeScratchGC`, `SetDashes`, `SetClipRects`.
- **State model:** GC tracks `stateChanges`, `serialNumber`, raster params (alu, planemask, fg/bg, line/fill/arc), resources (font, tile, stipple, clip), and dispatches to screen GC funcs/ops.
- **Resource handling highlights:** XID fields resolved in `ChangeGCXIDs` (`GCTile`, `GCStipple`, `GCFont`, `GCClipMask`) with access checks; refcounting and replacement are explicit.
- **Screen/DDX integration role:** Uses `pScreen->CreateGC`, `DestroyPixmap`, `QueryBestSize`, GC funcs (`ValidateGC`, `ChangeGC`, `CopyGC`, `ChangeClip`, `DestroyClip`), and ops (`PolyFillRect`).
- **Dependencies:** `resource`, `pixmap`, `font`, `region`, `privates`, `xace`; uses global `defaultFont`.
- **Risks/hotspots:** Many mutable branches keyed by bitmask; easy to leak/mis-refcount pixmaps/fonts on error paths; implicit default-tile behavior for `FillTiled` + pixel tile can surprise callers.
- **Study notes:** Verify invariants after each mutation: `tileIsPixel` consistency, dash storage ownership (`DefaultDash` vs heap), and clip ownership transitions (`ChangeClip` contract).

## `sources/graphics/xserver/dix/gestures.c`

- **Purpose:** XI2 gesture state tracking and ownership routing (pinch/swipe begin/update/end), including listener selection and grab interaction.
- **Key symbols/functions:** `GestureInitGestureInfo`, `GestureBeginGesture`, `GestureEndGesture`, `GestureBuildSprite`, `GestureSetupListener`, `GestureEmitGestureEndToOwner`, `GestureListenerGone`.
- **Ownership model:** One active gesture record per device gesture class (`dev->gesture->gesture`), with a single listener (`resource`, `type`, `window`, optional copied grab).
- **Listener selection order:** Active grab first, then passive grab candidates along sprite trace, then regular XI2 selection clients from deepest window upward.
- **Grab integration role:** Uses `CheckPassiveGrabsOnWindow` and `ActivateGrabNoDelivery`; classifies listener as gesture-grab vs non-gesture-grab based on XI2 mask coverage.
- **Dependencies:** `dixgrabs`, `exevents/exglobals`, `eventconvert`, `window/sprite` structures, event queue processing (`mieqProcessDeviceEvent`), and helper mappings (`GestureTypeToBegin/End`, `GetXI2Type`).
- **Risks/hotspots:** Single-listener policy may hide competing consumers; correctness depends on sprite trace validity; stale grab/listener resources are explicitly handled but easy regression area.
- **Study notes:** Trace transitions for: begin under active grab, begin causing passive-grab activation, forced gesture end on listener loss, and replay/frozen-device edge behavior.


# Research: sources/graphics/xserver/dix/inpututils.c

Source group: `group-022344-6b848217f50c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/dix/getevents.c`
- **Purpose:** Central DIX input-event synthesis path for keyboard, pointer, proximity, touch, and gesture events; converts driver-facing valuator/button/key input into internal `InternalEvent` sequences and queues them.
- **Important symbols/config:**
  - `InputEventList` global preallocated event buffer.
  - `MOTION_HISTORY_SIZE` and motion history ring buffer (`AllocateMotionHistory`, `GetMotionHistory`, `updateMotionHistory`).
  - Event constructors/helpers: `init_raw`, `init_device_event`, `init_touch_ownership`, `InitGestureEvent`.
  - Coordinate pipeline: `transformRelative/Absolute`, `scale_from_screen`, `scale_to_desktop`, `positionSprite`, `clipAbsolute`, `moveRelative`.
  - Hard cap `GetMaximumEventsNum() == 100`.
- **Dependencies:** `miPointer*` cursor/screen crossing, `pixman` transforms, XI/XI2/XKB headers, `inpututils` valuator-mask APIs, `mieqEnqueue`, extension event types (`exevents.h`).
- **Integration role:** Bridges DDX-reported input into the DIX event queue, while maintaining device/master state (`last.valuators`, button/key down sets, scroll emulation, raw + cooked event pairs).
- **Risks/edge cases:**
  - Explicit known precision loss during repeated coordinate rescaling (commented in `fill_pointer_events`).
  - Complex flag interactions (`POINTER_*`, raw-only, emulated, absolute/screen/desktop) can regress behavior subtly.
  - Event-count cap can force scroll-event dropping during large deltas.
  - Mixed-mode valuators and legacy XI1 compatibility paths are fragile.
- **Study notes:** Trace call flow `GetPointerEvents -> fill_pointer_events -> positionSprite -> updateHistory`; then compare with `events.c/eventconvert.c` to see protocol emission.

---

### `sources/graphics/xserver/dix/globals.c`
- **Purpose:** Defines core DIX global variables and default server-wide controls/state.
- **Important symbols/config:** `screenInfo`, `defaultKeyboardControl`, `defaultPointerControl`, `clients[]`, `serverClient`, screensaver defaults, `currentTime`, `display/displayfd`, `ConnectionInfo`.
- **Dependencies:** Used broadly across DIX/OS/input/output init and runtime.
- **Integration role:** Central state anchor initialized/reset by startup/shutdown flow (`main.c`) and read by most subsystems.
- **Risks:** Global mutable state; ordering assumptions during server generation reset are critical.
- **Study notes:** Pair with `main.c` to see lifecycle of each global.

---

### `sources/graphics/xserver/dix/glyphcurs.c`
- **Purpose:** Builds cursor metrics/bitmap bits from font glyphs for glyph cursor creation.
- **Important symbols/config:**
  - `CursorMetricsFromGlyph`: derives width/height/hotspot from glyph metrics.
  - `ServerBitsFromGlyph`: renders glyph into 1-bit pixmap then reads bits via `GetImage`.
- **Dependencies:** Font internals (`get_glyphs`, metrics), screen pixmap/GC ops (`CreatePixmap`, scratch GC, `PolyText16`, `GetImage`).
- **Integration role:** Supports `CreateGlyphCursor`-style paths with server-native bitmap extraction.
- **Risks:** Relies on `screenInfo.screens[0]` format assumption; allocation failures handled but still a legacy-sensitive path.
- **Study notes:** Check cursor creation path in `cursor.c` for consumers and hotspot correctness.

---

### `sources/graphics/xserver/dix/grabs.c`
- **Purpose:** Implements grab object lifecycle and passive-grab matching/supersession logic (core/XI/XI2), plus diagnostics.
- **Important symbols/config:**
  - `CreateGrab`, `AllocGrab`, `CopyGrab`, `FreeGrab`.
  - Matching rules: `GrabMatchesSecond`, `GrabSupersedesSecond`, `GrabsAreIdentical`.
  - Passive list management: `AddPassiveGrabToList`, `DeletePassiveGrabFromList`.
  - Debug/admin utilities: `PrintDeviceGrabInfo`, `UngrabAllDevices`.
- **Dependencies:** Device/window/cursor structs, XI2 mask helpers, XACE access checks, resource DB (`AddResource`, `FreeResource`).
- **Integration role:** Arbitration layer for event delivery ownership and input freeze/sync semantics.
- **Risks:** Complex combinatorics around `AnyKey`/`AnyModifier`/XIAny* matching; allocation rollback path in deletion/update logic is intricate.
- **Study notes:** Validate behavior against request handlers in input extension/core grab request code.

---

### `sources/graphics/xserver/dix/initatoms.c`
- **Purpose:** Generated initializer for predeclared core atoms with fixed numeric IDs.
- **Important symbols/config:** `MakePredeclaredAtoms()` with strict `MakeAtom(..., id)==XA_*` checks; `AtomError()` on mismatch.
- **Dependencies:** Atom subsystem (`MakeAtom`, `AtomError`), X atom constants.
- **Integration role:** Protocol ABI stability guard at server init.
- **Risks:** Must remain generated/synchronized; manual edits imply protocol breakage.
- **Study notes:** Treat as generated artifact; inspect atom generation tooling rather than editing here.

---

### `sources/graphics/xserver/dix/inpututils.c`
- **Purpose:** Shared input utility layer: mapping changes, valuator-mask manipulation, XI2 event masks, event initializers/state helpers, input option list utilities, fixed-point conversion.
- **Important symbols/config:**
  - Mapping ops: `ApplyPointerMapping`, `change_modmap`, `generate_modkeymap`.
  - Valuator API: `valuator_mask_*` suite (set/get/copy/unaccelerated handling).
  - XI2 mask API: `xi2mask_*` suite.
  - Event helpers: `verify_internal_event`, `init_device_event`, `event_set_state`.
  - Geometry helpers: `point_on_screen`, `update_desktop_dimensions`.
- **Dependencies:** XKB, XACE, `event_filters` table, `screenInfo`, list macros, pixman fixed-point helpers.
- **Integration role:** Foundational helper module used heavily by `getevents.c`, grabs, and request handlers.
- **Risks:**
  - Mask APIs require type-discipline (accelerated/unaccelerated mixing warnings).
  - Bitmask bounds rely on `BUG_WARN`/call-site correctness.
  - Mapping changes can partially propagate (by design) across master/slave sets.
- **Study notes:** This file defines key invariants for valuator representation; read before changing event-generation math.

---

### `sources/graphics/xserver/dix/main.c`
- **Purpose:** Main DIX server lifecycle loop (`dix_main`): initialize, run dispatch, teardown, and optionally regenerate server generation.
- **Important symbols/config:** Generation loop, `Init*`/`Close*` sequencing, `RootWindowFinalizeCallback`, `dispatchException` handling, root cursor/font setup.
- **Dependencies:** Almost every DIX/OS/output/input subsystem; PanoramiX and optional DPMS paths.
- **Integration role:** Orchestrator of server boot/runtime/shutdown order and resource ownership boundaries.
- **Risks:** Initialization/teardown ordering is safety-critical; subtle leaks or use-after-free if order changes.
- **Study notes:** For any subsystem bug, locate its init/close position here first.

---

### `sources/graphics/xserver/dix/meson.build`
- **Purpose:** Build definition for DIX static libs and runtime protocol registry install.
- **Important symbols/config:** `srcs_dix` compilation unit list, optional `with_dtrace` object generation, `libxserver_dix`, `libxserver_main`, install of `protocol.txt`.
- **Dependencies:** Meson vars `inc`, `common_dep`, dtrace tool/template/header.
- **Integration role:** Declares compilation membership and generated instrumentation artifacts.
- **Risks:** File list drift can silently omit source from build; dtrace option mismatches can break platform-specific builds.
- **Study notes:** Use this as authoritative map of DIX source membership.

---

### `sources/graphics/xserver/dix/pixmap.c`
- **Purpose:** Pixmap allocation helpers, scratch pixmap compatibility API, shared-pixmap handoff, and dirty-tracking synchronization.
- **Important symbols/config:**
  - Scratch APIs now direct allocate/free (`GetScratchPixmapHeader`, `FreeScratchPixmapHeader`).
  - Screen sizing/allocation: `PixmapScreenInit`, `AllocatePixmap`, `FreePixmap`.
  - Sharing: `PixmapShareToSecondary`, `PixmapUnshareSecondaryPixmap`.
  - Dirty tracking/sync: `PixmapStartDirtyTracking`, `PixmapSyncDirtyHelper`, rotation-aware copy/composite path.
- **Dependencies:** Screen pixmap hooks, Damage, Region, RandR transforms, Render Picture API.
- **Integration role:** Core bridge between drawable memory management and multi-screen/secondary update propagation.
- **Risks:** Rotation/transform path complexity; shared-backing ownership/refcount correctness is critical.
- **Study notes:** Follow dirty list lifecycle on screen struct and damage callback destruction path.

---

### `sources/graphics/xserver/dix/privates.c`
- **Purpose:** Infrastructure for typed private-data slots across server object classes (global and screen-specific), including dynamic key registration and storage resizing.
- **Important symbols/config:**
  - Key registries: `global_keys[]`, `screenSpecificPrivates`.
  - Registration APIs: `dixRegisterPrivateKey`, `dixRegisterScreenPrivateKey`, `dixRegisterScreenSpecificPrivateKey`.
  - Allocation/free/init helpers for objects and standalone private blocks.
  - Fixup machinery for already-allocated objects (`fixupScreens`, `fixupServerClient`, etc.).
- **Dependencies:** Object structs (window/pixmap/gc/cursor/device/extension/etc.), resource lookups, screen/global lifecycle.
- **Integration role:** Enables extension/core modules to attach per-object state without ABI-breaking struct edits.
- **Risks:** Offset/fixup logic is subtle; wrong ordering during early allocation can corrupt private chains.
- **Study notes:** Understand `PRIVATE_XSELINUX` special-case growth first; it drives cross-type offset shifts.

---

### `sources/graphics/xserver/dix/property.c`
- **Purpose:** Window property subsystem: lookup, change, rotate, delete, list, and get request handlers plus security hooks and notifications.
- **Important symbols/config:**
  - Core ops: `dixLookupProperty`, `dixChangeWindowProperty`, `DeleteProperty`, `DeleteAllWindowProperties`.
  - Requests: `ProcChangeProperty`, `ProcGetProperty`, `ProcListProperties`, `ProcDeleteProperty`, `ProcRotateProperties`.
  - Notification path: `deliverPropertyNotifyEvent`, `PropertyStateCallback`.
- **Dependencies:** Window optional property list, XACE access control, dispatch/reply swap helpers.
- **Integration role:** Implements X11 property semantics and emits `PropertyNotify`.
- **Risks:** Append/prepend buffer growth and rollback logic must preserve old state on security hook failure; type/format checks are strict but easy to regress.
- **Study notes:** Focus on access mode transitions (`DixWriteAccess` vs `DixBlendAccess` + `DixPostAccess`) for security-sensitive behavior.

---

### `sources/graphics/xserver/dix/protocol.txt`
- **Purpose:** Registry mapping numeric request/event/error opcodes to extension/object names for server protocol naming.
- **Important symbols/config:** Line format `R/V/E + number + extension:name`; includes core X11 and many extensions (XI, RandR, Render, etc.).
- **Dependencies:** Installed as runtime data (`meson.build`), likely consumed by tooling/introspection/debug paths.
- **Integration role:** Canonical name map for protocol identifiers; marked security-sensitive permissions-wise.
- **Risks:** Staleness or mismatch with real protocol tables can mislead tooling/diagnostics.
- **Study notes:** Cross-check against extension registration code when adding/changing protocol operations.


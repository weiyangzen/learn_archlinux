# Research: sources/graphics/xserver/xfixes/disconnect.c

Source group: `group-022531-40884abf58ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/xfixes/cursor.c`

- **Purpose:** Implements XFixes cursor-related protocol handlers: cursor event subscription, cursor image/name retrieval, cursor replacement, hide/show semantics, and pointer barrier create/destroy dispatch hooks.
- **Important symbols/configuration:** `CursorVisible`, `EnableCursor`; per-screen private `CursorScreenRec` (wrapped `DisplayCursor`/`CloseScreen`, hide-count list); resource types `CursorClientType`, `CursorHideCountType`, `CursorWindowType`; global subscriber list `cursorEvents`; request handlers `ProcXFixes*Cursor*`, `ProcXFixesCreate/DestroyPointerBarrier`.
- **Dependencies:** DIX resource/dispatch APIs (`dixLookup*`, `AddResource`, `FreeResource`, `CreateNewResourceType`), input/mipointer cursor state (`PickPointer`, sprite fields), XACE hooks (`XaceHookResourceAccess`, `XaceHookScreenAccess`), XI barriers (`XICreatePointerBarrier`, `XIDestroyPointerBarrier`), window/input internals.
- **Integration role:** Core of XFixes cursor functionality; hooks screen cursor rendering path to enforce hide logic and emit `XFixesCursorNotify` events; ties client lifecycle/resource cleanup to event registrations and per-screen hide counters.
- **Risks:** Global mutable state (`cursorEvents`, `CursorVisible`) and screen wrapping are sensitive to init/teardown ordering; hide-count correctness depends on balanced client calls/resources; `ReplaceCursor()` scans all clients/resources (costly on large servers); cursor image packing has bit-order assumptions.
- **Study notes:** Track `CursorDisplayCursor()` first (actual visibility decision + event emission), then `ProcXFixesHideCursor/ShowCursor` (policy + counters), then `ReplaceCursor*` for system-wide cursor substitution behavior.

## FILE: `sources/graphics/xserver/xfixes/disconnect.c`

- **Purpose:** Adds per-client XFixes “disconnect mode” state and query/set protocol operations.
- **Important symbols/configuration:** `ClientDisconnectPrivateKeyRec`; `ClientDisconnectRec { disconnect_mode }`; handlers `ProcXFixesSetClientDisconnectMode`, `ProcXFixesGetClientDisconnectMode`; policy check `XFixesShouldDisconnectClient`.
- **Dependencies:** Client private storage (`dixRegisterPrivateKey`, `dixLookupPrivate`), global server termination signal `dispatchExceptionAtReset` with `DE_TERMINATE`, protocol flag `XFixesClientDisconnectFlagTerminate`.
- **Integration role:** Small policy module used by broader client teardown/reset logic to decide whether a client should be disconnected when server is terminating.
- **Risks:** No validation of `stuff->disconnect_mode` bitfield in setter; behavior is currently narrowly tied to terminate path only.
- **Study notes:** Read with server reset/dispatch teardown code to see where `XFixesShouldDisconnectClient()` is consumed.

## FILE: `sources/graphics/xserver/xfixes/meson.build`

- **Purpose:** Defines XFixes build unit and static library composition.
- **Important symbols/configuration:** `srcs_xfixes` list; `static_library('libxserver_xfixes', ...)`; uses `inc` include dirs and `common_dep`.
- **Dependencies:** Meson build system; upstream variables `inc` and `common_dep` from parent build context.
- **Integration role:** Build-time aggregation point for all XFixes implementation files.
- **Risks:** Source list drift can silently omit new handlers/modules if not updated.
- **Study notes:** Useful checklist when mapping protocol handlers to object files.

## FILE: `sources/graphics/xserver/xfixes/region.c`

- **Purpose:** Implements XFixes region object lifecycle and region manipulation protocol operations (create/import/combine/invert/translate/fetch/apply to GC/window/picture).
- **Important symbols/configuration:** `RegionResType`; `XFixesRegionCopy`; many `ProcXFixes*Region*` handlers; shape/clip setters (`ProcXFixesSetGCClipRegion`, `ProcXFixesSetWindowShapeRegion`, `ProcXFixesSetPictureClipRegion`); `PANORAMIX` overrides.
- **Dependencies:** Region APIs (`RegionCreate/Copy/Union/Intersect/Subtract/Inverse/Translate/Reset`), window shape/render subsystems, GC clip machinery, picture/render checks (`VERIFY_PICTURE`, `SetPictureClipRegion`), resource lookup/ownership.
- **Integration role:** Backs XFixes v2+ region protocol as server-side mutable resource type; bridges region objects into X Shape/Render/GC workflows.
- **Risks:** Many allocation paths with early returns (needs consistent ownership handling); coordinate math/16-bit clamping in invert/expand can surprise callers; PanoramiX path mutates request fields per-screen and relies on careful re-translation.
- **Study notes:** Start with `XFixesRegionInit` + `VERIFY_REGION` macro usage, then group handlers by function class: creation/import, algebra ops, fetch, subsystem application.

## FILE: `sources/graphics/xserver/xfixes/saveset.c`

- **Purpose:** Implements XFixes wrapper for changing save-set behavior with extra target/map semantics.
- **Important symbols/configuration:** `ProcXFixesChangeSaveSet`; validation of `mode`, `target`, `map`; calls `AlterSaveSetForClient`.
- **Dependencies:** Window lookup/access control (`dixLookupWindow`, `DixManageAccess`), core save-set engine.
- **Integration role:** Thin protocol adaptation layer between XFixes request format and core save-set mutation API.
- **Risks:** Minimal local logic; correctness mostly delegated to `AlterSaveSetForClient`.
- **Study notes:** Useful as an example of strict request validation before delegating to core DIX operations.

## FILE: `sources/graphics/xserver/xfixes/select.c`

- **Purpose:** Implements selection-notify subscription and event delivery for XFixes selection ownership lifecycle events.
- **Important symbols/configuration:** Resource types `SelectionClientType`, `SelectionWindowType`; global list `selectionEvents`; callback registration state `SelectionCallbackRegistered`; callback `XFixesSelectionCallback`; handlers `ProcXFixesSelectSelectionInput`, `SXFixesSelectionNotifyEvent`.
- **Dependencies:** Selection subsystem (`Selection`, `SelectionCallback`, `dixLookupSelection`), callback framework (`AddCallback`/`DeleteCallback`), DIX resources for auto-cleanup on client/window destruction.
- **Integration role:** Converts internal selection state transitions into XFixes wire events filtered by per-client/per-window masks.
- **Risks:** Global linked-list subscriber model may scale poorly with many watchers; callback registration/unregistration must stay consistent with list emptiness.
- **Study notes:** Follow `XFixesSelectSelectionInput()` and `CheckSelectionCallback()` together; lifecycle cleanup (`SelectionFreeClient/Window`) is key to preventing stale subscriptions.

## FILE: `sources/graphics/xserver/xfixes/xfixes.c`

- **Purpose:** Central extension bootstrap and dispatch: version negotiation, opcode-to-handler tables, swapped-endian dispatch, extension/event/error registration.
- **Important symbols/configuration:** `XFixesReqCode`, `XFixesEventBase`, `XFixesErrorBase`; `XFixesClientPrivateKeyRec` with per-client negotiated major version; `version_requests[]` gate; `ProcXFixesVector` and `SProcXFixesVector`; `XFixesExtensionInit`; optional `PanoramiXFixesInit/Reset`.
- **Dependencies:** Extension framework (`AddExtension`, `EventSwapVector`), protocol version helpers (`version_compare`), module init calls (`XFixesSelectionInit`, `XFixesCursorInit`, `XFixesRegionInit`, `XFixesClientDisconnectInit`), resource error mapping for region/barrier types.
- **Integration role:** Entry point connecting all XFixes submodules to X server dispatch and client compatibility behavior across protocol versions 1–6.
- **Risks:** Request gating relies on `version_requests[]` alignment with opcode table ordering; mismatch can expose or block wrong requests.
- **Study notes:** Verify opcode ordering against `xfixesproto.h` constants when auditing version behavior.

## FILE: `sources/graphics/xserver/xfixes/xfixes.h`

- **Purpose:** Public internal header for shared XFixes region/error interfaces and verification helpers.
- **Important symbols/configuration:** `RegionResType`, `XFixesErrorBase` externs; `VERIFY_REGION` and `VERIFY_REGION_OR_NONE` macros; `XFixesRegionCopy` declaration.
- **Dependencies:** DIX resource lookup (`dixLookupResourceByType`), `resource.h`, and `xibarriers.h`.
- **Integration role:** Common contract used by multiple XFixes source files for region resource validation and cross-module symbol access.
- **Risks:** Macro-based early returns can obscure control flow; callers must respect required return type/context.
- **Study notes:** Keep macro semantics in mind when tracing error paths in region/cursor code.

## FILE: `sources/graphics/xserver/xfixes/xfixesint.h`

- **Purpose:** Internal umbrella header declaring XFixes client state, dispatch vectors, and all per-request handler prototypes.
- **Important symbols/configuration:** `XFixesClientRec { major_version }`; `GetXFixesClient` macro (uses `XFixesClientPrivateKey`); `ProcXFixesVector` extern; full prototype inventory for save-set, selection, cursor, region, barrier, disconnect, and PanoramiX hooks.
- **Dependencies:** Core X server headers (`dixstruct.h`, `extnsionst.h`, window/selection types), protocol header `<X11/extensions/xfixesproto.h>`, shared `xfixes.h`.
- **Integration role:** Declares cross-file interfaces and keeps opcode handler signatures consistent for both native and swapped dispatch.
- **Risks:** Comment drift and prototype drift can cause silent integration bugs; note minor comment typo (`/* Region objects (Version 2* */`) indicating documentation hygiene issues.
- **Study notes:** Good map for navigating module boundaries; pair with `xfixes.c` vector tables to trace runtime call paths quickly.


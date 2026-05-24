# Research: sources/graphics/xserver/hw/xquartz/xpr/appledristr.h

Source group: `group-022487-3231edfdede4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/xpr/appledri.c`
- Purpose: Server-side Apple-DRI X extension dispatcher and wire-protocol handling (query/version/auth/surface/pixmap ops + event swap setup).
- Important symbols/config: `AppleDRIExtensionInit`, `ProcAppleDRIDispatch`/`SProcAppleDRIDispatch`, `surface_notify`, `DRIReqCode`/`DRIEventBase`/`DRIErrorBase`, `AppleDRIClientNotLocal` gating.
- Dependencies: Xorg extension machinery (`AddExtension`, `WriteToClient`, `WriteEventsToClient`), DRI backend (`dri.c` APIs), byte-swap helpers, `x-hash` pointer/int conversion helpers.
- Integration role: Translates client requests into `dri.c` actions and pushes `xAppleDRINotifyEvent` back to clients.
- Risks: Local-only enforcement is critical security boundary; protocol swap correctness is brittle; `client->index` round-trip via pointer conversion assumes valid client table index lifecycle.
- Study notes: This is the protocol “front door”; backend lifecycle/memory behavior is in `dri.c`.

### `sources/graphics/xserver/hw/xquartz/xpr/appledri.h`
- Purpose: Public Apple-DRI protocol constants and client API declarations.
- Important symbols/config: request opcodes (`X_AppleDRI*`), event/error constants, `XAppleDRINotifyEvent`, client helpers like `XAppleDRICreateSurface`.
- Dependencies: Xlib types (`Display`, `Drawable`, `Pixmap`, `Bool`, `Time`).
- Integration role: Shared contract between client-side lib code and server extension.
- Risks: Contains legacy opcodes (`CreateSharedBuffer`, `SwapBuffers`) that may not be implemented server-side in this slice.
- Study notes: Use with `appledristr.h` for on-the-wire struct layout.

### `sources/graphics/xserver/hw/xquartz/xpr/appledristr.h`
- Purpose: Wire structs/sizes for Apple-DRI requests/replies/events used by server internals.
- Important symbols/config: `APPLEDRINAME`, protocol version macros, `xAppleDRI*Req/Reply`, `xAppleDRINotifyEvent`.
- Dependencies: `appledri.h`, X11 fixed-width protocol types (`CARD*`, `BYTE`, `BOOL`).
- Integration role: Ensures server/client binary layout compatibility.
- Risks: Layout mismatches are catastrophic; notable typo-like macro `zx_xAppleDRIAuthConnectionReply` suggests historical drift.
- Study notes: Compare these sizes with runtime `sizeof` checks in `appledri.c`.

### `sources/graphics/xserver/hw/xquartz/xpr/dri.c`
- Purpose: Core XQuartz DRI backend: screen init/wrapping, surface lifecycle, notifications, shared pixmap buffer creation.
- Important symbols/config: private keys (`DRIScreenPrivKeyRec`, etc.), `DRIDrawablePrivResType`, `surface_hash`, `DRICreateSurface`/`DRIDestroySurface`, `DRISurfaceNotify`, SHM pixmap path via `shm_open`.
- Dependencies: Xorg drawable/resource/private APIs, rootless window helpers, Xplugin surface/window APIs, `x-hash`, `x-hook`, `driWrap`.
- Integration role: Implements actual direct-rendering objects that `appledri.c` exposes over protocol.
- Risks: Resource lifecycle is complex (`FreeResourceByType` recursion patterns); SHM names/permissions and cleanup must stay correct; destruction paths must avoid stale private pointers.
- Study notes: Follow `DRICreateSurface -> DRIUpdateSurface -> DRISurfaceNotify -> DRIDrawablePrivDelete` for full lifecycle reasoning.

### `sources/graphics/xserver/hw/xquartz/xpr/dri.h`
- Purpose: Internal server DRI API declarations used across xpr modules.
- Important symbols/config: exported lifecycle entry points (`DRIScreenInit`, `DRIFinishScreenInit`, `DRICreateSurface`, `DRICreatePixmap`, etc.), `DRISurfaceNotifyArg`, wrapped function struct.
- Dependencies: X screen/drawable types, Xplugin IDs, `appledri.h`.
- Integration role: Interface boundary between extension/frontend code and DRI implementation.
- Risks: Signature mismatch here can silently break cross-file contracts.
- Study notes: This header maps almost one-to-one to functions in `dri.c`.

### `sources/graphics/xserver/hw/xquartz/xpr/driWrap.c`
- Purpose: GC op wrapping layer to redirect pixmap drawing into DRI shared buffers when present.
- Important symbols/config: `DRISurfaceSetDrawable`/`DRISurfaceRestoreDrawable`, `driGCOps` replacement table, `DRICreateGC`, `DRIWrapInit`.
- Dependencies: Xorg GC internals (`GCOps`, `CreateGC`), pixmap internals (`devKind`, `devPrivate`), `DRIGetPixmapData`.
- Integration role: Makes normal X rendering paths update SHM-backed pixmaps used by GLX/DRI consumers.
- Risks: Any missed wrap/unwrap/restore path can corrupt GC state or drawable backing pointers.
- Study notes: Pattern repeats across all GC ops: save drawable, unwrap GC, call original op, rewrap, restore.

### `sources/graphics/xserver/hw/xquartz/xpr/driWrap.h`
- Purpose: Minimal declaration for `DRIWrapInit`.
- Important symbols/config: `DRIWrapInit(ScreenPtr)`.
- Dependencies: `scrnintstr.h`.
- Integration role: Lets `dri.c` finalize wrap installation.
- Risks: Include guard is incomplete (`#ifndef DRIWRAP_H` without `#define DRIWRAP_H`), allowing repeated inclusion.
- Study notes: Small file but guard defect is worth fixing in maintenance passes.

### `sources/graphics/xserver/hw/xquartz/xpr/dristruct.h`
- Purpose: DRI private structure definitions and access macros.
- Important symbols/config: `DRIDrawablePrivRec`, `DRIScreenPrivRec`, macros `DRI_DRAWABLE_PRIV_FROM_WINDOW/PIXMAP`, `DRI_SCREEN_PRIV`.
- Dependencies: `dri.h`, `x-list.h`, Xorg private storage APIs.
- Integration role: Shared internal state model for `dri.c` and protocol handlers.
- Risks: Macro-heavy access depends on private-key correctness and drawable type checks.
- Study notes: `notifiers` list is central to surface event fanout.

### `sources/graphics/xserver/hw/xquartz/xpr/meson.build`
- Purpose: Builds `libXquartzXpr` static library and lists source membership.
- Important symbols/config: source list includes DRI, xpr window/cursor/event/frame/screen, and utility containers (`x-hash`, `x-hook`, `x-list`); `-DXQUARTZ`; include dirs for rootless/pseudoramiX.
- Dependencies: `xproto_dep`, `pixman_dep`.
- Integration role: Aggregates this subsystem into XQuartz server build.
- Risks: Missing file in list or include dirs causes partial feature breakage.
- Study notes: Good quick index of module boundaries.

### `sources/graphics/xserver/hw/xquartz/xpr/x-hash.c`
- Purpose: Lightweight generic hash table with optional custom hash/compare/destroy callbacks.
- Important symbols/config: `x_hash_table_struct`, split-on-load-factor via prime bucket table, core ops (`insert/replace/remove/lookup/foreach`).
- Dependencies: `x-list` for node storage and bucket chains.
- Integration role: Used by DRI (`surface_hash`) and XPR frame lookup (`window_hash`).
- Risks: Pointer/int key conventions rely on caller discipline; resize failure silently skips split (degrades performance, not correctness).
- Study notes: Uses compact “item as list node” encoding (`ITEM_KEY` in `next` field), non-obvious but intentional.

### `sources/graphics/xserver/hw/xquartz/xpr/x-hash.h`
- Purpose: Hash table API + pointer/unsigned-int conversion helpers.
- Important symbols/config: `x_hash_fun`, `x_compare_fun`, `x_destroy_fun`, `x_cvt_uint_to_vptr`, `x_cvt_vptr_to_uint` (asserts round-trip safety).
- Dependencies: `x-list.h` for `X_PFX`/`X_EXTERN` naming/export conventions.
- Integration role: Common utility contract for window/surface maps.
- Risks: Conversion helpers are only safe for integer-like pseudo-pointers, not arbitrary pointers.
- Study notes: Assertions here are important diagnostics for misuse/corruption.

### `sources/graphics/xserver/hw/xquartz/xpr/x-hook.c`
- Purpose: Callback-list utility storing `(function, data)` pairs and running/removing them.
- Important symbols/config: `hook_add`, `hook_remove`, `hook_run`, `hook_free`.
- Dependencies: `x-list`.
- Integration role: DRI surface notifier management (`DRIDrawablePrivRec.notifiers`).
- Risks: `hook_run` iterates live list; mutation during callbacks could invalidate iteration assumptions.
- Study notes: Removal first builds a delete list, then removes, avoiding in-loop structure corruption.

### `sources/graphics/xserver/hw/xquartz/xpr/x-hook.h`
- Purpose: Public declarations for hook utility.
- Important symbols/config: `x_hook_function` type + add/remove/run/free APIs.
- Dependencies: `x-list.h`.
- Integration role: Reused notifier abstraction across xpr modules.
- Risks: No ownership semantics encoded in type signatures; callers must manage callback/data lifetime.
- Study notes: Very small but central to event fanout plumbing.

### `sources/graphics/xserver/hw/xquartz/xpr/x-list.c`
- Purpose: Custom singly-linked list implementation with freelist allocator.
- Important symbols/config: freelist block allocator (`NODES_PER_BLOCK`), pthread mutex protection, standard operations (`prepend`, `remove`, `sort`, etc.).
- Dependencies: `pthread`, `x-list.h`.
- Integration role: Foundation container for hooks and hash buckets.
- Risks: `list_map` appears buggy (result of `list_prepend` not assigned to `ret`), likely always returns empty list; global freelist never returns blocks to system (intentional pool, but memory persists).
- Study notes: Thread safety exists around freelist allocation/free, not around external list ownership.

### `sources/graphics/xserver/hw/xquartz/xpr/x-list.h`
- Purpose: List node type and API declarations; namespace/export macros.
- Important symbols/config: `x_list { void *data; x_list *next; }`, `X_PFX`, `X_EXTERN`.
- Dependencies: none external beyond C headers included by users.
- Integration role: Core utility ABI for `x-hash`/`x-hook`.
- Risks: `X_EXTERN __private_extern__` is toolchain/visibility-specific (Darwin-centric).
- Study notes: Keep this API stable; many utility modules layer atop it.

### `sources/graphics/xserver/hw/xquartz/xpr/xpr.h`
- Purpose: Central XPR interface header for Quartz rootless mode integration.
- Important symbols/config: init hooks (`QuartzModeBundleInit`, `xprInit`, `AppleDRIExtensionInit`, `xprAppleWMInit`), cursor controls, level maps (`normal_window_levels`, `rooted_window_levels`), `DEBUG_LOG`.
- Dependencies: `windowstr.h`, `screenint.h`, `Xplugin.h`, Darwin/XQuartz globals.
- Integration role: Shared declaration hub for xpr* modules.
- Risks: Window-level arrays encode policy; mismatch with AppleWM constants can cause stacking anomalies.
- Study notes: Good high-level map of subsystem entry points.

### `sources/graphics/xserver/hw/xquartz/xpr/xprAppleWM.c`
- Purpose: Adapter between AppleWM extension and Xplugin/rootless window operations.
- Important symbols/config: `xprSetWindowLevel`, `xprAttachTransient`, `xprFrameDraw`, `xprAppleWMProcs`.
- Dependencies: AppleWM extension interfaces, rootless frame lookup, Xplugin window config/frame APIs.
- Integration role: Supplies AppleWM procedure table via `AppleWMExtensionInit`.
- Risks: Level validation and frame lookup failures return X errors; relies on correct rootless/window record state.
- Study notes: Stacking level policy mirrors arrays in `xpr.h`.

### `sources/graphics/xserver/hw/xquartz/xpr/xprCursor.c`
- Purpose: Cursor bridge from X cursor representation to native Quartz/Xplugin cursor APIs.
- Important symbols/config: `load_cursor`, `QuartzSetCursor`, `QuartzWarpCursor`, `QuartzInitCursor`, sprite func overrides.
- Dependencies: X cursor/pointer internals, Darwin globals/events, `xp_set_cursor`/show/hide APIs.
- Integration role: Keeps cursor rendering/warping coherent between X server and macOS compositor.
- Risks: Cursor conversion path has endian/bit-order complexity; uses `FatalError` on allocation failure in hot paths.
- Study notes: ARGB cursor fast path exists; monochrome path expands source+mask manually.

### `sources/graphics/xserver/hw/xquartz/xpr/xprEvent.c`
- Purpose: Handles XQuartz-specific mode events and forwards to rootless/window actions.
- Important symbols/config: `QuartzModeEventHandler`, subtypes `kXquartzWindowState`, `kXquartzWindowMoved`, `kXquartzBringAllToFront`.
- Dependencies: rootless APIs, dispatch queue, Xplugin helper call `xp_window_bring_all_to_front`.
- Integration role: Runtime event bridge between Quartz-side notifications and X-side state updates.
- Risks: Async bring-to-front is fire-and-forget; ordering relative to other events may matter.
- Study notes: Very focused module; full event subscription is configured in `xprScreen.c`.

### `sources/graphics/xserver/hw/xquartz/xpr/xprEvent.h`
- Purpose: Declaration for `QuartzModeEventHandler`.
- Important symbols/config: single handler prototype.
- Dependencies: `XQuartzEvent`, `DeviceIntPtr` types expected from included contexts.
- Integration role: Links screen/input pipeline to this event handler.
- Risks: Minimal; mostly type-coupling to surrounding headers.
- Study notes: Companion of `xprEvent.c`, no extra logic.

### `sources/graphics/xserver/hw/xquartz/xpr/xprFrame.c`
- Purpose: Rootless frame backend implementation over Xplugin windows (create/move/resize/restack/draw/update/hide).
- Important symbols/config: `xprRootlessProcs`, `window_hash` (`xp_window_id -> RootlessWindowRec`), serial dispatch queue for hash access, `_NATIVE_WINDOW_ID` atom helper, `no_configure_window` test knob.
- Dependencies: rootless framework, Xplugin window/surface ops, AppleWM helpers, property APIs, `x-hash`, Grand Central Dispatch.
- Integration role: Core concrete implementation used by `RootlessInit`.
- Risks: Mixed sync/async hash operations can complicate lifecycle reasoning; lock/unlock window failures are severe (some downgraded to `ErrorF`).
- Study notes: Key place for native window identity propagation and stacking behavior.

### `sources/graphics/xserver/hw/xquartz/xpr/xprScreen.c`
- Purpose: XPR display-mode bootstrap and screen integration (display discovery, Xplugin init, event registration, DRI/AppleWM hookup, screen setup/update).
- Important symbols/config: `XP_NO_DEFERRED_UPDATES`, `xprOpenGLBundle="glxCGL.bundle"`, `eventHandler`, `xprDisplayInit`, `xprAddScreen`, `xprSetupScreen`, `xprModeProcs`.
- Dependencies: CoreGraphics display APIs, Xplugin event system, pseudoramiX, rootless, DRI, AppleWM, Quartz globals.
- Integration role: Top-level wiring point that installs XPR mode into `quartzProcs` via `QuartzModeBundleInit`.
- Risks: Display geometry/menu-bar adjustments are policy-heavy and macOS-version-sensitive; event handler fallthrough for surface events is intentional but easy to misread.
- Study notes: Start here for subsystem boot flow; then drill into `xprFrame.c` and `dri.c` for mechanics.


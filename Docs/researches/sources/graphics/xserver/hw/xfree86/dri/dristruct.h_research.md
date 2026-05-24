# Research: sources/graphics/xserver/hw/xfree86/dri/dristruct.h

Source group: `group-022378-38a9b5401203`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/dri/dri.c`

- **Purpose**: Core server-side DRI runtime for Xorg/XFree86 path. It owns DRM master open/close, SAREA setup, context/drawable lifecycle, lock discipline, wrapped screen hooks, and driver callback orchestration.
- **Important symbols/configuration**:
  - Global/private keys and resource types: `DRIScreenPrivKey`, `DRIWindowPrivKey`, `DRIDrawablePrivResType`, `DRIContextPrivResType`.
  - DRM bootstrap: `DRIOpenDRMMaster`, `DRIOpenDRMCleanup`, `DRIDRMServerInfo`.
  - Screen lifecycle: `DRIScreenInit`, `DRIFinishScreenInit`, `DRICloseScreen`.
  - Context path: `DRICreateContextPriv*`, `DRIDestroyContextPriv`, `DRISwapContext`, dummy context helpers.
  - Drawable path: `DRICreateDrawable`, `DRIDestroyDrawable`, `DRIGetDrawableInfo`, `DRIClipNotify`.
  - Locking/state sync: `DRILock`, `DRIUnlock`, `DRILockTree`, `DRISpinLockTimeout`, drawable stamp (`DRIDrawableValidationStamp`).
  - Wrapped hooks: `WindowExposures`, `CopyWindow`, `ClipNotify`, `AdjustFrame`, plus CRTC notify wrapper.
- **Dependencies**:
  - Heavy X server internals (`dix*`, `screenInfo`, resource manager, window tree traversal, pointer/cursor APIs).
  - `libdrm` APIs (`drmOpen`, `drmSetInterfaceVersion`, `drmAddMap`, `drmMap`, context/drawable/auth/tag/signal APIs).
  - DDX-provided callbacks in `DRIInfoRec` (`CreateContext`, `SwapContext`, `InitBuffers`, `MoveBuffers`, transitions, etc.).
- **Integration role**:
  - Acts as the implementation behind XF86DRI protocol handlers in `xf86dri.c`.
  - Bridges kernel DRM objects and X drawable/context objects.
  - Publishes shared state via SAREA and keeps cliprect/frame info synchronized.
- **Risks**:
  - Concurrency and lock-order sensitivity (`DRM_LOCK`, spin locks, SIGIO context switching).
  - Legacy paths (`PBuffer`/pixmap marked `NOT_DONE`) leave partial feature surface.
  - Manual resource ownership/refcounting across client death paths is error-prone.
  - Stamp wrap/eviction logic in drawable table is subtle and easy to regress.
- **Study notes**:
  - Trace one full request path: `ProcXF86DRICreateDrawable` → `DRICreateDrawable` → `DRIGetDrawableInfo` updates.
  - Verify cleanup symmetry in failure branches of `DRIScreenInit`.
  - Map driver swap modes (`DRI_HIDE_X_CONTEXT`, `DRI_SERVER_SWAP`, `DRI_KERNEL_SWAP`) to expected context transitions.

## `sources/graphics/xserver/hw/xfree86/dri/dri.h`

- **Purpose**: Public DRI server header defining API contracts, versioning, enums, callback signatures, and the `DRIInfoRec` driver interface.
- **Important symbols/configuration**:
  - Version macros: `DRIINFO_MAJOR_VERSION 5`, `MINOR 4`, `PATCH 0`.
  - Core enums/constants: `DRISyncType`, `DRIContextType`, `DRIContextFlags`, `DRISwapMethod`, `DRIWindowRequests`.
  - `DRIWrappedFuncsRec` wrapper contract for screen hooks.
  - `DRIInfoRec` fields: callback vtable + device/SAREA/framebuffer/context sizing + optional behaviors (`allocSarea`, `keepFDOpen`, tex offset funcs, `dontMapFrameBuffer`).
  - Exported entry points for init/lifecycle/context/drawable/device/locking helpers.
- **Dependencies**:
  - X server core types (`ScreenPtr`, `WindowPtr`, `DrawablePtr`, etc.), `xf86dri.h`, DRM scalar types.
- **Integration role**:
  - Shared contract between generic DRI core (`dri.c`), extension dispatch (`xf86dri.c`), and DDX driver implementations.
- **Risks**:
  - ABI sensitivity: field order/append-only expectations in `DRIInfoRec`.
  - Mixed historical version semantics (notes about old XF86DRI vs DRIINFO versioning) can confuse compatibility work.
- **Study notes**:
  - Treat `DRIInfoRec` as the primary driver integration checklist.
  - Confirm any new field additions follow “append-only + version bump” guidance in comments.

## `sources/graphics/xserver/hw/xfree86/dri/dristruct.h`

- **Purpose**: Internal private structures/macros for per-window, per-screen, per-entity DRI state.
- **Important symbols/configuration**:
  - Lookup macros: `DRI_DRAWABLE_PRIV_FROM_WINDOW`, `DRI_SCREEN_PRIV`, `DRI_ENT_PRIV`.
  - `DRIDrawablePrivRec`: DRM drawable handle, SAREA index, refcount, visible rect count.
  - `_DRIContextPrivRec`: kernel context handle + context flags/store pointer.
  - `DRIScreenPrivRec`: central runtime state (SAREA pointers, contexts, wrapped hooks, drawable table, lock refs, SIGIO flags).
  - `DRIEntPrivRec`: per-entity shared master FD/SAREA/lock tracking/reference ownership.
- **Dependencies**:
  - Depends on `xf86drm.h`, `xf86Crtc.h`, and private key globals declared in `dri.c`.
- **Integration role**:
  - Data model used across nearly all `dri.c` operations; defines how shared vs per-screen resources are coordinated.
- **Risks**:
  - High coupling to global keys/indexes and server private storage; misuse can become null-deref or stale-pointer bugs.
  - Fixed `DRIDrawables[SAREA_MAX_DRAWABLES]` ties runtime behavior to SAREA limits.
- **Study notes**:
  - Keep a field-level map of `DRIScreenPrivRec` to the functions that mutate each field.
  - Watch pointer types like `void **hiddenContextStore`/`partial3DContextStore` when auditing memory ownership.

## `sources/graphics/xserver/hw/xfree86/dri/meson.build`

- **Purpose**: Build/install definition for DRI component in this tree.
- **Important symbols/configuration**:
  - Builds static library `xorg_dri` from `dri.c` and `xf86dri.c`.
  - Links dependencies: `common_dep`, `libdrm_dep`.
  - Installs SDK headers: `dri.h`, `sarea.h`, `dristruct.h` to `xorgsdkdir`.
- **Dependencies**:
  - Meson project-level variables (`inc`, `xorg_inc`, `xorg_c_args`, deps).
- **Integration role**:
  - Encapsulates reusable DRI server code as a static library and exports headers for downstream consumers.
- **Risks**:
  - Header install scope includes internal-ish `dristruct.h`; consumers may accidentally depend on private internals.
- **Study notes**:
  - Confirm which external modules include installed `dristruct.h` to assess API surface creep.

## `sources/graphics/xserver/hw/xfree86/dri/sarea.h`

- **Purpose**: Defines SAREA shared-memory layout between X server and DRM/clients, including lock and drawable/frame metadata.
- **Important symbols/configuration**:
  - Size/limits: `SAREA_MAX` (arch-dependent), `SAREA_MAX_DRAWABLES` (256).
  - `XF86DRISAREADrawableRec` with `stamp`/`flags`.
  - `XF86DRISAREAFrameRec` for viewport/frame data.
  - `XF86DRISAREARec`: `lock`, `drawable_lock`, drawable table, frame, `dummy_context`.
  - `XF86DRILSAREARec`: lock-only SAREA variant with extra lock slots.
- **Dependencies**:
  - `xf86drm.h` lock/context types.
- **Integration role**:
  - Binary memory contract consumed directly by `dri.c` (lock ops, drawable invalidation stamps, frame updates).
- **Risks**:
  - Layout is ABI-critical; structure changes can break server/client/kernel assumptions.
  - Fixed-size drawable table requires eviction/stamp logic under pressure.
- **Study notes**:
  - Correlate `drawableTable[].stamp` usage with `DRIGetDrawableInfo` and clip-notify invalidation strategy.

## `sources/graphics/xserver/hw/xfree86/dri/xf86dri.c`

- **Purpose**: XF86DRI X extension protocol dispatcher; marshals client requests to core DRI functions and returns protocol replies.
- **Important symbols/configuration**:
  - Request handlers: `ProcXF86DRI*` for query/open/auth/context/drawable/device operations.
  - Byte-swapped dispatch path: `SProcXF86DRIDispatch` and specific swapped handlers.
  - Local-client gate: non-local clients limited to query-style calls; others rejected with `XF86DRIClientNotLocal`.
  - Extension registration: `XFree86DRIExtensionInit`, `AddExtension`, `DRIReqCode`, `DRIErrorBase`.
  - Protocol version reporting via `SERVER_XF86DRI_*` from `protocol-versions.h`.
- **Dependencies**:
  - X extension framework (`AddExtension`, request macros, `WriteToClient`).
  - DRI core APIs in `dri.c`.
  - Protocol structs from `<X11/dri/xf86driproto.h>`.
- **Integration role**:
  - Network/protocol boundary for user-space GL stack communication with DRI core.
  - Performs validation/lookup, serializes cliprect and device-private payloads.
- **Risks**:
  - Reply sizing and padding correctness are critical; mistakes become wire-protocol breakage.
  - Security boundary relies on local-client checks and object lookup permissions.
  - Large cliprect serialization paths allocate/copy transient buffers.
- **Study notes**:
  - Compare each `ProcXF86DRI*` with matching `dri.c` function for error propagation consistency.
  - Audit `ProcXF86DRIGetDrawableInfo` clipping/filtering logic for overflow and bounds assumptions.


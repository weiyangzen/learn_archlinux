# Research: sources/graphics/xserver/include/dix-config-apple-verbatim.h

Source group: `group-022502-a88e61d02c18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/include/.gitignore`
- **Purpose & integration:** Keeps generated/overridden server headers in this include tree out of git history.
- **Key entries:** `*-config.h`, `do-not-use-config.h.in`, `xorg-server.h`, `Xserver-dtrace.h`.
- **Dependencies/config:** Tied to configure/build output and DTrace header generation.
- **Risks & study notes:** If a generated header becomes manually edited and expected in VCS, it will be silently ignored; verify build-system ownership before changing ignore patterns.

## FILE: `sources/graphics/xserver/include/Xprintf.h`
- **Purpose & integration:** Declares portable formatting helpers used across the server for allocation-safe printf-style operations and Linux-like `scnprintf`.
- **Key symbols/config:** `Xasprintf`, `Xvasprintf`, `XNFasprintf`, `XNFvasprintf`, `Xscnprintf`, `Xvscnprintf`; `_X_RESTRICT_KYWD` fallback; optional `#define asprintf/vasprintf` remap when system variants are missing.
- **Dependencies:** `stdio.h`, `stdarg.h`, `X11/Xfuncproto.h`; build macros `HAVE_ASPRINTF`, `HAVE_VASPRINTF`.
- **Risks & study notes:** Macro remapping of `asprintf` can surprise callers and conflict with external headers; review ownership/lifetime of allocated buffers and the “XNF” fatal-on-OOM semantics when tracing crash paths.

## FILE: `sources/graphics/xserver/include/Xserver.d`
- **Purpose & integration:** DTrace provider spec for X server probes (request lifecycle, client connect/auth, resource alloc/free, input/event probes).
- **Key symbols/config:** Provider `Xserver`; probes like `request__start`, `request__done`, `client__auth`, `input__event`; platform typedef shims for `pid_t`/`zoneid_t`.
- **Dependencies:** DTrace toolchain and OS-specific type availability (`__APPLE__`, `__FreeBSD__`).
- **Risks & study notes:** Probe argument ABI is explicitly `Unstable`; consumers must tolerate changes. Good anchor for performance/debug instrumentation mapping request and input paths.

## FILE: `sources/graphics/xserver/include/callback.h`
- **Purpose & integration:** Public callback manager API used by DIX subsystems for event-style extensibility.
- **Key symbols/config:** `CallbackListPtr`, `CallbackProcPtr`, `AddCallback`, `DeleteCallback`, `_CallCallbacks`, inline `CallCallbacks`, manager init/teardown.
- **Dependencies:** X11 core typedef headers (`X.h`, `Xdefs.h`, `Xproto.h`, `Xfuncproto.h`).
- **Risks & study notes:** `CallCallbacks` is a null-safe wrapper; internal reentrancy and deletion semantics live in implementation (`CallbackListRec` in `dixstruct.h`) and should be reviewed when debugging callback ordering/lifetime bugs.

## FILE: `sources/graphics/xserver/include/client.h`
- **Purpose & integration:** Client identity caching interface (PID, command name/args) attached to `Client`.
- **Key symbols/config:** `ClientIdRec`, `ReserveClientIds/ReleaseClientIds`, `DetermineClientPid`, `DetermineClientCmd`, `GetClientPid/GetClientCmdName/GetClientCmdArgs`.
- **Dependencies:** `sys/types.h`, forward `struct _Client`, optional `dix-config.h`.
- **Risks & study notes:** Fields may be unavailable (`-1`/`NULL`); callers should use getters, not direct struct access. Security-sensitive extensions (SELinux note) rely on consistent determination behavior.

## FILE: `sources/graphics/xserver/include/closure.h`
- **Purpose & integration:** Forward typedef header for several closure pointer types used across legacy internals.
- **Key symbols/config:** `LFclosurePtr`, `LFWIclosurePtr`, `OFclosurePtr`, `PTclosurePtr`, `ITclosurePtr`.
- **Dependencies:** None beyond type names.
- **Risks & study notes:** No semantics here; must inspect concrete struct definitions/uses before changing any closure-related APIs.

## FILE: `sources/graphics/xserver/include/colormap.h`
- **Purpose & integration:** Public colormap management API for creation, allocation, query/store, install state, and cleanup.
- **Key symbols/config:** Flags `IsDefault`, `AllAllocated`, `BeingCreated`; `Pixel`; APIs like `CreateColormap`, `AllocColor`, `AllocColorCells/Planes`, `FreeColors`, `StoreColors`, `ResizeVisualArray`.
- **Dependencies:** `Xproto.h`, `screenint.h`, `window.h`, and `ClientPtr`/visual types.
- **Risks & study notes:** Ownership spans screen/client/resource lifetimes; fake alloc/free helpers suggest protocol-vs-storage nuances. Good entry point for debugging color allocation exhaustion and install transitions.

## FILE: `sources/graphics/xserver/include/colormapst.h`
- **Purpose & integration:** Internal colormap structure layout used by DIX/DDX implementations.
- **Key symbols/config:** `SHAREDCOLOR`, `LOCO`, `SHCO`, `Entry`, `ColormapRec` fields for per-channel free counts, client pixel tables, and per-entry sharing/refcount.
- **Dependencies:** `colormap.h`, `screenint.h`, `privates.h`.
- **Risks & study notes:** DirectColor vs PseudoColor dual-use increases complexity; mismatched refcount/client-pixel bookkeeping can leak or corrupt colormap state. Cross-check with allocation/free functions in `colormap.h` users.

## FILE: `sources/graphics/xserver/include/cursor.h`
- **Purpose & integration:** Cursor lifecycle and pointer/screen interaction API.
- **Key symbols/config:** `CursorPtr`, `ConstCursorPtr`, `rootCursor`, refcount APIs (`RefCursor`, `UnrefCursor`, `CursorRefCount`), cursor alloc (`AllocARGBCursor`, `AllocGlyphCursor`), sprite/pointer confinement helpers.
- **Dependencies:** `misc.h`, `screenint.h`, `window.h`, `privates.h`, device forward decls.
- **Risks & study notes:** Includes explicit warning about `const` pointer typedef pitfalls. `ARGB_CURSOR` indicates alpha cursor support path; refcount misuse is a common bug vector.

## FILE: `sources/graphics/xserver/include/cursorstr.h`
- **Purpose & integration:** Internal cursor data structures and private sizing macros.
- **Key symbols/config:** `CursorBits` (source/mask/argb), `CursorRec` (colors, id, serial, name), `CursorMetricRec`, `HotSpot`, `CURSOR_BITS_SIZE`, `CURSOR_REC_SIZE`.
- **Dependencies:** `cursor.h`, `privates.h`.
- **Risks & study notes:** Dual storage (`mask/source` and `argb`) implies format-conversion paths; serial number/name fields matter for cache invalidation and XFixes-style cursor tracking.

## FILE: `sources/graphics/xserver/include/displaymode.h`
- **Purpose & integration:** Mode-validation status enum and display mode record used by xf86 mode handling.
- **Key symbols/config:** `ModeStatus` exhaustive failure causes; `DisplayModeRec` user-visible vs hardware timing fields, linked-list pointers, private blobs.
- **Dependencies:** `scrnintstr.h`, optional `dix-config.h`.
- **Risks & study notes:** Many near-duplicate failure reasons require disciplined reporting. Hardware-vs-user timing split is central when tracing mode programming regressions.

## FILE: `sources/graphics/xserver/include/dix-config-apple-verbatim.h`
- **Purpose & integration:** Post-config Apple-specific fixup to keep `_XSERVER64` consistent with `__LP64__` in fat-binary builds.
- **Key symbols/config:** Conditional define/undef of `_XSERVER64`.
- **Dependencies:** Included from end of generated `dix-config.h`.
- **Risks & study notes:** Silent ABI mismatches if this logic is bypassed; important when debugging 32/64-bit structure layout issues on macOS.

## FILE: `sources/graphics/xserver/include/dix.h`
- **Purpose & integration:** Core DIX interface header: request validation macros, lookup APIs, dispatch/time/workqueue/client sleep/wakeup, event/grab/focus utilities, and major global callbacks.
- **Key symbols/config:** Request macros (`REQUEST_*`, `LEGAL_NEW_RESOURCE`, `VALIDATE_DRAWABLE_AND_GC`), client globals, `TimeStamp`, huge API surface for dispatch/events/atoms, callback globals (`ServerGrabCallback`, `EventCallback`, `DeviceEventCallback`).
- **Dependencies:** Pulls in major subsystems (`callback.h`, `gc.h`, `window.h`, `input.h`, `cursor.h`, `events.h`, XI headers).
- **Risks & study notes:** Central coupling point; macro misuse can cause length/overflow/security bugs. Study with `dixstruct.h` together to understand dispatch vectors, client state, and event pipeline ownership.

## FILE: `sources/graphics/xserver/include/dixaccess.h`
- **Purpose & integration:** Defines object access-mode bitmask constants used by DIX lookup authorization and XACE/Security checks.
- **Key symbols/config:** `DixReadAccess`...`DixPostAccess` (bitwise OR-able policy vocabulary).
- **Dependencies:** None; consumed by lookup functions and security hooks.
- **Risks & study notes:** Semantics are policy-critical; incorrect mode selection can under-enforce or over-block permissions.

## FILE: `sources/graphics/xserver/include/dixevents.h`
- **Purpose & integration:** Public prototypes for core event request handlers and selection/suppression utilities.
- **Key symbols/config:** `ProcAllowEvents`, `ProcWarpPointer`, grab/ungrab procs, `EventSelectForWindow`, `EventSuppressForWindow`, `MaybeDeliverEventsToClient`.
- **Dependencies:** Relies on core types (`ClientPtr`, `WindowPtr`, `Mask`, `CursorPtr`, `DeviceIntPtr`).
- **Risks & study notes:** Mirrors protocol entry points; good map for request-to-implementation tracing in `dix/events.c`.

## FILE: `sources/graphics/xserver/include/dixfont.h`
- **Purpose & integration:** DIX font management API (open/query/list/render text/path/init/cleanup).
- **Key symbols/config:** `OpenFont`, `CloseFont`, `QueryFont`, `ListFonts`, `PolyText`, `ImageText`, font path setters/getters, `GetGlyphs`; Apple `InitFonts` rename guard.
- **Dependencies:** `dix.h`, `X11/fonts/*`, `fontstruct`.
- **Risks & study notes:** Legacy core-font path with per-client resources; Quartz name conflict workaround is a portability hotspot.

## FILE: `sources/graphics/xserver/include/dixfontstr.h`
- **Purpose & integration:** Font structure/macro compatibility layer and glyph padding helpers.
- **Key symbols/config:** Macros like `FONTMAXBOUNDS`, `FONTASCENT`, `N1dChars/N2dChars`, `GLYPHWIDTHBYTESPADDED` based on `GLYPHPADBYTES`.
- **Dependencies:** `servermd.h`, `dixfont.h`, `fontstruct.h`, `Xproto.h`.
- **Risks & study notes:** Compile-time padding macros can affect rendering memory layout and alignment; verify `GLYPHPADBYTES` assumptions on nonstandard architectures.

## FILE: `sources/graphics/xserver/include/dixgrabs.h`
- **Purpose & integration:** Grab object allocation/lifecycle and passive-grab list management API.
- **Key symbols/config:** `AllocGrab`, `CreateGrab`, `FreeGrab`, `AddPassiveGrabToList`, `DeletePassiveGrabFromList`, predicates for pointer/keyboard/gesture grabs.
- **Dependencies:** Input structs/types (`DeviceIntPtr`, `GrabPtr`, `GrabMask`, `_GrabParameters`).
- **Risks & study notes:** Grab matching/removal correctness is critical for input security and responsiveness; useful header when diagnosing stuck grabs.

## FILE: `sources/graphics/xserver/include/dixstruct.h`
- **Purpose & integration:** Core internal DIX structures: `ClientRec`, callback internals, work queue, scheduler globals, dispatch vectors.
- **Key symbols/config:** `ClientState`, `ClientRec` fields (request buffer, vectors, state bits, privates, `clientIds`, `req_fds`), ready/output-pending list helpers, smart scheduler knobs, `ProcVector/SwappedProcVector/ReplySwapVector`.
- **Dependencies:** Extensive: client/resource/gc/cursor/pixmap/privates/Xmd/list.
- **Risks & study notes:** High-risk for ABI/layout changes; bitfields and list-state helpers are easy to misuse. Key file for understanding server scheduling and request dispatch internals.

## FILE: `sources/graphics/xserver/include/eventconvert.h`
- **Purpose & integration:** Conversion API between internal events and wire formats (core, XI1, XI2), plus type mapping helpers.
- **Key symbols/config:** `EventToCore`, `EventToXI`, `EventToXI2`, `GetCoreType/GetXIType/GetXI2Type`, gesture begin/end mapping helpers.
- **Dependencies:** `X11/X.h`, `XIproto.h`, `input.h`, `events.h`, `eventstr.h`.
- **Risks & study notes:** Translation boundary is correctness-critical; mismapped type/count fields can break client-visible event streams.

## FILE: `sources/graphics/xserver/include/events.h`
- **Purpose & integration:** Minimal forward-declaration header for internal event structs/unions to reduce include coupling.
- **Key symbols/config:** Typedefs for `DeviceEvent`, `RawDeviceEvent`, `GestureEvent`, `InternalEvent`, and conditional DGA/XQuartz events.
- **Dependencies:** Compile flags `XFreeXDGA`, `XQUARTZ`.
- **Risks & study notes:** Lightweight include strategy; actual layout is in `eventstr.h`.

## FILE: `sources/graphics/xserver/include/eventstr.h`
- **Purpose & integration:** Full internal event model: event type enum and struct layouts for device/touch/raw/barrier/gesture/etc.
- **Key symbols/config:** `enum EventType` (`ET_*`), `DeviceEvent`, `DeviceChangedEvent`, `RawDeviceEvent`, `TouchOwnershipEvent`, `GestureEvent`, `InternalEvent` union, device-change flags.
- **Dependencies:** `inputstr.h`, `events.h`, X11 types.
- **Risks & study notes:** ABI-like internal contract across input pipeline; enum ordering constraints are documented and important for conversion logic.

## FILE: `sources/graphics/xserver/include/exevents.h`
- **Purpose & integration:** Extended input (XI/XI2) event/grab/property interfaces for DIX and drivers.
- **Key symbols/config:** Scroll flags, axis/scroll setup, device property CRUD/handlers, `GrabParameters`, selection/grab APIs, XI mask ops, swap helpers.
- **Dependencies:** `XIproto.h`, `inputstr.h`, internal event/device types.
- **Risks & study notes:** Large surface with client-visible behavior; version-sensitive and easy to break in subtle ways (mask validation, property handler ordering, touch ownership flows).

## FILE: `sources/graphics/xserver/include/extension.h`
- **Purpose & integration:** Extension framework API for initialization, enable/disable, lifecycle, and extension list loading.
- **Key symbols/config:** `ExtensionModule`, `InitExtensions`, `CloseDownExtensions`, `LoadExtensionList`, `EnableDisableExtension`.
- **Dependencies:** `dixstruct.h`, `Xfuncproto.h`.
- **Risks & study notes:** Controls global protocol surface; disable flags and load order can materially change runtime behavior.

## FILE: `sources/graphics/xserver/include/extinit.h`
- **Purpose & integration:** Compile-time extension init declarations and per-extension `no*Extension` disable flags.
- **Key symbols/config:** Init functions for Composite/Damage/GLX/RANDR/Render/XInput/Xkb/etc under feature `#ifdef`s.
- **Dependencies:** `extnsionst.h`, optional `presentext.h`, many build flags.
- **Risks & study notes:** Feature-matrix header; portability/configuration issues often originate from mismatched build defines vs expected declarations.

## FILE: `sources/graphics/xserver/include/extnsionst.h`
- **Purpose & integration:** Internal extension entry structure and registration API.
- **Key symbols/config:** `ExtensionEntry`, `EventSwapVector`, `AddExtension`, `CheckExtension`, `GetExtensionEntry`.
- **Dependencies:** `dix.h`, `extension.h`, `screenint.h`, `privates.h`, `gc.h`.
- **Risks & study notes:** Core for extension dispatch/events/errors numbering; incorrect base/event/error ranges can corrupt protocol behavior.

## FILE: `sources/graphics/xserver/include/fourcc.h`
- **Purpose & integration:** Defines standard FOURCC constants and `XVIMAGE_*` initializer macros for Xv image format descriptors.
- **Key symbols/config:** `FOURCC_*` (`YUY2`, `YV12`, `I420`, `UYVY`, `NV12`, RGB formats), matching `XVIMAGE_*` macro literals.
- **Dependencies:** Assumes Xv-related enums/macros (`XvYUV`, `XvPacked`, etc.) from including context.
- **Risks & study notes:** Macro initializer style is fragile to struct definition drift; ensure consumer struct fields/order match exactly.

## FILE: `sources/graphics/xserver/include/gc.h`
- **Purpose & integration:** Public graphics context (GC) API for creation, mutation, validation, clip/dash setup, scratch GC lifecycle.
- **Key symbols/config:** client clip types (`CT_*`), serial constants/macros, `ChangeGC`, `CreateGC`, `CopyGC`, `ValidateGC`, `GetScratchGC`.
- **Dependencies:** X11 core headers, `screenint.h`, `pixmap.h`.
- **Risks & study notes:** GC serial/validation is performance- and correctness-critical; stale serial handling can produce subtle rendering bugs.

## FILE: `sources/graphics/xserver/include/gcstruct.h`
- **Purpose & integration:** Internal GC structure and operation vtables (`GCFuncs`, `GCOps`) used by rendering pipeline.
- **Key symbols/config:** `GCFuncs` state-change hooks, `GCOps` drawing methods (spans, image/text, blits, fills), `GC` fields (state bits, clip, privates, ops/funcs pointers).
- **Dependencies:** `gc.h`, region/pixmap/screen/privates, protocol structs.
- **Risks & study notes:** Function-pointer tables are central extension point; incorrect hook replacement or state flag handling can break broad rendering paths.

## FILE: `sources/graphics/xserver/include/globals.h`
- **Purpose & integration:** Declares cross-subsystem global server variables.
- **Key symbols/config:** screensaver defaults/current, `defaultFontPath`, `monitorResolution`, `defaultColorVisualClass`, `GrabInProgress`, `SeatId`, `ConnectionInfo`, `inSignalContext`, optional flags.
- **Dependencies:** `window.h`, `extinit.h`, optional DPMS/Panoramix defines.
- **Risks & study notes:** Global mutable state complicates reentrancy/testing; `SeatId` is used by hotplug seat logic.

## FILE: `sources/graphics/xserver/include/glx_extinit.h`
- **Purpose & integration:** GLX provider registration shim, separated from broad extension headers.
- **Key symbols/config:** `__GLXprovider` (screen probe callback/name/next), `GlxPushProvider`, `xorgGlxCreateVendor`, `__glXDRISWRastProvider`.
- **Dependencies:** `GLXEXT` build flag, `ScreenPtr`.
- **Risks & study notes:** Conditional stub returns `TRUE` when GLX disabled; provider chain ordering affects GLX backend selection.

## FILE: `sources/graphics/xserver/include/glxvndabi.h`
- **Purpose & integration:** Defines GLX server vendor-neutral dispatch ABI between libglvnd server module and vendor libraries.
- **Key symbols/config:** ABI version macros, opaque `GlxServerVendor`, `GlxServerExports` callback table (`setScreenVendor`, XID map, context-tag APIs, request forwarding), `GlxServerImportsRec` vendor callbacks.
- **Dependencies:** `scrnintstr.h`, `extnsionst.h`, `GL/glxproto.h`.
- **Risks & study notes:** Multi-vendor dispatch correctness depends on context-tag/XID ownership discipline; wrong vendor routing can crash or leak cross-vendor state.

## FILE: `sources/graphics/xserver/include/hotplug.h`
- **Purpose & integration:** Device/GPU hotplug configuration interface and platform device attribute container.
- **Key symbols/config:** `config_pre_init/init/fini`, `OdevAttributes` (path/syspath/busid/fd/major/minor/driver), probe callbacks, GPU add/remove hooks, `ServerIsNotSeat0()`.
- **Dependencies:** `list.h`, global `SeatId`, optional `CONFIG_UDEV_KMS`.
- **Risks & study notes:** Lifecycle around server-managed FDs and seat routing is sensitive; attribute ownership/freeing must be consistent.

## FILE: `sources/graphics/xserver/include/input.h`
- **Purpose & integration:** High-level DIX input API surface for device lifecycle, event generation/queueing, touch/gesture flows, masks, properties, mappings, and optional input thread hooks.
- **Key symbols/config:** Massive constants (`POINTER_*`, `TOUCH_*`, `MAX_VALUATORS`, `MAX_BUTTONS`), `InputAttributes`, device/class init functions, event constructors (`Get*Events`, `Queue*Events`), touch/gesture ownership helpers, valuator mask and input option APIs.
- **Dependencies:** Many core headers (`misc/screen/window/os/list/events`, XI2 headers, xkb rules).
- **Risks & study notes:** Central and broad; correctness requires coordinating with `inputstr.h`, `eventstr.h`, and `exevents.h`. Concurrency risk increases with `InputThreadEnable` path.

## FILE: `sources/graphics/xserver/include/inputstr.h`
- **Purpose & integration:** Internal input subsystem data model: clients/masks/grabs/sprites/classes/device records/event sync queues.
- **Key symbols/config:** `OtherClients/InputClients/OtherInputMasks`, `GrabRec`, `SpriteRec`, class records (`KeyClassRec`, `ValuatorClassRec`, `TouchClassRec`, etc.), `DeviceIntRec`, `InputInfo`, `EventSyncInfoRec`, `XI2Mask`.
- **Dependencies:** `XI2proto`, `pixman`, `input.h`, `window.h`, `dixstruct.h`, `cursorstr.h`, `privates.h`.
- **Risks & study notes:** Extremely stateful; bitmasks, linked lists, and grab/touch listener state machines are common regression points. Essential companion to `input.h`.

## FILE: `sources/graphics/xserver/include/inpututils.h`
- **Purpose & integration:** Utility helpers for event state/filtering, valuator mask internals, fixed-point conversion, XI2 mask operations, sprite copy.
- **Key symbols/config:** `event_filters` table, internal `ValuatorMask` layout, `verify_internal_event`, `init_device_event`, `event_get_filter_from_type`, `double_to_fp*`, `xi2mask_*`.
- **Dependencies:** `input.h`, `eventstr.h`, `XI2proto.h`, optional `dix-config.h`.
- **Risks & study notes:** Shared utility layer; consistency with struct definitions in `inputstr.h` is critical. Conversion helpers are precision-sensitive and client-visible.

## FILE: `sources/graphics/xserver/include/list.h`
- **Purpose & integration:** Generic doubly-linked circular list utilities (`xorg_list`) plus legacy NULL-terminated list macros.
- **Key symbols/config:** `struct xorg_list`, init/add/append/del/empty helpers, `container_of`, iteration macros (`xorg_list_for_each_entry*`), `nt_list_*` legacy macros.
- **Dependencies:** `stddef.h`.
- **Risks & study notes:** Macro-heavy API has type-safety pitfalls; safe iteration macros must be used for deletion-in-loop. Widely reused, so misuse can corrupt many subsystems.


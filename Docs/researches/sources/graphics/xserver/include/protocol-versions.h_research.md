# Research: sources/graphics/xserver/include/protocol-versions.h

Source group: `group-022503-d4f32d62fd0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/include/meson.build`
- **Purpose:** Central Meson config for Xserver `include/`; computes version metadata, probes platform/library capabilities, and generates config headers (`dix-config.h`, `xorg-config.h`, `xkb-config.h`, etc.).
- **Important symbols/config:** Massive `conf_data.set(...)` matrix (feature toggles, header/function checks, extension enables), `release` compatibility encoding, platform branches (BSD/SVR4/windows), GLAMOR/GBM version gates, XKB/Xorg install paths.
- **Dependencies:** Meson compiler checks (`cc.has_function/has_header/compiles`), options (`get_option(...)`), deps (`dri`, `libdrm`, `epoxy`, `gbm`, `xshmfence`, `pciaccess`, etc.).
- **Integration role:** Produces compile-time macros consumed by almost every server header/C file; controls conditional API/ABI exposure and fallback implementations.
- **Risks / study notes:** Boolean-vs-string macro handling is fragile (`false` vs `'1'` by design); changing probes can silently alter protocol/features; study generated headers for actual build-time truth, not just source defaults.

### `sources/graphics/xserver/include/misc.h`
- **Purpose:** Core shared utility/types header used across DIX/DDX.
- **Important symbols/config:** Global limits (`MAXCLIENTS`, `MAXEVENTS`), type aliases (`ATOM`), byte-swap helpers/macros (`swapl/swaps/swapll`), size/padding helpers, overflow-safe int64 helpers, BUG_* diagnostics macros.
- **Dependencies:** X11 core headers, `os.h`, pthread/stdint/stddef.
- **Integration role:** Foundational low-level helpers for protocol parsing, endianness handling, and safe arithmetic.
- **Risks / study notes:** Macro-heavy API can hide side effects/type issues; swap macros enforce size checks but rely on compile/runtime behavior; inspect callers for signed/unsigned boundary correctness.

### `sources/graphics/xserver/include/miscstruct.h`
- **Purpose:** Small struct/type bridge built atop `misc.h`.
- **Important symbols/config:** `DDXPointRec`, `BoxRec` aliases; `DevUnion` generic storage union.
- **Dependencies:** `misc.h`, `Xprotostr.h`, `pixman.h`.
- **Integration role:** Shared canonical struct aliases used by drawable/region/screen internals.
- **Risks / study notes:** `DevUnion` polymorphism is convenient but type-unsafe; verify ownership/lifetime when `ptr` vs numeric fields are reused.

### `sources/graphics/xserver/include/nonsdk_extinit.h`
- **Purpose:** Non-SDK extension init declarations intentionally separated from public SDK symbol set.
- **Important symbols/config:** `noPseudoramiXExtension`, `PseudoramiXExtensionInit`.
- **Dependencies:** `_X_EXPORT` context from global headers.
- **Integration role:** Lets internal builds wire PseudoramiX without exporting those symbols via sdksyms.
- **Risks / study notes:** Inclusion in SDK-facing code defeats its purpose; keep boundary clear between internal/private extension init paths.

### `sources/graphics/xserver/include/opaque.h`
- **Purpose:** Declares process-global server state variables.
- **Important symbols/config:** dispatch control bits (`DE_RESET`, `DE_TERMINATE`), screensaver globals, access-control flags, CLI/runtime toggles (`enableIndirectGLX`, `AllowByteSwappedClients`, etc.).
- **Dependencies:** `globals.h`, Xmd types.
- **Integration role:** Shared mutable runtime control plane for server main loop and policy behavior.
- **Risks / study notes:** Global mutable state is hard to reason about/thread-safe; audit writes/reads during input-thread or signal-adjacent code.

### `sources/graphics/xserver/include/optionstr.h`
- **Purpose:** Defines linked-list node for input/options key-value storage.
- **Important symbols/config:** `_InputOption` with `opt_name`, `opt_val`, `opt_used`, `opt_comment`.
- **Dependencies:** `list.h` (`GenericListRec`).
- **Integration role:** Generic carrier for option parsing/propagation across device/driver layers.
- **Risks / study notes:** No ownership semantics in struct; track allocation/free patterns to avoid leaks or dangling option strings.

### `sources/graphics/xserver/include/os.h`
- **Purpose:** OS abstraction layer API for I/O, auth, timers, logging, signals, memory helpers, host ACL, and lifecycle.
- **Important symbols/config:** client I/O entry points, timer subsystem, `XNF*` allocation APIs, logging enums/APIs, fallback function declarations behind `HAVE_*`, local credential APIs.
- **Dependencies:** `misc.h`, config macros from generated headers (`MONOTONIC_CLOCK`, `NO_LOCAL_CLIENT_CRED`, etc.), platform guards (WIN32/XDMCP/XCSECURITY).
- **Integration role:** Main boundary between protocol core and platform/system facilities.
- **Risks / study notes:** Huge surface area with many conditional branches; verify build macro combinations before refactors; signal-safe logging paths are distinct and easy to misuse.

### `sources/graphics/xserver/include/pixmap.h`
- **Purpose:** Public pixmap/drawable API and dirty-tracking interface.
- **Important symbols/config:** drawable type/mask constants, scratch pixmap helpers, pixmap sharing APIs, dirty tracking (`PixmapStartDirtyTracking`, `PixmapSyncDirtyHelper`).
- **Dependencies:** `screenint.h`, `regionstr.h`, RandR rotation types.
- **Integration role:** Connects rendering/storage abstractions with multi-GPU/shared-pixmap synchronization.
- **Risks / study notes:** Dirty tracking and sharing are synchronization-sensitive; rotation/dst coordinate paths are common bug zones.

### `sources/graphics/xserver/include/pixmapstr.h`
- **Purpose:** Internal concrete structs for `Drawable`/`Pixmap` and dirty-update records.
- **Important symbols/config:** `DrawableRec`, `PixmapRec`, `PixmapDirtyUpdateRec`, helper inlines `PixmapBox`/`PixmapRegionInit`.
- **Dependencies:** pixmap/screen/region/privates/damage/picture headers.
- **Integration role:** Defines memory layout consumed by rendering, composite, damage, and screen hooks.
- **Risks / study notes:** Struct layout stability matters for many modules; `devPrivate` and `primary_pixmap` lifecycle bugs can cascade across GPU sharing paths.

### `sources/graphics/xserver/include/privates.h`
- **Purpose:** Device/private key framework for attaching per-object extension/driver data.
- **Important symbols/config:** `DevPrivateType` enum, key structs, registration/lookups, screen-specific private APIs, object allocation helpers with privates.
- **Dependencies:** `misc.h`, later includes `dix.h` and `resource.h`.
- **Integration role:** Core extension mechanism enabling modular per-resource state without changing core structs each time.
- **Risks / study notes:** Mis-registered key size/type can abort; ordering of registration vs object creation is critical (comments explicitly distinguish safe/unsafe types).

### `sources/graphics/xserver/include/probes.h`
- **Purpose:** DTrace probe include shim.
- **Important symbols/config:** `XSERVER_DTRACE` gate; typedef shims and inclusion of generated `Xserver-dtrace.h`.
- **Dependencies:** `dix-config.h`, system headers for DTrace types.
- **Integration role:** Optional observability instrumentation wiring.
- **Risks / study notes:** Build depends on generated header availability and platform DTrace toolchain; ensure `with_dtrace` config consistency.

### `sources/graphics/xserver/include/property.h`
- **Purpose:** Window property API declarations.
- **Important symbols/config:** `PropertyStateRec`, `PropertyStateCallback`, property lookup/change/delete APIs.
- **Dependencies:** `window.h`.
- **Integration role:** Server-side handling of X11 property protocol operations and callback notifications.
- **Risks / study notes:** Access control (`Mask access_mode`) and send-event behavior must be audited for security/protocol correctness.

### `sources/graphics/xserver/include/propertyst.h`
- **Purpose:** Internal `PropertyRec` structure definition.
- **Important symbols/config:** linked list node fields (`propertyName`, `type`, `format`, `size`, `data`, `devPrivates`).
- **Dependencies:** `misc.h`, `property.h`, `privates.h`.
- **Integration role:** Backing storage model for per-window property lists and extension-private property metadata.
- **Risks / study notes:** `size` semantics depend on `format`; incorrect byte-size math can break swapping or overrun buffers.

### `sources/graphics/xserver/include/protocol-versions.h`
- **Purpose:** Compile-time server-supported extension protocol versions.
- **Important symbols/config:** `SERVER_*_MAJOR/MINOR(/PATCH)` macros; conditional minors for Present/SHM based on build features (`DRI3`, `XTRANS_SEND_FDS`).
- **Dependencies:** compile flags/macros from generated config.
- **Integration role:** Advertised protocol capability contract exposed to clients.
- **Risks / study notes:** Version bumps need behavioral support parity; feature-conditional versions can diverge across builds and impact client compatibility testing.

### `sources/graphics/xserver/include/ptrveloc.h`
- **Purpose:** Pointer acceleration/ballistics data structures and APIs.
- **Important symbols/config:** acceleration profile IDs, `DeviceVelocityRec`, tracker structs, predictable/lightweight acceleration entry points.
- **Dependencies:** `input.h`.
- **Integration role:** Input pipeline motion processing for mouse/pointer behavior.
- **Risks / study notes:** Algorithm state (`tracker`, timing, smoothing) is sensitive to event timing quality; config defaults can strongly affect UX.

### `sources/graphics/xserver/include/region.h`
- **Purpose:** Thin wrapper exposing `regionstr.h`.
- **Important symbols/config:** none beyond include guard.
- **Dependencies:** `regionstr.h`.
- **Integration role:** Public include stable entry for region APIs without directly naming struct header.
- **Risks / study notes:** Mostly organizational; real logic is in `regionstr.h`.

### `sources/graphics/xserver/include/regionstr.h`
- **Purpose:** Region abstraction over pixman with inline helpers and legacy macro compatibility.
- **Important symbols/config:** `RegionRec/RegionPtr` aliasing, `RegionInit/Union/Intersect/...`, `RegionEmptyData/BrokenData`, legacy `REGION_*` defines.
- **Dependencies:** pixman region types/functions, `miscstruct.h`.
- **Integration role:** Fundamental geometry/clipping operations used throughout windowing/render/event code.
- **Risks / study notes:** Mixed inline/manual allocation paths (`RegionInit`) require careful ownership discipline; legacy macros preserve ABI/API but can obscure call sites.

### `sources/graphics/xserver/include/registry.h`
- **Purpose:** Internal name registry APIs for resources/requests/events/errors.
- **Important symbols/config:** `XREGISTRY_UNKNOWN`, conditional APIs under `X_REGISTRY_RESOURCE` and `X_REGISTRY_REQUEST`.
- **Dependencies:** `resource.h`, `extnsionst.h`.
- **Integration role:** Debug/audit/security-friendly string mapping for otherwise numeric protocol/resource identifiers.
- **Risks / study notes:** Feature-gated compilation means callers must respect macros; stale registration can mislead diagnostics.

### `sources/graphics/xserver/include/resource.h`
- **Purpose:** Resource ID/type system and lifecycle management API.
- **Important symbols/config:** `RESTYPE`, class bits (`RC_*`), predefined `RT_*`, XID bitfield macros, create/add/free/lookup APIs, callback/state structs.
- **Dependencies:** `misc.h`, `dixaccess.h`.
- **Integration role:** Core object ownership, lookup, cleanup, and authorization across all X resources.
- **Risks / study notes:** Central correctness/security surface; mismatched type/class or cleanup hooks can leak resources or allow wrong-type access.

### `sources/graphics/xserver/include/rgb.h`
- **Purpose:** Minimal RGB triple struct.
- **Important symbols/config:** `RGB { unsigned short red, green, blue; }`.
- **Dependencies:** none.
- **Integration role:** Shared color value container where full color structs are unnecessary.
- **Risks / study notes:** Simple POD; only risk is implicit assumptions about channel width/range.

### `sources/graphics/xserver/include/screenint.h`
- **Purpose:** Forward declarations and top-level screen management API.
- **Important symbols/config:** `ScreenPtr` and related pointer typedefs, `AddScreen/AddGPUScreen`, GPU attach/detach helpers.
- **Dependencies:** `misc.h`.
- **Integration role:** High-level screen lifecycle entry points used by DDX initialization paths.
- **Risks / study notes:** Multi-GPU attach semantics are nontrivial; lifecycle ordering with downstream hooks matters.

### `sources/graphics/xserver/include/scrnintstr.h`
- **Purpose:** Full internal screen data model and procedure-vtable definitions.
- **Important symbols/config:** large set of function pointer typedefs and `ScreenRec` fields (window/pixmap/cursor/GC/colormap hooks, wrapping chains, multi-GPU/shared pixmap hooks), `ScreenInfo`.
- **Dependencies:** many core headers (`region`, `dix`, `privates`, RandR, etc.).
- **Integration role:** Central polymorphic dispatch contract between DIX and DDX drivers/modules.
- **Risks / study notes:** Hook wrapping/unwrapping rules are subtle (documented inline); violating chain protocol causes hard-to-debug call ordering bugs.

### `sources/graphics/xserver/include/selection.h`
- **Purpose:** Selection/clipboard ownership model and APIs.
- **Important symbols/config:** `Selection` struct, `dixSetSelectionOwner`, `CurrentSelections`, selection callback and bridge callback records.
- **Dependencies:** `dixstruct.h`, `privates.h`, `screenint.h`.
- **Integration role:** Implements X11 selection ownership lifecycle and cross-client transfer signaling.
- **Risks / study notes:** Owner/window/client teardown paths are critical; bridge callback introduces cross-client routing complexity.

### `sources/graphics/xserver/include/servermd.h`
- **Purpose:** Machine-dependent rendering/layout constants and padding math.
- **Important symbols/config:** endian-derived `IMAGE_BYTE_ORDER/BITMAP_BIT_ORDER`, scanline/pad constants, `PaddingInfo`, `BitsPerPixel`, `PixmapBytePad` macros.
- **Dependencies:** requires early inclusion of generated config (`dix-config.h` or `xorg-server.h`), `Xarch.h`.
- **Integration role:** Governs framebuffer layout assumptions used by image/pixmap operations.
- **Risks / study notes:** Compile-time guards enforce include order; wrong byte-order/padding assumptions can corrupt rendering memory access.

### `sources/graphics/xserver/include/swaprep.h`
- **Purpose:** Declarations for byte-swapping replies/events for opposite-endian clients.
- **Important symbols/config:** `S*Reply` functions, event swap functions, connection setup swap helpers.
- **Dependencies:** core protocol structs/types available via included headers elsewhere.
- **Integration role:** Essential interoperability path for mixed-endian client/server protocol communication.
- **Risks / study notes:** Any struct-version mismatch here causes protocol corruption; reply/event size assumptions must track protocol definitions exactly.

### `sources/graphics/xserver/include/swapreq.h`
- **Purpose:** Declarations for byte-swapping incoming requests from opposite-endian clients.
- **Important symbols/config:** `SProc*` request handlers and helper swaps (`SwapColorItem`, `SwapConnClientPrefix`).
- **Dependencies:** core request struct definitions.
- **Integration role:** Front-door normalization layer before request dispatch logic.
- **Risks / study notes:** Missing or incorrect `SProc` coverage can produce malformed request parsing or security bugs.

### `sources/graphics/xserver/include/systemd-logind.h`
- **Purpose:** Optional systemd-logind integration API with no-op stubs when disabled.
- **Important symbols/config:** `SYSTEMD_LOGIND`-gated init/fd/session functions; macro fallbacks.
- **Dependencies:** config macro from build system; `close()` usage in stub release path.
- **Integration role:** Abstracts device FD/session control for seat management.
- **Risks / study notes:** Stub macro signatures differ from real functions (expression-like macros); caller expectations on return values must handle disabled mode.

### `sources/graphics/xserver/include/validate.h`
- **Purpose:** Validation-related lightweight types used in window tree operations.
- **Important symbols/config:** `VTKind` enum, `ValidatePtr`, sentinel `UnmapValData`.
- **Dependencies:** `miscstruct.h`, `regionstr.h`.
- **Integration role:** Shared tags/data pointer contract for validate/recompute pathways.
- **Risks / study notes:** `UnmapValData` uses tagged pointer sentinel; code must not dereference blindly.

### `sources/graphics/xserver/include/vidmodestr.h`
- **Purpose:** XF86VidMode extension internal interfaces and callback table.
- **Important symbols/config:** selector enums, many `VidMode*ProcPtr` hooks, `VidModeRec`, `VidModeAddExtension/VidModeInit` under `XF86VIDMODE`.
- **Dependencies:** `displaymode.h`, screen types, conditional extension macro.
- **Integration role:** Driver-facing bridge for modeline, viewport, clock, and gamma control via extension.
- **Risks / study notes:** Heavy function-pointer contract; optional compilation means modules must guard usage when extension disabled.

### `sources/graphics/xserver/include/window.h`
- **Purpose:** Public/internal window management API declarations.
- **Important symbols/config:** visibility constants, tree traversal APIs, create/map/configure/reparent APIs, root clip control, shape helpers.
- **Dependencies:** `misc.h`, `region.h`, `screenint.h`, Xproto.
- **Integration role:** Main interface for DIX window lifecycle and hierarchy operations.
- **Risks / study notes:** Many operations trigger side effects across events/regions/stacking; API use must respect server invariants and access checks.

### `sources/graphics/xserver/include/windowstr.h`
- **Purpose:** Internal concrete window structs and macros.
- **Important symbols/config:** `WindowOptRec`, `WindowRec` bitfields/state, optional-field accessor macros (`w*`), redirect/composite modes, screen-saver globals.
- **Dependencies:** window/pixmap/region/cursor/property/resource/dix/privates/opaque headers.
- **Integration role:** Core in-memory representation used by rendering, input, composite, and property/event handling.
- **Risks / study notes:** Dense state bitfields and macro indirection can hide logic coupling; changes here ripple broadly across server subsystems.

### `sources/graphics/xserver/include/xkb-config.h.in`
- **Purpose:** Template for generated XKB path/default macros.
- **Important symbols/config:** `XKB_DFLT_*`, `XKB_BASE_DIRECTORY`, `XKB_BIN_DIRECTORY`, `XKM_OUTPUT_DIR` placeholders (`#undef` until Meson fills).
- **Dependencies:** generated by configure step (`xkb_data` in Meson).
- **Integration role:** Provides build-specific keyboard rules/model/layout defaults and tool paths.
- **Risks / study notes:** Runtime keyboard behavior depends on generated values; verify install prefix/path correctness in packaging.

### `sources/graphics/xserver/include/xkbfile.h`
- **Purpose:** XKB file/text I/O and formatting API declarations.
- **Important symbols/config:** file type IDs (`XkbXKMFile`, etc.), many text conversion helpers, parse/write functions (`XkmReadFile`, `XkbWriteXKB*`), error code constants.
- **Dependencies:** `xkbstr.h`, stdio/file usage, X keysyms/types.
- **Integration role:** Core tooling/parsing interface for keymap compilation/serialization.
- **Risks / study notes:** Legacy API breadth with many format flags; keep track of ownership of returned strings and expected file-section semantics.

### `sources/graphics/xserver/include/xkbrules.h`
- **Purpose:** XKB rules (RMLVO) data structures and loader/matcher API.
- **Important symbols/config:** `XkbRMLVOSet`, rule/group structs, flags (`XkbRF_*`), load/get/free APIs, `_XKB_RULES_NAMES` property constants.
- **Dependencies:** file I/O and XKB component naming structs.
- **Integration role:** Maps user/desktop rule selections to concrete keymap components.
- **Risks / study notes:** Rule matching is string/flag driven and easy to misconfigure; locale/base rules loading paths are key debugging points.


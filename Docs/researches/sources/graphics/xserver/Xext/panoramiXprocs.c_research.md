# Research: sources/graphics/xserver/Xext/panoramiXprocs.c

Source group: `group-022329-75eed5ee9898`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/Xext/bigreq.c`
- **Purpose:** Implements `BIG-REQUESTS` extension enable handshake so a client can send protocol requests larger than 64KB units.
- **Important symbols/config:** `ProcBigReqDispatch`, `X_BigReqEnable`, `client->big_requests`, `maxBigRequestSize`, `BigReqExtensionInit`.
- **Dependencies:** Core DIX extension APIs (`AddExtension`, `WriteToClient`), protocol structs from `bigreqsproto.h`, byte-swap helpers.
- **Integration role:** Registers extension with the same proc for normal/swapped dispatch; on enable request it flips per-client state and returns server max request size.
- **Risks:** Small surface area; main risk is protocol compatibility/endianness handling if reply fields are swapped incorrectly.
- **Study notes:** This file is intentionally minimal; most “large request” enforcement happens elsewhere in core request parsing.

## FILE: `sources/graphics/xserver/Xext/dpms.c`
- **Purpose:** Full server-side DPMS extension implementation (timeouts, enable/disable, force power level, capability/info queries, and DPMS GenericEvent notifications).
- **Important symbols/config:** Global state (`DPMSPowerLevel`, `DPMSStandbyTime`, `DPMSSuspendTime`, `DPMSOffTime`, `DPMSEnabled`), request handlers `ProcDPMS*`, swapped handlers `SProcDPMS*`, event resources `ClientType`/`DPMSEventType`, `DPMSReqCode`.
- **Dependencies:** `screenInfo` screen hooks (`ScreenPtr->DPMS`), saver integration (`SetScreenSaverTimer`, `dixSaveScreens`), GE extension (`GERegisterExtension`), resource system (`AddResource`, `FreeResource`, `FakeClientID`).
- **Integration role:** Bridges protocol requests to DDX per-screen DPMS callbacks and emits GE events (`DPMSInfoNotify`) to subscribed clients.
- **Risks:** Global mutable state shared across screens; event-subscription list lifecycle must stay consistent to avoid leaks/dangling entries; forced-level behavior depends on external saver/DPMS state coherence.
- **Study notes:** Good entry points are `DPMSExtensionInit`, `DPMSSet`, and `SendDPMSInfoNotify` to understand control flow and notification semantics.

## FILE: `sources/graphics/xserver/Xext/dpmsproc.h`
- **Purpose:** Public internal header exposing DPMS state and helper APIs to other server modules.
- **Important symbols/config:** `DPMSSet`, `DPMSSupported`, globals for times/power/enabled/disabled switch.
- **Dependencies:** `dixstruct.h` for `ClientPtr` and X server core types.
- **Integration role:** Lets other subsystems (notably screensaver code) inspect/control DPMS without duplicating logic.
- **Risks:** Exposed writable globals encourage tight coupling and implicit side effects.
- **Study notes:** Treat as contract surface; verify every external write to these globals during refactors.

## FILE: `sources/graphics/xserver/Xext/geext.c`
- **Purpose:** Implements Generic Events (XGE) extension core: version negotiation, dispatch gating by negotiated version, and generic event byte-swapping indirection.
- **Important symbols/config:** `GEClientPrivateKeyRec`, `GEExtension` table, `ProcGEQueryVersion`, `ProcGEDispatch`, `SGEGenericEvent`, `GERegisterExtension`, `GEInitEvent`.
- **Dependencies:** Extension framework (`AddExtension`), per-client privates, `EventSwapVector`, protocol version constants.
- **Integration role:** Central plumbing that other extensions use to send swap-correct `GenericEvent` payloads.
- **Risks:** Bounds checks around extension opcode masking are critical; wrong swap registration breaks cross-endian clients subtly.
- **Study notes:** The `version_requests[]` table is the protocol gatekeeper; useful when adding future GE request versions.

## FILE: `sources/graphics/xserver/Xext/geext.h`
- **Purpose:** External interface for extensions using GE services.
- **Important symbols/config:** `GERegisterExtension`, `GEInitEvent`.
- **Dependencies:** `geproto.h` types (`xGenericEvent`).
- **Integration role:** Lightweight API boundary between GE core and producer extensions (e.g., DPMS GE notify path).
- **Risks:** Function pointer signature mismatch in consumers would fail at runtime, not compile-time in some call patterns.
- **Study notes:** Keep this header stable; it is effectively SDK-facing for in-tree extension modules.

## FILE: `sources/graphics/xserver/Xext/geint.h`
- **Purpose:** Internal GE definitions for server implementation.
- **Important symbols/config:** `GEClientInfoRec` (`major_version`, `minor_version`), `GEGetClient` macro, private-key extern.
- **Dependencies:** DIX private storage APIs and protocol/core headers.
- **Integration role:** Shared internal state carrier used by GE dispatch paths in `geext.c`.
- **Risks:** Macro-based private lookup assumes key registration succeeded; initialization order matters.
- **Study notes:** Useful to inspect when debugging per-client GE version state bugs.

## FILE: `sources/graphics/xserver/Xext/hashtable.c`
- **Purpose:** Generic chained-hash-table utility used by Xext components when enabled.
- **Important symbols/config:** `HashTableRec`, `ht_create/destroy/add/remove/find`, resize policy (`INITHASHSIZE=6`, `MAXHASHSIZE=11`), `double_size`, hash helpers (`ht_generic_hash`, `ht_resourceid_hash`).
- **Dependencies:** `xorg_list`, memory helpers (`xallocarray`), resource ID hashing (`HashResourceID`).
- **Integration role:** Reusable data structure with pluggable hash/compare and optional zero-sized data mode.
- **Risks:** `ht_add` does not reject duplicate keys; behavior becomes multi-entry with first-match lookup/removal. Resize failure path rolls back partially and must stay correct.
- **Study notes:** `dataSize==0` “dummy pointer” behavior is non-obvious and can confuse callers expecting non-null data storage.

## FILE: `sources/graphics/xserver/Xext/hashtable.h`
- **Purpose:** Public API and contracts for the hash table implementation.
- **Important symbols/config:** `HashFunc`, `HashCompareFunc`, `HtGenericHashSetupRec`, exported `ht_*` APIs.
- **Dependencies:** X portability/type headers and `list.h`.
- **Integration role:** Defines how callers provide key sizing, hash strategy, and compare semantics.
- **Risks:** Header notes around `dataSize==0`/`ht_find` are easy to misuse; callers must not treat returned pointer as writable data in that mode.
- **Study notes:** Documentation comments are valuable; they define edge-case semantics more clearly than call sites.

## FILE: `sources/graphics/xserver/Xext/meson.build`
- **Purpose:** Build orchestration for Xext static libraries and optional feature sources.
- **Important symbols/config:** `srcs_xext`, `hdrs_xext`, feature toggles (`build_dpms`, `build_hashtable`, `build_xinerama`, etc.), outputs `libxserver_xext` and `libxserver_xext_vidmode`.
- **Dependencies:** Meson options and shared include/dependency objects (`inc`, `common_dep`).
- **Integration role:** Controls compile-time inclusion of extension modules and SDK header installation for Xorg builds.
- **Risks:** Feature flags can silently change runtime capabilities; mismatched option expectations across distributions can cause missing extension behavior.
- **Study notes:** When tracing “extension missing at runtime,” check this file first for option-gated source inclusion.

## FILE: `sources/graphics/xserver/Xext/panoramiX.c`
- **Purpose:** Core Xinerama/PanoramiX extension setup and global coordination across multiple physical screens as one logical screen.
- **Important symbols/config:** Global geometry (`PanoramiXPixWidth/Height`, `PanoramiXScreenRegion`, `PanoramiXNumScreens`), resource types (`XRT_*`, `XRC_DRAWABLE`), GC/screen wrapping (`XineramaGCFuncs`, `XineramaCreateGC/CloseScreen`), protocol handlers (`ProcPanoramiX*`, `ProcXinerama*`), connection block synthesis (`PanoramiXCreateConnectionBlock`).
- **Dependencies:** Deep DIX/DDX internals (`ProcVector` replacement, screen hooks, regions), Render/Fixes/Damage/Composite integration hooks, protocol version constants.
- **Integration role:** Installs extension, rewires core request dispatch, maps logical IDs to per-screen backend IDs, and normalizes screen/visual/depth exposure to clients.
- **Risks:** High complexity global mutation (`ProcVector`, `screenInfo` assumptions), many failure paths during init, coordinate translation correctness, and cross-extension coupling.
- **Study notes:** Start with `PanoramiXExtensionInit` and `PanoramiXConsolidate`; then study request wrappers in `panoramiXprocs.c` for operational behavior.

## FILE: `sources/graphics/xserver/Xext/panoramiX.h`
- **Purpose:** PanoramiX core type/macros header.
- **Important symbols/config:** `PanoramiXRes` (per-screen ID fanout + union metadata), screen iteration macros (`FOR_NSCREENS*`), helpers `IS_SHARED_PIXMAP`, `IS_ROOT_DRAWABLE`.
- **Dependencies:** Xinerama protocol header and core GC/DIX types.
- **Integration role:** Common representation used across PanoramiX implementation files for mirrored resources.
- **Risks:** `MAXSCREENS`-sized embedded arrays make assumptions about screen limits and memory layout.
- **Study notes:** Understanding `PanoramiXRes` is key to following request translation wrappers.

## FILE: `sources/graphics/xserver/Xext/panoramiXSwap.c`
- **Purpose:** Byte-swapped dispatch layer for PanoramiX protocol requests.
- **Important symbols/config:** `SProcPanoramiXDispatch`, `SProcPanoramiXGetState/GetScreenCount/GetScreenSize`.
- **Dependencies:** Core swap macros and non-swapped handlers declared in `panoramiXh.h`.
- **Integration role:** Ensures big-endian/little-endian client compatibility by swapping request fields before forwarding.
- **Risks:** Narrow but critical; any missed field swap yields misinterpreted coordinates/window IDs.
- **Study notes:** Mirrors main dispatch paths in `panoramiX.c`; good for protocol debugging across architectures.

## FILE: `sources/graphics/xserver/Xext/panoramiXh.h`
- **Purpose:** Internal declarations for PanoramiX request-wrapper entry points and shared globals.
- **Important symbols/config:** `PanoramiX*` proc prototypes, `SavedProcVector`, connection setup globals, `SProcPanoramiXDispatch`.
- **Dependencies:** `ClientPtr`, connection setup structs.
- **Integration role:** Glue header linking PanoramiX core init code with large wrapper implementation modules.
- **Risks:** Large prototype surface increases chance of drift if signatures change.
- **Study notes:** Treat as module map for locating which core X requests are overridden.

## FILE: `sources/graphics/xserver/Xext/panoramiXprocs.c`
- **Purpose:** Implements many wrapped core X request handlers that replicate/translate operations across underlying screens.
- **Important symbols/config:** Extensive `PanoramiX*` request functions (`CreateWindow`, `CopyArea`, `GetImage`, GC/colormap/text/drawing ops), `SavedProcVector` fallback calls, root/shared-pixmap checks (`IS_ROOT_DRAWABLE`, `IS_SHARED_PIXMAP`), `XINERAMA_IMAGE_BUFSIZE`.
- **Dependencies:** Resource remapping types (`XRT_*`, `XRC_DRAWABLE`), region/image helpers, drawable/GC validation macros, screen geometry offsets.
- **Integration role:** Operational heart of Xinerama emulation: per-request fanout plus coordinate/resource ID rewriting.
- **Risks:** Very high bug surface (error propagation across multi-screen loops, request buffer mutation in-place, graphics exposure region synthesis, depth/visual mismatch handling).
- **Study notes:** The provided excerpt covers broad request classes and illustrates common wrapper pattern: lookup PanoramiX resource -> per-screen ID substitution -> call original proc.

## FILE: `sources/graphics/xserver/Xext/panoramiXsrv.h`
- **Purpose:** Server-internal exported API/state for PanoramiX.
- **Important symbols/config:** Geometry globals, resource types, `PanoramiXTranslateVisualID`, `PanoramiXConsolidate`, `PanoramiXCreateConnectionBlock`, callback registration, `panoramix_setup_ids` inline helper.
- **Dependencies:** `panoramiX.h`, region and visual types.
- **Integration role:** Shared contract for other modules/extensions and drivers interacting with PanoramiX behavior.
- **Risks:** Global exported state increases coupling and sensitivity to initialization order.
- **Study notes:** `panoramix_setup_ids` clarifies ID allocation model (screen 0 uses client ID; others use `FakeClientID`).

## FILE: `sources/graphics/xserver/Xext/saver.c`
- **Purpose:** Implements MIT-SCREEN-SAVER extension: query/info, event subscription, per-screen saver windows/attributes, and suspension API.
- **Important symbols/config:** Private per-screen struct (`ScreenSaverScreenPrivateRec`), per-client lists (`ScreenSaverEventRec`, `ScreenSaverSuspensionRec`), request handlers `ProcScreenSaver*`, helper paths `CreateSaverWindow`, `DestroySaverWindow`, `ScreenSaverHandle`.
- **Dependencies:** Core window/resource/event systems, XACE access hooks, input timing (`LastEventTime`, `NoticeTime`), optional PanoramiX and DPMS integration via `#ifdef`.
- **Integration role:** Extends base screensaver machinery with protocol-facing customization and notification; hooks into `pScreen->screensaver.ExternalScreenSaver`.
- **Risks:** Complex resource lifecycle across client disconnects and forced saver state transitions; suspension refcount logic must remain balanced.
- **Study notes:** Good flow to study: `ProcScreenSaverSetAttributes` -> `ScreenSaverSetAttributes` -> saver window creation during `ScreenSaverHandle(SCREEN_SAVER_ON)`.

## FILE: `sources/graphics/xserver/Xext/security.c`
- **Purpose:** Implements SECURITY extension for generated authorizations and trust-based access mediation via XACE callbacks.
- **Important symbols/config:** `SecurityStateRec` per-client state, `SecurityAuthorizationResType`, authorization lifecycle (`ProcSecurityGenerateAuthorization`, revoke/delete/timer), policy masks (`SecurityResourceMask`, `SecurityDeviceMask`, etc.), trusted extension allowlist (`XC-MISC`, `BIG-REQUESTS`).
- **Dependencies:** Auth manager (`GenerateAuthorization`, `RemoveAuthorization`), timers, XACE callback framework, client state callback, registry/request/event lookup helpers.
- **Integration role:** Central policy engine: labels clients trusted/untrusted, enforces runtime access restrictions across resources/devices/server/property/send/receive paths, and manages temporary auth tokens.
- **Risks:** Security-critical logic with broad hooks; policy mask mistakes can overgrant access. Callback registration/de-registration correctness is essential.
- **Study notes:** Read in this order: `SecurityDoCheck`, XACE callback handlers, then authorization creation/revocation/timer flow to understand both policy and credential lifecycle.

## FILE: `sources/graphics/xserver/Xext/securitysrv.h`
- **Purpose:** Internal security extension data definitions shared with server code.
- **Important symbols/config:** `SecurityAuthorizationRec`, `SecurityAuthorizationResType`, `SecurityValidateGroupInfoRec`, `SECURITY_AUDIT_LEVEL`.
- **Dependencies:** Core server types (`RESTYPE`, timers, client/event structs).
- **Integration role:** Defines authoritative in-memory shape for generated authorization metadata and group validation callback payload.
- **Risks:** Any ABI/layout drift between header and implementation would break authorization handling.
- **Study notes:** Pair with `security.c` when tracing auth timeout, refcount, and event-client behavior.


# Research: sources/desktop/kwin/src/wayland/primaryselectiondevicemanager_v1.cpp

Source group: `group-011454-0d5349040f02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/wayland/plasmawindowmanagement.cpp`
- **Purpose:** Implements KDE Plasma window management Wayland globals (`org_kde_plasma_window_management`, per-window objects, and activation feedback objects).
- **Important symbols/config:** `s_version=20`, `s_activationVersion=1`; `PlasmaWindowManagementInterfacePrivate`, `PlasmaWindowInterfacePrivate`, `PlasmaWindowActivationFeedbackInterfacePrivate`; version-gated events for stacking order (`changed`, `uuid_changed`, `changed_2`).
- **Dependencies:** `Display`, `SurfaceInterface`, `OutputInterface`, `PlasmaVirtualDesktopManagementInterface`, `QThreadPool`, QtWayland generated server headers.
- **Integration role:** Bridges compositor window state to clients and converts client requests (close/move/resize/state toggles/desktop/activity/output) into Qt signals for higher-level policy.
- **Risks:** Complex protocol version branching; deprecated numeric window IDs still used; temporary “unmapped” placeholder windows on lookup miss can surprise clients; async icon serialization via fd must remain race-safe.
- **Study notes:** `truncate()` is used for potentially oversized user strings; parent-child mapping is scoped per WM resource (`wmResource`) to avoid cross-client leakage.

### `sources/desktop/kwin/src/wayland/plasmawindowmanagement.h`
- **Purpose:** Public API for Plasma window management, windows, and activation feedback wrappers.
- **Important symbols/config:** `PlasmaWindowManagementInterface::ShowingDesktopState`; extensive `PlasmaWindowInterface` mutators and request signals; friend-only constructors enforce manager ownership.
- **Dependencies:** `Rect`, `QObject`, `QIcon`, `QUuid`, virtual desktop manager forward declarations.
- **Integration role:** Defines compositor-facing control surface used by other KWin components to publish window metadata/state and receive client intents.
- **Risks:** API contains deprecated/legacy semantics (internal ID, virtual desktop changeability); typos in API names (`minimizeable`) are ABI baggage.
- **Study notes:** `clientGeometryChanged` signal exists in header but no matching emission is visible in provided cpp, worth cross-checking call sites.

### `sources/desktop/kwin/src/wayland/pointer.cpp`
- **Purpose:** Implements `wl_pointer` behavior: focus enter/leave, motion, buttons, axis, and cursor surface handling.
- **Important symbols/config:** `PointerInterfacePrivate`, `PointerSurfaceCursor`; strict `set_cursor` checks (focused client + serial); axis accumulator with 1s reset and direction-change reset.
- **Dependencies:** `SeatInterface`, `SurfaceInterface`, gesture/relative-pointer helper classes, `resource_cast`.
- **Integration role:** Core dispatch path from seat input state to protocol events, with per-client resource fanout and protocol-version feature negotiation.
- **Risks:** Scroll accumulation math is subtle (`deltaV120`/discrete fallback); wrong scaling transforms can misplace hotspots; frame sequencing correctness depends on caller behavior.
- **Study notes:** Cursor role ownership is enforced via a static `"cursor"` surface role and `nextRoleGeneration()` lifecycle bumps.

### `sources/desktop/kwin/src/wayland/pointer.h`
- **Purpose:** Public pointer API used by seat and higher layers.
- **Important symbols/config:** `PointerCursor = std::variant<PointerSurfaceCursor*, QByteArray>`; send* methods mirror protocol event categories.
- **Dependencies:** `core/inputdevice.h`, `SeatInterface`, `SurfaceInterface`.
- **Integration role:** Abstracts protocol internals; exposes pointer focus/cursor change signals for compositor subsystems.
- **Risks:** Variant includes raw pointer arm (`PointerSurfaceCursor*`), so consumers must handle lifetime carefully.
- **Study notes:** `focusedSurface()` intentionally differs from surface-local “effective focus” semantics in docs.

### `sources/desktop/kwin/src/wayland/pointer_p.h`
- **Purpose:** Private backend for `PointerInterface` and wl_pointer request handlers.
- **Important symbols/config:** `AxisAccumulator` with per-orientation state (`axis120`, `axis`, `direction`, `timestamp`); owns gesture/relative-pointer extension objects.
- **Dependencies:** QtWayland `wl_pointer`, Qt containers, `SeatInterface`.
- **Integration role:** Central storage for pointer protocol resource map and transient focus/cursor state.
- **Risks:** Any mismatch between private state and seat state can produce input protocol desync.
- **Study notes:** Private class is the source of extension instances (`swipeGesturesV1`, `pinchGesturesV1`, etc.), not standalone globals.

### `sources/desktop/kwin/src/wayland/pointerconstraints_v1.cpp`
- **Purpose:** Implements `zwp_pointer_constraints_v1` manager and locked/confined pointer objects.
- **Important symbols/config:** `s_version=1`; validates pointer/surface/lifetime; computes effective region as `surface.input ∩ requested_region`.
- **Dependencies:** `RegionInterface`, `SurfaceExtension` commit machinery, `PointerInterface`, `SurfaceInterfacePrivate`.
- **Integration role:** Creates per-surface lock/confine objects and emits state-change signals for compositor policy decisions.
- **Risks:** Scale conversions occur at multiple steps (`clientToCompositorScale`, `serverScale`); mistakes can shift confinement areas.
- **Study notes:** `setLocked(false)` resets hint to invalid `(-1,-1)`; destruction semantics differ (`Locked` emits `aboutToBeDestroyed`, `Confined` does not).

### `sources/desktop/kwin/src/wayland/pointerconstraints_v1.h`
- **Purpose:** Public API for pointer constraints manager and per-surface constraint objects.
- **Important symbols/config:** `LifeTime {OneShot, Persistent}` enums; runtime activation methods `setLocked` / `setConfined`.
- **Dependencies:** `RegionF`, `SurfaceInterface`, Qt signals.
- **Integration role:** Exposes compositor-side control and observation points around constraint activation and region/hint updates.
- **Risks:** API documentation notes required activation preconditions; violating them in caller logic can create protocol-inconsistent UX.
- **Study notes:** Cursor hint semantics are advisory and only valid for non-negative coordinates.

### `sources/desktop/kwin/src/wayland/pointerconstraints_v1_p.h`
- **Purpose:** Private types for pointer constraints protocol objects and surface-attached pending commits.
- **Important symbols/config:** `LockedPointerV1Commit` (`region`, `hint`) and `ConfinedPointerV1Commit` (`region`) with `SurfaceAttachedState`.
- **Dependencies:** `qwayland-server-pointer-constraints-unstable-v1.h`, `surface.h`.
- **Integration role:** Bridges surface commit pipeline with protocol object state application.
- **Risks:** Pending/effective state split is easy to misuse when extending behavior.
- **Study notes:** `apply()` methods are key commit hooks; they handle scaling and signal emission.

### `sources/desktop/kwin/src/wayland/pointergestures_v1.cpp`
- **Purpose:** Implements `zwp_pointer_gestures_v1` manager and swipe/pinch/hold gesture objects.
- **Important symbols/config:** `s_version=3`; per-gesture cached `focusedClient`; `sendBegin/Update/End/Cancel` lifecycle.
- **Dependencies:** `PointerInterface`, `SeatInterface`, `SurfaceInterface`, pointer private extensions.
- **Integration role:** Converts compositor gesture notifications into per-client unstable-v1 protocol events.
- **Risks:** Gesture session state is client-cached; missed reset paths would deadlock future gestures for that client.
- **Study notes:** Begin refuses if gesture already active; each gesture type is independent object but protocol expects one active gesture overall (enforced by caller policy).

### `sources/desktop/kwin/src/wayland/pointergestures_v1.h`
- **Purpose:** Public manager wrapper for pointer gestures protocol global.
- **Important symbols/config:** Minimal RAII object with private impl pointer.
- **Dependencies:** `Display`, Qt object model.
- **Integration role:** Registers global and keeps lifetime managed.
- **Risks:** No policy surface here; behavior depends entirely on seat/pointer event producers.
- **Study notes:** Real operational API is in private gesture classes, not this header.

### `sources/desktop/kwin/src/wayland/pointergestures_v1_p.h`
- **Purpose:** Private protocol classes for gesture manager and swipe/pinch/hold resources.
- **Important symbols/config:** Static `get(PointerInterface*)` accessors; `QPointer<ClientConnection> focusedClient` per gesture.
- **Dependencies:** QtWayland unstable-v1 generated headers.
- **Integration role:** Stores per-client resources and sends protocol gesture frames.
- **Risks:** Focused client pointer can go null asynchronously; code correctly guards with `QPointer`.
- **Study notes:** Gesture classes inherit directly from generated Wayland server interfaces (no extra QObject wrapper).

### `sources/desktop/kwin/src/wayland/pointerwarp_v1.cpp`
- **Purpose:** Implements `wp_pointer_warp_v1` request handling.
- **Important symbols/config:** `s_version=1`; `warp_pointer` simply emits `warpRequested(surface, pointer, point, serial)`.
- **Dependencies:** `Display`, `SurfaceInterface`, `PointerInterface`.
- **Integration role:** Thin protocol ingress; compositor policy/validation is expected in signal consumers.
- **Risks:** No local validation of null/invalid decoded objects before signal emission.
- **Study notes:** This file is intentionally minimal and delegates all authorization logic outward.

### `sources/desktop/kwin/src/wayland/pointerwarp_v1.h`
- **Purpose:** Public QObject + protocol class for pointer warp extension.
- **Important symbols/config:** Signal `warpRequested(...)` carries decoded surface, pointer, coordinates, serial.
- **Dependencies:** generated `qwayland-server-pointer-warp-v1.h`.
- **Integration role:** Exposes warping requests to compositor components.
- **Risks:** API consumers must enforce security/serial/focus checks.
- **Study notes:** Inheritance is mixed (`QObject`, protocol class), similar pattern to other small globals.

### `sources/desktop/kwin/src/wayland/presentationtime.cpp`
- **Purpose:** Implements `wp_presentation` feedback creation and completion/discard signaling.
- **Important symbols/config:** protocol version `2`; bind sends `CLOCK_MONOTONIC`; `PresentationTimeFeedback::presented()` builds flags and timestamps.
- **Dependencies:** `SurfaceInterfacePrivate` pending state, `Output`, render `PresentationMode`.
- **Integration role:** Enables frame presentation timing feedback for clients based on compositor render/present outcomes.
- **Risks:** Lifetime of feedback resources tied to linked list; incorrect destruction would leak or double-remove; adaptive-sync handling differs by client protocol version.
- **Study notes:** Destructor sends `discarded` for unresolved feedback, so callers must mark `presented()` exactly once.

### `sources/desktop/kwin/src/wayland/presentationtime.h`
- **Purpose:** Declares presentation manager and feedback implementation type.
- **Important symbols/config:** `PresentationTimeFeedback : PresentationFeedback` with `wl_list resources`.
- **Dependencies:** render backend enums, Wayland presentation-time server headers.
- **Integration role:** Connects generic render feedback abstraction to Wayland protocol emission.
- **Risks:** Requires strict ownership rules for `wl_list` nodes/resources.
- **Study notes:** Manager class itself only handles protocol entry points; completion is driven externally via `PresentationFeedback` API.

### `sources/desktop/kwin/src/wayland/primaryselectiondevice_v1.cpp`
- **Purpose:** Implements per-seat `zwp_primary_selection_device_v1` object handling set_selection and offer sending.
- **Important symbols/config:** `selectionChanged(source, serial)` signal on client request; `createDataOffer()` allocates `zwp_primary_selection_offer_v1`.
- **Dependencies:** `SeatInterfacePrivate` registration, `PrimarySelectionOfferV1Interface`, `PrimarySelectionSourceV1Interface`.
- **Integration role:** Per-client bridge for primary selection ownership and offer delivery on a seat.
- **Risks:** Assumes source cast validity (`Q_ASSERT`); malformed client objects in release builds still rely on protocol integrity.
- **Study notes:** Device destruction deletes wrapper object; offer creation fails safely on OOM.

### `sources/desktop/kwin/src/wayland/primaryselectiondevice_v1.h`
- **Purpose:** Public wrapper for primary selection device resource.
- **Important symbols/config:** `sendSelection(AbstractDataSource*)`, `selectionChanged(...)`, `client()` accessor.
- **Dependencies:** seat, primary selection source/offer abstractions.
- **Integration role:** Consumed by seat selection management code.
- **Risks:** Lifetime tightly coupled to Wayland resource; external caches must handle QObject destruction.
- **Study notes:** Constructor is private; only manager/private code creates devices.

### `sources/desktop/kwin/src/wayland/primaryselectiondevicemanager_v1.cpp`
- **Purpose:** Implements global `zwp_primary_selection_device_manager_v1`.
- **Important symbols/config:** `s_version=1`; handlers for `create_source` and `get_device`.
- **Dependencies:** `Display`, `SeatInterface`, primary selection source/device classes.
- **Integration role:** Entry point for clients to participate in primary selection protocol.
- **Risks:** `SeatInterface::get(seat)` is asserted; invalid seat from client is currently assert+guard.
- **Study notes:** Emits `dataSourceCreated` / `dataDeviceCreated` so higher layers can track objects.

### `sources/desktop/kwin/src/wayland/primaryselectiondevicemanager_v1.h`
- **Purpose:** Declares manager QObject for primary selection global.
- **Important symbols/config:** creation signals for source/device wrappers.
- **Dependencies:** display, primary selection class forward declarations.
- **Integration role:** Lightweight API to observe client-created primary selection objects.
- **Risks:** None intrinsic; behavior delegated to cpp/private impl.
- **Study notes:** Mirrors pattern used by other manager globals in this directory.

### `sources/desktop/kwin/src/wayland/primaryselectionoffer_v1.cpp`
- **Purpose:** Implements `zwp_primary_selection_offer_v1` delivery and receive path.
- **Important symbols/config:** `receive(mime_type, fd)` forwards via `FileDescriptor`; emits `discarded()` on resource destruction.
- **Dependencies:** `AbstractDataSource`, primary selection source/device headers, Wayland unstable-v1.
- **Integration role:** Data-transfer object between current source and requesting client.
- **Risks:** MIME trust boundary is source-reported; receive path only forwards if mime exists, but no additional validation.
- **Study notes:** Offer subscribes to `mimeTypeOffered` to stream incremental offers.

### `sources/desktop/kwin/src/wayland/primaryselectionoffer_v1.h`
- **Purpose:** Public wrapper for primary selection offer resource.
- **Important symbols/config:** `sendAllOffers()`, `resource()`, `discarded()` signal semantics documented.
- **Dependencies:** QObject, source/device manager includes.
- **Integration role:** Used by seat to manage active primary selection offers and cleanup.
- **Risks:** Caller must distinguish client-discard from compositor-deletion (`discarded` only for client-driven discard).
- **Study notes:** Constructor private to device-private class.

### `sources/desktop/kwin/src/wayland/primaryselectionsource_v1.cpp`
- **Purpose:** Implements `zwp_primary_selection_source_v1` source object from client.
- **Important symbols/config:** stores `mimeTypes`; `requestData()` emits protocol `send`; `cancel()` emits `cancelled`.
- **Dependencies:** `AbstractDataSource`, `resource_cast`, client connection.
- **Integration role:** Represents current primary selection owner’s offered formats and data send callback channel.
- **Risks:** `offer()` appends blindly (duplicates possible); consumers should tolerate repeated MIME entries.
- **Study notes:** `aboutToBeDestroyed` emitted before self-delete on resource destroy.

### `sources/desktop/kwin/src/wayland/primaryselectionsource_v1.h`
- **Purpose:** Declares source wrapper implementing `AbstractDataSource`.
- **Important symbols/config:** overrides `requestData`, `cancel`, `mimeTypes`, `client`, and static `get(wl_resource*)`.
- **Dependencies:** abstract data source base and manager header.
- **Integration role:** Unifies primary selection sources with generic data-source handling paths in seat/data-control code.
- **Risks:** Resource lifetime and QObject lifetime are identical; stale pointers are a common integration hazard.
- **Study notes:** Type is metatype-registered for signal transport.

### `sources/desktop/kwin/src/wayland/quirks.h`
- **Purpose:** Provides `truncate()` helper for Wayland-safe string lengths.
- **Important symbols/config:** hardcoded `libwaylandMaxBufferSize=4096`, computes conservative UTF-16→UTF-8 safe max.
- **Dependencies:** Qt `QString`.
- **Integration role:** Defensive utility for protocol fields that may come from untrusted/huge external sources.
- **Risks:** Heuristic margin (`-100`, `/3`) is conservative but protocol/implementation assumptions could drift.
- **Study notes:** Used in window-management title/appId paths where XWayland/user strings may exceed limits.

### `sources/desktop/kwin/src/wayland/region.cpp`
- **Purpose:** Implements `wl_region` server object.
- **Important symbols/config:** mutable `Region m_region`; handlers for `add` and `subtract`.
- **Dependencies:** `Region` core type, `resource_cast`.
- **Integration role:** Shared primitive consumed by other protocols (e.g., pointer constraints).
- **Risks:** No bounds validation here; relies on downstream region users for semantic checks.
- **Study notes:** Object self-deletes on resource destroy.

### `sources/desktop/kwin/src/wayland/region_p.h`
- **Purpose:** Declares private `RegionInterface` protocol wrapper.
- **Important symbols/config:** static `get(wl_resource*)`, overrides `region_add/subtract/destroy`.
- **Dependencies:** core region type, `qwayland-server-wayland.h`.
- **Integration role:** Internal access point to decode `wl_region` resources into KWin `Region`.
- **Risks:** None beyond normal Wayland resource lifetime handling.
- **Study notes:** Header is intentionally private (`_p`) and not an external API surface.

### `sources/desktop/kwin/src/wayland/relativepointer_v1.cpp`
- **Purpose:** Implements `zwp_relative_pointer_manager_v1` and per-pointer relative motion events.
- **Important symbols/config:** `s_version=1`; `sendRelativeMotion(delta, deltaNonAccelerated, time)` splits 64-bit timestamp hi/lo.
- **Dependencies:** `PointerInterface`, `SeatInterface`, `SurfaceInterface`, pointer private accessors.
- **Integration role:** Delivers relative motion stream independent of absolute pointer clipping.
- **Risks:** Scales accelerated delta via `toSurfaceLocal` but non-accelerated delta is sent raw; consumers must interpret correctly.
- **Study notes:** Relative pointer resources are tied to pointer focus client at send time.

### `sources/desktop/kwin/src/wayland/relativepointer_v1.h`
- **Purpose:** Public manager wrapper for relative pointer protocol global.
- **Important symbols/config:** RAII global object only, no event API on this class.
- **Dependencies:** Display, QObject.
- **Integration role:** Enables creation of relative pointer resources; seat triggers actual events.
- **Risks:** None intrinsic.
- **Study notes:** Behavioral contract is documented as delegated to `SeatInterface`.

### `sources/desktop/kwin/src/wayland/relativepointer_v1_p.h`
- **Purpose:** Private protocol classes for relative pointer manager/resource.
- **Important symbols/config:** `RelativePointerV1Interface::get(PointerInterface*)`; destroy override only request-side.
- **Dependencies:** generated unstable-v1 header.
- **Integration role:** Stores resource map and sends relative motion frames.
- **Risks:** Minimal; correctness mostly in caller event timing and focus logic.
- **Study notes:** Mirrors gesture extension pattern: extension object owned by `PointerInterfacePrivate`.

### `sources/desktop/kwin/src/wayland/screencast_v1.cpp`
- **Purpose:** Implements KDE screencast unstable v1 protocol manager and stream resource wrappers.
- **Important symbols/config:** `s_version=6`; per-stream API `sendCreated/sendFailed/sendClosed/sendObjectSerial`; manager emits typed requests for output/window/virtual-output/region.
- **Dependencies:** `Display`, `ClientConnection`, `OutputInterface`, protocol-generated headers.
- **Integration role:** Client request ingress for screencast session creation; compositor backend fulfills stream and reports lifecycle.
- **Risks:** Cursor mode is a bitflag enum but cast directly from uint32 client value without validation here.
- **Study notes:** Stream resource destruction emits `finished()` unless already closed, then object is `deleteLater()`.

### `sources/desktop/kwin/src/wayland/screencast_v1.h`
- **Purpose:** Public API for screencast manager and per-stream objects.
- **Important symbols/config:** `CursorMode {Hidden=1, Embedded=2, Metadata=4}`; request signals include stream handle for async fulfillment.
- **Dependencies:** `Rect`, `QSize`, `OutputInterface`.
- **Integration role:** Defines compositor-facing contract for accepting/rejecting screencast requests.
- **Risks:** Consumers must manage stream object lifecycle and signal ordering (`finished` vs `sendClosed`).
- **Study notes:** `sendObjectSerial()` is version-gated internally.

### `sources/desktop/kwin/src/wayland/screenedge_v1.cpp`
- **Purpose:** Implements KDE screen-edge manager and auto-hide edge objects.
- **Important symbols/config:** `s_version=1`; border enum mapping to `ElectricBorder`; validates surface role must be `"layer_surface_v1"`.
- **Dependencies:** `Display`, `SurfaceInterface`, `effect/globals.h` border enums.
- **Integration role:** Allows clients (typically panels) to request edge activation/deactivation hooks for auto-hide behavior.
- **Risks:** Role check is string-based (`role->name()=="layer_surface_v1"`), fragile if role naming changes.
- **Study notes:** Per-edge object forwards only `activate`/`deactivate` requests as signals; compositor decides actual behavior.

### `sources/desktop/kwin/src/wayland/screenedge_v1.h`
- **Purpose:** Public wrappers for screen-edge manager and edge instance.
- **Important symbols/config:** `edgeRequested(AutoHideScreenEdgeV1Interface*)`, edge accessors `surface()` and `border()`.
- **Dependencies:** `ElectricBorder`, `SurfaceInterface`.
- **Integration role:** Event API for panel/edge policy subsystem.
- **Risks:** No explicit nullability contract for `surface()` after client/resource teardown.
- **Study notes:** Edge object owns its protocol private implementation via unique_ptr.

### `sources/desktop/kwin/src/wayland/seat.cpp`
- **Purpose:** Central Wayland seat implementation: pointer/keyboard/touch focus, event dispatch, DnD, clipboard selection, primary selection, gesture and relative pointer forwarding.
- **Important symbols/config:** protocol `wl_seat` version `10`; capability bits; global state structs (`globalPointer`, `globalKeyboard`, `globalDataDevice`, `drag`); serial-based freshness checks for selection.
- **Dependencies:** Almost all input/data subsystems (`pointer`, `keyboard`, `touch`, data device/control, primary selection, text input v2/v3, relative pointer, gestures, constraints).
- **Integration role:** Core orchestrator between compositor input pipeline and protocol objects; authoritative state holder for focus, grabs, drags, selections.
- **Risks:** High complexity and many interleavings (drag vs pointer focus, selection races, serial ordering, surface destruction callbacks); regressions here affect broad protocol correctness.
- **Study notes:** Includes explicit Klipper race workaround using MIME marker `application/x-kde-onlyReplaceEmpty`; pointer events are inhibited during pointer drag targets with data devices.

### `sources/desktop/kwin/src/wayland/seat.h`
- **Purpose:** Large public API for seat capabilities and all input/data/drag operations.
- **Important symbols/config:** Rich notify* methods, focus setters, drag lifecycle methods, and selection APIs; many behavioral docs inline.
- **Dependencies:** inputdevice enums, `SurfaceInterface`, `AbstractDataSource`, text input, pointer/keyboard/touch wrappers.
- **Integration role:** Primary interface used by higher-level compositor input code.
- **Risks:** Broad API surface with historical naming/docs inconsistencies (typos like “finch/holde”, “focuced”); callers must follow ordering expectations (timestamp, enter, frame, etc.).
- **Study notes:** Strong documentation embedded here is the best reference for intended event sequencing.

### `sources/desktop/kwin/src/wayland/seat_p.h`
- **Purpose:** Private storage and internals for `SeatInterface`.
- **Important symbols/config:** contains mutable protocol state and helper methods (`register*`, `offer*`, `startDrag`, serial/state tracking).
- **Dependencies:** `qwayland-server-wayland.h`, all device/source forward declarations.
- **Integration role:** Internal backbone that seat.cpp mutates; encapsulates per-seat global state and resource maps.
- **Risks:** State is dense and cross-coupled; changes require careful invariants auditing.
- **Study notes:** `globalDataDevice` centralizes offers lists for focused client and must stay synchronized with selection changes.

### `sources/desktop/kwin/src/wayland/securitycontext_v1.cpp`
- **Purpose:** Implements `wp_security_context_manager_v1` and listener-based security context setup flow.
- **Important symbols/config:** `s_version=1`; per-context fields `sandboxEngine`, `appId`, `instanceId`, committed guard; creation uses `listen_fd` + `close_fd`.
- **Dependencies:** `Display`, `FileDescriptor`, `DisplayPrivate`/`SecurityContext` backend type.
- **Integration role:** Allows sandboxed clients to register metadata and a listener channel used for security-scoped connection handling.
- **Risks:** `instance_id` is accepted but unused in shown code; security enforcement is deferred to `SecurityContext` implementation not included here.
- **Study notes:** Commit validates non-empty app ID and sandbox engine; post-commit mutation attempts raise `error_already_used`.

### `sources/desktop/kwin/src/wayland/securitycontext_v1.h`
- **Purpose:** Public manager wrapper declaration for security context global.
- **Important symbols/config:** QObject with private impl pointer only.
- **Dependencies:** `Display`.
- **Integration role:** Constructor installs protocol global; no additional API exposed.
- **Risks:** Header lacks explicit `#pragma once` (in provided snippet), potential include-guard issue unless handled elsewhere.
- **Study notes:** All operational behavior resides in cpp-local private classes.

### `sources/desktop/kwin/src/wayland/server_decoration.cpp`
- **Purpose:** Implements KDE server-decoration manager and per-surface decoration objects.
- **Important symbols/config:** `s_version=1`; mode mapping helper (`None/Client/Server`); static list for `ServerSideDecorationInterface::get(surface)`.
- **Dependencies:** `Display`, `SurfaceInterface`, Wayland server-decoration protocol.
- **Integration role:** Negotiation channel for client/server decoration preference and compositor-applied mode.
- **Risks:** Global static list lookup is linear; acceptable today but global mutable registry can become maintenance risk.
- **Study notes:** Client requested mode is stored as `preferredMode`; effective `preferredMode()` falls back to manager default when unset.

### `sources/desktop/kwin/src/wayland/server_decoration.h`
- **Purpose:** Public API for server-side decoration manager and decoration objects.
- **Important symbols/config:** `Mode` enum and `preferredModeChanged` signal; static `get(surface)` lookup.
- **Dependencies:** `SurfaceInterface`, QObject.
- **Integration role:** Used by compositor decoration policy to set defaults and react to client preferences.
- **Risks:** Preference is advisory; callers must explicitly call `setMode()` to acknowledge/requested behavior.
- **Study notes:** Metatype declarations enable mode/object use in queued signals.

### `sources/desktop/kwin/src/wayland/server_decoration_palette.cpp`
- **Purpose:** Implements palette preference protocol for server-side decorations per surface.
- **Important symbols/config:** `s_version=1`; manager tracks `palettes` list; palette object stores a `QString palette` and emits `paletteChanged`.
- **Dependencies:** `Display`, `SurfaceInterface`, protocol-generated palette headers.
- **Integration role:** Lets clients hint decoration palette theme to compositor.
- **Risks:** Manager lookup `paletteForSurface()` is linear; no dedup guard if client creates multiple palette objects for same surface.
- **Study notes:** Invalid-surface request logs warning and posts protocol error.

### `sources/desktop/kwin/src/wayland/server_decoration_palette.h`
- **Purpose:** Public manager/object declarations for decoration palette extension.
- **Important symbols/config:** manager signal `paletteCreated`, per-object accessors `palette()` and `surface()`.
- **Dependencies:** `Display`, `SurfaceInterface`, QObject.
- **Integration role:** API consumed by decoration subsystem to retrieve requested palette for a surface.
- **Risks:** Palette is free-form string; validation/mapping is external.
- **Study notes:** `paletteForSurface()` explicitly returns `nullptr` if none exists, so callers must handle absence as normal state.


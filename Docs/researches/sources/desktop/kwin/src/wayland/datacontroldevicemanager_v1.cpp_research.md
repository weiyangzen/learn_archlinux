# Research: sources/desktop/kwin/src/wayland/datacontroldevicemanager_v1.cpp

Source group: `group-011452-4faa5789c24e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/wayland/CMakeLists.txt`
- **Purpose:** Build wiring for KWin Wayland server module: protocol codegen, source compilation, and developer-header installation.
- **Important symbols/config:** `WaylandProtocols_xml` object library; `ecm_add_qtwayland_server_protocol_kde(...)` over a large protocol XML set (core, Plasma, staging/unstable, project-local); links `Qt::Core`, `Wayland::Server`, and into `kwin`.
- **Dependencies/integration/risk/study:** Central contract between protocol XML availability and C++ wrappers (`qwayland-server-*` / `wayland-*-server-protocol.h`). Risk is version skew/missing XML paths causing build or ABI drift; study together with `DESIGN.md` and per-protocol impl files.

### `sources/desktop/kwin/src/wayland/DESIGN.md`
- **Purpose:** Design guidance for implementing Wayland interfaces with QtWayland scanner-generated classes.
- **Important symbols/config:** Public QObject PIMPL wrapper + private class inheriting `QtWaylandServer::<iface>`; one class handles protocol interface versions, not different protocol generations; lifecycle hooks `_bind_resource`, `_destroy_resource`, explicit destructor request handling.
- **Dependencies/integration/risk/study:** Explains expected patterns used across this directory. Risk: mixing old/new patterns or mishandling destructor semantics (`wl_resource_destroy`) can leak or protocol-break.

### `sources/desktop/kwin/src/wayland/abstract_data_source.cpp`
- **Purpose:** Minimal shared implementation for DnD/selection source state.
- **Important symbols/config:** `setKeyboardModifiers()`, `setExclusiveAction()`, state change signals.
- **Dependencies/integration/risk/study:** Used by `DataSourceInterface` and `DataControlSourceV1Interface`; risk is negotiation bugs if signals/state aren’t propagated.

### `sources/desktop/kwin/src/wayland/abstract_data_source.h`
- **Purpose:** Base abstraction for transferable data sources (clipboard + DnD).
- **Important symbols/config:** `DnDAction`/`DnDActions`; virtual contract (`requestData`, `cancel`, `mimeTypes`, DnD methods); state flags (`m_dndCancelled`, `m_dndDropped`, `m_exclusiveAction`).
- **Dependencies/integration/risk/study:** Depends on Wayland client identity (`wl_client`) and `FileDescriptor`; core input to data-device action negotiation logic.

### `sources/desktop/kwin/src/wayland/abstract_drop_handler.cpp`
- **Purpose:** Base QObject constructor-only implementation for drop handlers.
- **Dependencies/integration/risk/study:** Simple glue; behavior defined by subclasses (`DataDeviceInterface`).

### `sources/desktop/kwin/src/wayland/abstract_drop_handler.h`
- **Purpose:** Abstract API for drag target updates/motion/drop.
- **Important symbols/config:** Pure virtual `updateDragTarget`, `motion`, `drop`.
- **Dependencies/integration/risk/study:** Connects seat/pointer drag flow to protocol-facing handlers.

### `sources/desktop/kwin/src/wayland/alphamodifier_v1.cpp`
- **Purpose:** Implements `wp_alpha_modifier_v1` surface alpha multiplier protocol.
- **Important symbols/config:** `s_version=1`; manager creates one `AlphaModifierSurfaceV1` per surface; `set_multiplier` maps `uint32_t` to normalized double; teardown resets pending alpha to 1 and marks commit field.
- **Dependencies/integration/risk/study:** Tightly integrated with `SurfaceInterfacePrivate::pending` and commit pipeline; risk around surface lifetime and duplicate object creation enforcement.

### `sources/desktop/kwin/src/wayland/alphamodifier_v1.h`
- **Purpose:** Public manager/surface class declarations for alpha modifier protocol.
- **Important symbols/config:** Private inheritance from generated `QtWaylandServer` classes; `QPointer<SurfaceInterface>` guards destroyed surface access.
- **Dependencies/integration/risk/study:** API is intentionally thin; logic lives in cpp and surface-private state handling.

### `sources/desktop/kwin/src/wayland/appmenu.cpp`
- **Purpose:** Implements KDE appmenu Wayland protocol for associating a surface with DBus appmenu address.
- **Important symbols/config:** `s_version=2`; manager tracks `appmenus`, creates per-surface `AppMenuInterface`; address updates emitted via `addressChanged`.
- **Dependencies/integration/risk/study:** Integrates surface identity with external DBus appmenu consumers; risk is stale mappings if surface/appmenu destruction ordering is mishandled.

### `sources/desktop/kwin/src/wayland/appmenu.h`
- **Purpose:** Public API for appmenu manager and per-surface object.
- **Important symbols/config:** `InterfaceAddress {serviceName, objectPath}`; signal `appMenuCreated`, `addressChanged`.
- **Dependencies/integration/risk/study:** Consumer-facing lookup (`appMenuForSurface`) is linear scan; acceptable scale assumption should be validated.

### `sources/desktop/kwin/src/wayland/backgroundeffect_v1.cpp`
- **Purpose:** Implements ext background-effect protocol (currently blur region/capability).
- **Important symbols/config:** `s_version=1`; manager capability broadcast with delayed removal (`QTimer` debounce 100ms); per-surface object updates `pending->blurRegion`.
- **Dependencies/integration/risk/study:** Uses `RegionInterface` and surface scale transform; risk from scale conversions and capability churn semantics.

### `sources/desktop/kwin/src/wayland/backgroundeffect_v1.h`
- **Purpose:** Declarations for background-effect manager/surface.
- **Important symbols/config:** Capability control methods `addBlurCapability/removeBlurCapability`; `QPointer<SurfaceInterface>`.
- **Dependencies/integration/risk/study:** Designed as compositor capability bridge to clients.

### `sources/desktop/kwin/src/wayland/clientconnection.cpp`
- **Purpose:** QObject wrapper around `wl_client` with metadata and lifecycle hooks.
- **Important symbols/config:** Captures credentials (`pid/uid/gid`), executable path, scale override, security-context app id; destroy listener sets `tearingDown` and emits `aboutToBeDestroyed`.
- **Dependencies/integration/risk/study:** Used broadly for policy/filtering and per-client behavior; risk: lifetime races if consumers assume client valid after teardown signal.

### `sources/desktop/kwin/src/wayland/clientconnection.h`
- **Purpose:** Public API for querying and controlling a Wayland client connection.
- **Important symbols/config:** `flush`, `destroy`, cast operators to `wl_client*`, `setScaleOverride`, `setSecurityContextAppId`, `get(wl_client*)`.
- **Dependencies/integration/risk/study:** Forms base identity type used by display and protocol layers.

### `sources/desktop/kwin/src/wayland/colormanagement_v1.cpp`
- **Purpose:** Full implementation of `wp_color_manager_v1` family (surface/output color descriptions, parametric creator, feedback).
- **Important symbols/config:** Advertises supported features/primaries/TF/intent with version-gated events; validates/creates `ImageDescriptionV1`; maps protocol intents/primaries/TF to KWin color model; clamps nonsensical HDR metadata.
- **Dependencies/integration/risk/study:** Deep integration with `SurfaceInterfacePrivate`, `OutputInterface`, `core/colorspace`, and client executable heuristics (`wine/gamescope` type override). Risk surface is high: protocol-version branching, numeric conversions, metadata validation, and global `s_idCounter` semantics.

### `sources/desktop/kwin/src/wayland/colormanagement_v1.h`
- **Purpose:** Declarations for all color-management protocol objects.
- **Important symbols/config:** Classes: `ColorManagerV1`, `ColorSurfaceV1`, `ColorFeedbackSurfaceV1`, `ColorParametricCreatorV1`, `ImageDescriptionV1`, `ColorManagementOutputV1`.
- **Dependencies/integration/risk/study:** Header exposes complex state machines and optional fields; good anchor for protocol-to-core mapping review.

### `sources/desktop/kwin/src/wayland/colorrepresentation_v1.cpp`
- **Purpose:** Implements color representation protocol for YUV coefficients/range on surfaces.
- **Important symbols/config:** Advertises supported combinations; validates alpha mode and coefficient/range requests; `maybeEmitProtocolErrors()` checks selected representation vs attached buffer pixel format.
- **Dependencies/integration/risk/study:** Depends on `FormatInfo` (`drm_formats`) and surface pending state; risk: mismatch detection timing and incomplete chroma-location support (`TODO`).

### `sources/desktop/kwin/src/wayland/colorrepresentation_v1.h`
- **Purpose:** Declarations for color-representation manager and per-surface object.
- **Important symbols/config:** `maybeEmitProtocolErrors()` is key integration hook during commit/validation path.
- **Dependencies/integration/risk/study:** Surface lifetime via `QPointer`; error reporting expected by protocol conformance.

### `sources/desktop/kwin/src/wayland/compositor.cpp`
- **Purpose:** Implements core `wl_compositor` global (surface + region creation).
- **Important symbols/config:** `s_version=6`; creates raw `wl_surface`/`wl_region` resources then wraps as `SurfaceInterface`/`RegionInterface`; emits `surfaceCreated`.
- **Dependencies/integration/risk/study:** Foundational entrypoint for client surfaces; allocation failure paths handled via no-memory errors.

### `sources/desktop/kwin/src/wayland/compositor.h`
- **Purpose:** Public wrapper for compositor global.
- **Important symbols/config:** `display()` accessor and `surfaceCreated` signal.
- **Dependencies/integration/risk/study:** Core integration point for higher-level surface lifecycle managers.

### `sources/desktop/kwin/src/wayland/contenttype_v1.cpp`
- **Purpose:** Implements `wp_content_type_manager_v1`/`wp_content_type_v1` surface hinting.
- **Important symbols/config:** Maps protocol type enum to internal `ContentType`; enforces one content-type object per surface; destroy resets to `None`.
- **Dependencies/integration/risk/study:** Feeds rendering/power heuristics via `SurfaceInterfacePrivate::pending->contentType`.

### `sources/desktop/kwin/src/wayland/contenttype_v1.h`
- **Purpose:** Declarations for content type manager/surface object.
- **Important symbols/config:** Manager privately inherits generated protocol; surface object is QObject + protocol impl.
- **Dependencies/integration/risk/study:** Small API, but correctness depends on surface-private commit integration.

### `sources/desktop/kwin/src/wayland/cursorshape_v1.cpp`
- **Purpose:** Implements cursor-shape protocol for pointer/tablet tool cursor theme names.
- **Important symbols/config:** Manager creates `wp_cursor_shape_device_v1`; `shapeName()` maps protocol enum to standard cursor names; serial/client-focus checks gate acceptance.
- **Dependencies/integration/risk/study:** Integrates with `PointerInterface` and `TabletToolV2Interface`; risk: silent ignores when serial/focus mismatch (expected protocol behavior but can confuse clients).

### `sources/desktop/kwin/src/wayland/cursorshape_v1.h`
- **Purpose:** Public manager declaration.
- **Important symbols/config:** PIMPL only; no direct public methods.
- **Dependencies/integration/risk/study:** Behavior entirely internal/protocol-driven.

### `sources/desktop/kwin/src/wayland/datacontroldevice_v1.cpp`
- **Purpose:** Implements per-seat `ext_data_control_device_v1` (clipboard manager extension).
- **Important symbols/config:** Tracks selection/primary-selection sources; rejects source reuse across seat selections; creates `DataControlOfferV1Interface` and sends offers.
- **Dependencies/integration/risk/study:** Hooks into `SeatInterfacePrivate` registry and `AbstractDataSource`; risk: privileged clipboard semantics and source lifecycle/cancel interactions.

### `sources/desktop/kwin/src/wayland/datacontroldevice_v1.h`
- **Purpose:** Public API for data-control device instance.
- **Important symbols/config:** Accessors for seat/selection sources; signals for selection changes.
- **Dependencies/integration/risk/study:** Companion to manager and source classes; typed metatype for signal transport.

### `sources/desktop/kwin/src/wayland/datacontroldevicemanager_v1.cpp`
- **Purpose:** Implements global `ext_data_control_manager_v1`.
- **Important symbols/config:** `s_version=1`; creates data sources and seat-bound data devices; emits creation signals.
- **Dependencies/integration/risk/study:** Entry for privileged clients; seat validity + allocation failures are guarded.

### `sources/desktop/kwin/src/wayland/datacontroldevicemanager_v1.h`
- **Purpose:** Public manager declaration/signals for data-control v1.
- **Dependencies/integration/risk/study:** Used by compositor policy components to observe privileged clipboard clients.

### `sources/desktop/kwin/src/wayland/datacontroloffer_v1.cpp`
- **Purpose:** Implements `ext_data_control_offer_v1` receiving side.
- **Important symbols/config:** `receive` forwards MIME + FD to source; sends all current and future offered MIME types.
- **Dependencies/integration/risk/study:** Depends on `AbstractDataSource` signal contract; risk: FD ownership correctness (wrapped in `FileDescriptor`) and null-source scenarios.

### `sources/desktop/kwin/src/wayland/datacontroloffer_v1.h`
- **Purpose:** Public wrapper for ext data-control offer resource.
- **Important symbols/config:** `sendAllOffers()`, `resource()` access.
- **Dependencies/integration/risk/study:** Mostly internal to data-control device flow.

### `sources/desktop/kwin/src/wayland/datacontrolsource_v1.cpp`
- **Purpose:** Implements `ext_data_control_source_v1` as `AbstractDataSource`.
- **Important symbols/config:** Stores MIME offers from client; `requestData` sends `send`; `cancel` sends `cancelled`; static `get(wl_resource*)`.
- **Dependencies/integration/risk/study:** Bridges ext-data-control protocol into generic source abstraction; lifecycle emits `aboutToBeDestroyed`.

### `sources/desktop/kwin/src/wayland/datacontrolsource_v1.h`
- **Purpose:** Public source class declaration for data-control protocol.
- **Dependencies/integration/risk/study:** Parallel to classic `DataSourceInterface`; useful to compare for feature differences.

### `sources/desktop/kwin/src/wayland/datadevice.cpp`
- **Purpose:** Implements `wl_data_device` copy/paste + drag-and-drop target behavior.
- **Important symbols/config:** `DragAndDropIcon` role management; `chooseDndAction()` arbitration (exclusive action, modifiers, preferred action, fallback); drag target enter/motion/leave, offer lifetime management.
- **Dependencies/integration/risk/study:** Heavy integration with `SeatInterface`, `SurfaceInterface`, `DataOfferInterface`, `AbstractDataSource`; risk: complex DnD state machine, connection cleanup, and protocol-version semantics.

### `sources/desktop/kwin/src/wayland/datadevice.h`
- **Purpose:** Public API for per-seat data device and DnD icon object.
- **Important symbols/config:** Signals `dragRequested`, `selectionChanged`; implements `AbstractDropHandler`.
- **Dependencies/integration/risk/study:** Central for compositor DnD orchestration.

### `sources/desktop/kwin/src/wayland/datadevice_p.h`
- **Purpose:** Private protocol subclass/state for `DataDeviceInterface`.
- **Important symbols/config:** `Drag` struct (current surface, offer, signal connections); protocol callbacks overrides.
- **Dependencies/integration/risk/study:** Key place for lifecycle/cleanup correctness in DnD transitions.

### `sources/desktop/kwin/src/wayland/datadevicemanager.cpp`
- **Purpose:** Implements global `wl_data_device_manager`.
- **Important symbols/config:** `s_version=3`; creates `DataSourceInterface` and `DataDeviceInterface`.
- **Dependencies/integration/risk/study:** Base clipboard/DnD entrypoint for standard Wayland clients.

### `sources/desktop/kwin/src/wayland/datadevicemanager.h`
- **Purpose:** Public manager declaration for wl_data_device_manager.
- **Dependencies/integration/risk/study:** Emits creation signals used by seat/compositor management code.

### `sources/desktop/kwin/src/wayland/dataoffer.cpp`
- **Purpose:** Implements `wl_data_offer` receiving side for clipboard/DnD transfer + DnD action negotiation.
- **Important symbols/config:** Version-dependent defaults for old clients; validates action masks/preferred action; `finish` / `discarded` lifecycle; emits `dragAndDropActionsChanged`.
- **Dependencies/integration/risk/study:** Coupled with `DataDeviceInterface` arbitration and `AbstractDataSource` callbacks; risk in protocol-version edge behavior and post-finish request handling.

### `sources/desktop/kwin/src/wayland/dataoffer.h`
- **Purpose:** Public wrapper for `wl_data_offer`.
- **Important symbols/config:** Accessors for supported/preferred DnD actions; `dndAction()` event sender.
- **Dependencies/integration/risk/study:** Critical API surface for DnD action matching.

### `sources/desktop/kwin/src/wayland/datasource.cpp`
- **Purpose:** Implements `wl_data_source` as concrete `AbstractDataSource`.
- **Important symbols/config:** MIME offer tracking; source action mask parsing; emits target/action/dnd lifecycle events (`drop_performed`, `dnd_finished`, `cancelled` with version guards).
- **Dependencies/integration/risk/study:** Partner to `DataOfferInterface`/`DataDeviceInterface`; risk in version-conditional semantics and accepted-state bookkeeping.

### `sources/desktop/kwin/src/wayland/datasource.h`
- **Purpose:** Public data source API declaration.
- **Important symbols/config:** Adds `resource()`, `xdgToplevelDrag()` access, DnD overrides.
- **Dependencies/integration/risk/study:** Extensible base used across clipboard and advanced DnD features.

### `sources/desktop/kwin/src/wayland/datasource_p.h`
- **Purpose:** Private state/protocol subclass for `DataSourceInterface`.
- **Important symbols/config:** Stores MIME/action state, selected action, acceptance flags, optional `xdgToplevelDrag`.
- **Dependencies/integration/risk/study:** Useful when tracing source-side DnD state bugs.

### `sources/desktop/kwin/src/wayland/display.cpp`
- **Purpose:** Core Wayland display/event-loop wrapper and client creation hub.
- **Important symbols/config:** Creates `wl_display` + loop; socket management; Qt notifier-based dispatch/flush; client-created listener emits `clientConnected`; output/seat registries; `bufferForResource()` type dispatch; `SecurityContext` helper for tagged client creation via custom FDs.
- **Dependencies/integration/risk/study:** Foundational for all Wayland globals. Risks: event-loop integration correctness, cleanup ordering, and security-context FD lifecycle.

### `sources/desktop/kwin/src/wayland/display.h`
- **Purpose:** Public display server API.
- **Important symbols/config:** Socket add/start/flush, serial management, client creation, output/seat queries, buffer lookup, max buffer size.
- **Dependencies/integration/risk/study:** Primary integration object passed to most protocol managers.

### `sources/desktop/kwin/src/wayland/display_p.h`
- **Purpose:** Private display internals and `SecurityContext` class declarations.
- **Important symbols/config:** `DisplayPrivate` fields for display/loop/notifier/lists/listener; `SecurityContext` lifecycle on `listenFd`/`closeFd`.
- **Dependencies/integration/risk/study:** Important for understanding client tagging and dynamic security sockets.

### `sources/desktop/kwin/src/wayland/dpms.cpp`
- **Purpose:** Implements KDE DPMS manager/protocol objects for output power state control.
- **Important symbols/config:** `s_version=1`; per-output `DpmsInterface` sends supported/mode/done and reacts to backend capability/mode changes; `set` maps to `workspace()->requestDpmsState`.
- **Dependencies/integration/risk/study:** Integrates Wayland client requests with backend outputs and workspace policy; risk around global-on/off behavior granularity.

### `sources/desktop/kwin/src/wayland/dpms.h`
- **Purpose:** Public DPMS manager declaration and high-level documentation.
- **Dependencies/integration/risk/study:** Docs reference older creation pattern; verify against current object construction usage elsewhere.

### `sources/desktop/kwin/src/wayland/drmlease_v1.cpp`
- **Purpose:** Implements DRM lease protocol (`wp_drm_lease_*`) for non-desktop outputs/VR leasing.
- **Important symbols/config:** Manager tracks GPUs and lease devices; device tracks connectors/requests/leases and DRM master state; connector offer/withdraw lifecycle; request validation; lease grant/deny/revoke with FD passing.
- **Dependencies/integration/risk/study:** Deeply tied to DRM backend (`DrmBackend`, `DrmGpu`, `DrmOutput`, `DrmLease`) and VT/master transitions. High-risk state machine: hotplug, master loss, connector withdrawal, pending FD queue, and lease revocation correctness.

### `sources/desktop/kwin/src/wayland/drmlease_v1.h`
- **Purpose:** Public manager API for DRM lease subsystem.
- **Important symbols/config:** `leaseDeviceForGpu()` for backend integration.
- **Dependencies/integration/risk/study:** Thin facade; heavy logic in private header/cpp.

### `sources/desktop/kwin/src/wayland/drmlease_v1_p.h`
- **Purpose:** Internal class declarations for DRM lease device/connector/request/lease objects.
- **Important symbols/config:** Maintains connector map, pending FDs, active lease/request lists, protocol callback overrides.
- **Dependencies/integration/risk/study:** Primary contract for complex lease lifecycle; study alongside cpp for invariants.

### `sources/desktop/kwin/src/wayland/externalbrightness_v1.cpp`
- **Purpose:** Implements KDE external brightness control registration protocol.
- **Important symbols/config:** Global creates per-client device objects; device reports capabilities/metadata (`internal`, EDID fragment, DDC/CI, max/observed brightness) and receives compositor `setBrightness()` requests via `requested_brightness`.
- **Dependencies/integration/risk/study:** Bridges Wayland clients to `BrightnessDevice` abstraction. Risks: input validation (max brightness defaults), commit-before-use sequencing, and conversion edge cases.

### `sources/desktop/kwin/src/wayland/externalbrightness_v1.h`
- **Purpose:** Declarations for brightness global and device objects.
- **Important symbols/config:** Device inherits both generated protocol class and `BrightnessDevice`.
- **Dependencies/integration/risk/study:** Important polymorphic integration point with core brightness management.

### `sources/desktop/kwin/src/wayland/fifo_v1.cpp`
- **Purpose:** Implements FIFO protocol surface controls (`set_barrier`, `wait_barrier`) for transaction ordering hints.
- **Important symbols/config:** One FIFO object per surface; sets pending flags `fifoBarrier` and `hasFifoWaitCondition`.
- **Dependencies/integration/risk/study:** Integrates with transaction/commit pipeline in `SurfaceInterfacePrivate`; risk is semantic mismatch if downstream transaction logic ignores flags.

### `sources/desktop/kwin/src/wayland/fifo_v1.h`
- **Purpose:** Declarations for FIFO manager and per-surface object.
- **Dependencies/integration/risk/study:** Thin layer; behavior mostly in surface transaction handling elsewhere.

### `sources/desktop/kwin/src/wayland/filtered_display.cpp`
- **Purpose:** Specialized `Display` subclass enabling per-client global filtering.
- **Important symbols/config:** On `runningChanged(true)`, installs `wl_display_set_global_filter`; callback maps `wl_client` to `ClientConnection` and delegates policy to virtual `allowInterface`.
- **Dependencies/integration/risk/study:** Security/policy-critical; incorrect `allowInterface` implementations can overexpose globals.

### `sources/desktop/kwin/src/wayland/filtered_display.h`
- **Purpose:** Abstract API for filtered display policy.
- **Important symbols/config:** Pure virtual `allowInterface(ClientConnection*, QByteArray)`.
- **Dependencies/integration/risk/study:** Intended extension point for trusted/untrusted client separation.

### `sources/desktop/kwin/src/wayland/fixes.cpp`
- **Purpose:** Implements `wl_fixes` helper protocol (currently registry destruction request).
- **Important symbols/config:** `s_version=1`; `fixes_destroy_registry` calls `wl_resource_destroy(registry)`.
- **Dependencies/integration/risk/study:** Small compatibility utility; verify client expectations and safety of registry-destroy semantics.

### `sources/desktop/kwin/src/wayland/fixes.h`
- **Purpose:** Public declaration for fixes global wrapper.
- **Dependencies/integration/risk/study:** Minimal surface area.

### `sources/desktop/kwin/src/wayland/fractionalscale_v1.cpp`
- **Purpose:** Implements standard `wp_fractional_scale_manager_v1` and per-surface preferred-scale object.
- **Important symbols/config:** One scale object per surface; preferred scale sent as `round(scale*120)`; tracks pointer in `SurfaceInterfacePrivate`.
- **Dependencies/integration/risk/study:** Coordinates with surface preferred buffer scale; risk around duplicate object errors and destroy/reset behavior.

### `sources/desktop/kwin/src/wayland/fractionalscale_v1.h`
- **Purpose:** Public manager declaration for fractional-scale v1.
- **Dependencies/integration/risk/study:** PIMPL wrapper only.

### `sources/desktop/kwin/src/wayland/fractionalscale_v1_p.h`
- **Purpose:** Private per-surface fractional-scale v1 declaration.
- **Important symbols/config:** Static `get(surface)`, `setPreferredScale(qreal)`.
- **Dependencies/integration/risk/study:** Useful when tracing preferred-scale propagation to clients.

### `sources/desktop/kwin/src/wayland/fractionalscale_v2.cpp`
- **Purpose:** Implements project-local `xx_fractional_scale_v2` with bidirectional scale factors.
- **Important symbols/config:** Manager version 1; per-surface object sets compositor->client scale (`send_scale_factor` 8.24 fixed) and accepts client->compositor scale updates.
- **Dependencies/integration/risk/study:** Directly modifies `SurfaceInterfacePrivate` scale fields; risk in precision/overflow and reset-on-destroy semantics.

### `sources/desktop/kwin/src/wayland/fractionalscale_v2.h`
- **Purpose:** Public declarations for v2 fractional scale manager/object.
- **Dependencies/integration/risk/study:** Non-standard protocol (`xx_*`), so interoperability/documentation discipline matters.

### `sources/desktop/kwin/src/wayland/idle.cpp`
- **Purpose:** Implements KDE idle timeout protocol (`org_kde_kwin_idle`).
- **Important symbols/config:** Creates per-request `IdleTimeoutInterface` with `IdleDetector(FollowsInhibitors)`; sends `idle/resumed`; supports `simulate_user_activity`.
- **Dependencies/integration/risk/study:** Depends on input/idle detector subsystem; exposes global activity signal to clients (privacy/policy consideration).

### `sources/desktop/kwin/src/wayland/idle.h`
- **Purpose:** Public idle manager declaration with detailed behavior notes.
- **Dependencies/integration/risk/study:** Documentation highlights security/privacy tradeoff explicitly.

### `sources/desktop/kwin/src/wayland/idle_p.h`
- **Purpose:** Private declarations for idle manager and timeout objects.
- **Important symbols/config:** Protocol callback overrides for timeout creation and user-activity simulation.
- **Dependencies/integration/risk/study:** Internal glue to `IdleDetector`.

### `sources/desktop/kwin/src/wayland/idleinhibit_v1.cpp`
- **Purpose:** Implements `zwp_idle_inhibit_manager_v1` and inhibitors tied to surfaces.
- **Important symbols/config:** Manager creates inhibitor per surface; surface-private methods install/remove inhibitor; destroy is resource-driven.
- **Dependencies/integration/risk/study:** Integrates with idle policy evaluation in surface state; risk from lifetime coupling with destroyed surfaces.

### `sources/desktop/kwin/src/wayland/idleinhibit_v1.h`
- **Purpose:** Public idle-inhibit manager declaration.
- **Dependencies/integration/risk/study:** Minimal API; behavior surfaced through `SurfaceInterface` idle inhibition state.

### `sources/desktop/kwin/src/wayland/idleinhibit_v1_p.h`
- **Purpose:** Private declarations for manager and inhibitor protocol objects.
- **Important symbols/config:** `QPointer<SurfaceInterface>` in inhibitor protects against use-after-free.
- **Dependencies/integration/risk/study:** Important for lifecycle safety review.

### `sources/desktop/kwin/src/wayland/idlenotify_v1.cpp`
- **Purpose:** Implements ext idle notify protocol (`ext_idle_notifier_v1`) with two modes.
- **Important symbols/config:** `s_version=2`; creates notifications using `IdleDetector::FollowsInhibitors` or `IgnoresInhibitors`; sends `idled/resumed`.
- **Dependencies/integration/risk/study:** Parallel to KDE idle protocol but extension-specific; similar privacy/policy considerations.

### `sources/desktop/kwin/src/wayland/idlenotify_v1.h`
- **Purpose:** Public idle-notify manager declaration.
- **Dependencies/integration/risk/study:** Thin wrapper over private protocol class.

### `sources/desktop/kwin/src/wayland/inputmethod_v1.cpp`
- **Purpose:** Large implementation of unstable v1 input method stack (`zwp_input_method_v1`, context, keyboard grab, input panel).
- **Important symbols/config:** `s_version=1`; `InputMethodGrabV1` wraps `wl_keyboard` sending keymap/keys/modifiers/repeat info; context forwards commit/preedit/key/modifier/language/direction signals; content-hint/purpose mapping to text-input-v1 enums; input-panel surface role enforcement; activation/deactivation lifecycle across bound resources.
- **Dependencies/integration/risk/study:** Integrates with keyboard, seat, text-input protocol, outputs, surface roles, and input subsystem. High-risk due to protocol complexity, multiple nested objects, and version/serial/state synchronization across IME focus transitions.


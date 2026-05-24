# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandinputmethodcontext_p.h

Source group: `group-014603-ea8d132a78a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandinputdevice_p.h`
- **Purpose:** Internal Wayland seat/input abstraction (`QWaylandInputDevice`) that owns keyboard, pointer, touch, gesture, text-input, clipboard/selection, and tablet interfaces.
- **Important symbols/config:** `QWaylandInputDevice::{Keyboard,Pointer,Touch}`, `QWaylandPointerEvent`, gesture event structs, `QWaylandEventCompressionPrivate`; heavy `QT_CONFIG(...)` gating (`cursor`, `xkbcommon`, `clipboard`, `tabletevent`, primary selection).
- **Dependencies:** Wayland protocol wrappers (`wl_seat`, `wl_keyboard`, `wl_pointer`, `wl_touch`), `QWaylandDisplay/Window/Surface`, QPA event interfaces.
- **Integration role:** Central per-seat state source for focus, modifiers, serial/time, cursor handling, and forwarding input into Qt window system events.
- **Risks / study notes:** Large friend surface and many raw/shared pointers increase coupling; event/frame compression and scroll-frame aggregation are subtle; verify lifetime/focus invalidation paths and serial correctness across gesture/tablet/drag flows.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandinputmethodcontext.cpp`
- **Purpose:** Implements Wayland text-input-method manager bridge and platform input-context behavior for Qt focus objects/windows.
- **Important symbols/config:** `QWaylandTextInputMethod`, `QWaylandInputMethodContext`; `maxStringSize=1000`; offset mapping helpers (`calculateOffset`, map to/from compositor positions).
- **Dependencies:** `QGuiApplication`, `QGuiApplicationPrivate::platformIntegration()->inputContext()`, `QWaylandDisplay`, `QWaylandWindow`, input query/event classes.
- **Integration role:** Enables/disables IM on focused `wl_surface`, syncs cursor/surrounding text/hints/rect/language to compositor, receives preedit/commit/key events and sends to focused QObject.
- **Risks / study notes:** Serial-scoped pending attribute map must stay consistent; position remapping is easy to get wrong for selection/cursor attributes; focus-window transitions can race with surface availability.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandinputmethodcontext_p.h`
- **Purpose:** Private declarations for input-method protocol wrapper (`QWaylandTextInputMethod`) and platform context (`QWaylandInputMethodContext`).
- **Important symbols/config:** Overrides of `qt_text_input_method_v1` callbacks; cached IM state (`visible`, `keyboardRect`, `locale`, `layoutDirection`); pending per-serial event/offset hashes.
- **Dependencies:** QPA `QPlatformInputContext`, Wayland unstable text-input-method v1 protocol headers.
- **Integration role:** Defines the contract used by `qwaylandinputmethodcontext.cpp` and selected from integration reconfiguration.
- **Risks / study notes:** Internal/private API warning applies; hash-keyed pending events imply strict serial ordering assumptions.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandintegration.cpp`
- **Purpose:** Main Wayland QPA platform integration implementation (windows, backing stores, input context, shell/buffer/plugin integrations, services).
- **Important symbols/config:** `QWaylandIntegration`; env keys like `QT_WAYLAND_CLIENT_BUFFER_INTEGRATION`, `QT_WAYLAND_SERVER_BUFFER_INTEGRATION`, `QT_WAYLAND_SHELL_INTEGRATION`, `QT_WAYLAND_INPUTDEVICE_INTEGRATION`; capabilities and factory loading.
- **Dependencies:** `QWaylandDisplay`, client/server buffer integration factories, shell integration factory, input-context factory, clipboard/drag/accessibility/vulkan subsystems.
- **Integration role:** Bootstraps Wayland client runtime, chooses backend plugins, creates platform objects, and wires event-dispatcher flush hooks.
- **Risks / study notes:** Lazy init used from non-GUI threads (mutex-protected only for client buffer path); plugin selection fallback behavior is environment-sensitive; input-context reconfiguration logic is critical for IM correctness.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandintegration_p.h`
- **Purpose:** Private class definition for `QWaylandIntegration`.
- **Important symbols/config:** Inheritance from `QPlatformIntegration` and optional `QEGLIntegration`; owns `mDisplay`, `mClientBufferIntegration`, `mShellIntegration`, `mInputContext`, etc.
- **Dependencies:** QPA interfaces, QtWayland client global/private headers.
- **Integration role:** Declares overridable creation hooks and lazy initialization methods used by runtime.
- **Risks / study notes:** Explicit member destruction-order warning (`mDisplay` must outlive some integrations) is a key maintenance constraint.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandnativeinterface.cpp`
- **Purpose:** Exposes native Wayland/EGL/Vulkan/input resources through Qt native-interface APIs.
- **Important symbols/config:** `nativeResourceForIntegration/Window/Screen/Context`, direct typed accessors (`display()`, `seat()`, `keyboard()`, etc.), `setWindowMargins` callback.
- **Dependencies:** `QWaylandIntegration`, `QWaylandDisplay`, `QWaylandWindow`, shell integration, client buffer integration.
- **Integration role:** Interop bridge for apps/libraries needing raw handles (`wl_display`, `wl_surface`, `wl_seat`, EGL resources, `VkSurfaceKHR*`).
- **Risks / study notes:** Some resource branches assume default input device exists; pointer-return semantics include encoded integer (`serial`) and pointer-to-handle (`vksurface`) that callers must interpret correctly.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandnativeinterface_p.h`
- **Purpose:** Private declaration of `QWaylandNativeInterface`.
- **Important symbols/config:** Implements `QPlatformNativeInterface` and `QNativeInterface::QWaylandApplication`; window property APIs/signals.
- **Dependencies:** QPA native interface and Qt Wayland globals.
- **Integration role:** Type contract for native-handle lookup and Wayland application native interface.
- **Risks / study notes:** `m_windowProperties` member exists but runtime paths mostly delegate to `QWaylandWindow` properties; check for dead-state drift in future refactors.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandplatformservices.cpp`
- **Purpose:** Wayland-backed platform services for URL/document opening, portal identifier, and DBus appmenu registration.
- **Important symbols/config:** `QWaylandPlatformServices`, `registerDBusMenuForWindow`, `portalWindowIdentifier` (`"wayland:" + externWindowHandle`).
- **Dependencies:** `QWaylandDisplay`, window manager integration, shell surface, `QWaylandAppMenu`.
- **Integration role:** Prefers compositor/window-manager protocol services, falls back to `QDesktopUnixServices`.
- **Risks / study notes:** Appmenu lifecycle tied to `wlSurfaceCreated/Destroyed` signals; robustness depends on window handle/surface availability timing.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandplatformservices_p.h`
- **Purpose:** Private declaration for Wayland platform services class.
- **Important symbols/config:** Overrides `openUrl/openDocument/portalWindowIdentifier/registerDBusMenuForWindow/unregisterDBusMenuForWindow`; stores `QMap<QWindow*, QWaylandAppMenu*>`.
- **Dependencies:** `QDesktopUnixServices`, Qt window-manager Wayland protocol wrappers.
- **Integration role:** Declares service surface consumed by `QWaylandIntegration`.
- **Risks / study notes:** Manual map ownership (`qDeleteAll` in dtor) requires careful unregister behavior.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandpointergestures.cpp`
- **Purpose:** Implements pointer gesture protocol objects (swipe/pinch) and dispatch to `QWaylandWindow`.
- **Important symbols/config:** `QWaylandPointerGestures`, `QWaylandPointerGestureSwipe`, `QWaylandPointerGesturePinch`; uses seat serial and pointer positions.
- **Dependencies:** Wayland unstable pointer-gestures protocol, `QWaylandInputDevice`, `QWaylandSurface`.
- **Integration role:** Converts compositor gesture callbacks into Qt gesture event structs consumed by window handlers.
- **Risks / study notes:** `cancelled` mapping appears inverted (`cancelled ? GestureFinished : GestureCanceled`) in both swipe/pinch end handlers; pinch end debug label says “swipe” (likely copy/paste issue).

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandpointergestures_p.h`
- **Purpose:** Private declarations for pointer gesture manager and per-gesture protocol wrappers.
- **Important symbols/config:** Exposes `createPointerGestureSwipe/Pinch`, keeps gesture focus/finger count, tracks `mLastScale` for pinch delta conversion.
- **Dependencies:** Wayland unstable pointer-gestures header, Qt object/pointer helpers.
- **Integration role:** Structure used by input device to attach gesture channels.
- **Risks / study notes:** State fields are mutable across async callbacks; lifetime depends on seat/gesture manager teardown ordering.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandprimaryselectionv1.cpp`
- **Purpose:** Implements primary selection (middle-click selection clipboard) protocol v1 for Wayland client.
- **Important symbols/config:** Manager/device/offer/source classes; `setSelectionSource`; pipe write via `QWaylandPipeWriteHelper::safeWriteWithTimeout(..., 5s)`.
- **Dependencies:** `QWaylandDisplay`, `QWaylandInputDevice`, mime helpers, clipboard platform integration.
- **Integration role:** Synchronizes selection offers/sources with compositor and emits `QClipboard::Selection` change notifications.
- **Risks / study notes:** Pipe IO failure paths only warn; ownership transitions (`unique_ptr` reset on cancel/selection change) are central to avoiding stale offers.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandprimaryselectionv1_p.h`
- **Purpose:** Private declarations for primary selection manager/device/offer/source.
- **Important symbols/config:** `QT_REQUIRE_CONFIG(wayland_client_primary_selection)`; device constructor private with manager friend.
- **Dependencies:** Unstable primary-selection protocol and `QWaylandAbstractDataOffer` base.
- **Integration role:** Type API used by clipboard/seat paths to manage primary selection.
- **Risks / study notes:** Internal API only; careful with QObject/protocol dual inheritance and destruction order.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandscreen.cpp`
- **Purpose:** Implements Wayland output (`wl_output`) + xdg-output screen handling and propagates QScreen updates.
- **Important symbols/config:** `QWaylandScreen`, `QWaylandXdgOutputManagerV1`; required event bitmask logic; GNOME xdg geometry workaround.
- **Dependencies:** `QWaylandDisplay`, `QWindowSystemInterface`, xdg-output protocol.
- **Integration role:** Builds/updates platform screens (geometry, DPR/scale, refresh, orientation, name/model/manufacturer).
- **Risks / study notes:** Correct initialization depends on receiving required protocol events; compositor protocol violations are warned but tolerated; geometry scaling fallbacks can affect placement.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandscreen_p.h`
- **Purpose:** Private declarations for screen/output management classes.
- **Important symbols/config:** `QWaylandScreen` inherits `QPlatformScreen`, `wl_output`, `zxdg_output_v1`, `QNativeInterface::QWaylandScreen`; event enum flags.
- **Dependencies:** Wayland core and xdg-output wrappers; QPA screen interfaces.
- **Integration role:** Contract for output callback handling and screen property exposure.
- **Risks / study notes:** Mixed inheritance and lifecycle between two protocol objects (`wl_output` + `zxdg_output_v1`) requires careful destructor behavior.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandsessionmanager.cpp`
- **Purpose:** Wayland xdg-session-management v1 implementation of `QPlatformSessionManager`.
- **Important symbols/config:** `QWaylandSessionManager::startSession`, `QWaylandSession` callbacks (`created/restored/replaced`); guarded by `#ifndef QT_NO_SESSIONMANAGER`.
- **Dependencies:** `QWaylandDisplay` xdgSessionManager, Qt session manager internals (`QSessionManagerPrivate`, `QGuiApplicationPrivate`).
- **Integration role:** Starts/restores session identity and feeds session id updates into Qt session manager plumbing.
- **Risks / study notes:** Uses private Qt internals for singleton lookup; protocol supports more (e.g., crash handling) but not exposed yet.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandsessionmanager_p.h`
- **Purpose:** Private declarations for session manager/session protocol wrappers.
- **Important symbols/config:** `QWaylandSession` (protocol callbacks), `QWaylandSessionManager` (stores display + owned session).
- **Dependencies:** QPA session manager API, xdg-session-management protocol wrapper.
- **Integration role:** Defines types instantiated by integration when session manager is requested.
- **Risks / study notes:** Private API and conditional compilation mean feature presence varies by build config.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandshellsurface.cpp`
- **Purpose:** Base shell-surface behavior shared by concrete shell integrations.
- **Important symbols/config:** geometry/apply-configure helper forwarding to `QWaylandWindow`; activation handling; token APIs default/no-op.
- **Dependencies:** `QWaylandWindow`, `QWaylandInputDevice`, display activation hooks.
- **Integration role:** Common adapter layer between shell protocol implementations and window state updates.
- **Risks / study notes:** Defaults are intentionally minimal; subclasses must implement protocol-specific activation/menu/move/resize semantics correctly.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandshellsurface_p.h`
- **Purpose:** Private abstract-like interface for shell surface operations.
- **Important symbols/config:** Virtual operations for move/resize/flags/states/activation/icon/properties; helper methods for apply-configure paths.
- **Dependencies:** Qt window/platform types and Wayland surface pointer.
- **Integration role:** Extension point for `xdg-shell`, `wl-shell`, `ivi-shell`, etc.
- **Risks / study notes:** Broad virtual surface and default no-ops can hide missing subclass behavior; `getSerial()` dependence on input serial freshness is important.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandshm.cpp`
- **Purpose:** Wraps `wl_shm` and tracks compositor-advertised SHM pixel formats.
- **Important symbols/config:** `QWaylandShm::shm_format`, `formatSupported(...)`, format mapping via `QWaylandSharedMemoryFormatHelper`.
- **Dependencies:** Wayland SHM protocol, shared memory format helper.
- **Integration role:** Capability source for raster backing store/buffer creation.
- **Risks / study notes:** Correct format mapping is critical for visual correctness; destructor picks `release` vs `destroy` based on protocol version.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandshm_p.h`
- **Purpose:** Private declaration of `QWaylandShm`.
- **Important symbols/config:** static conversion helpers between `QImage::Format` and `wl_shm_format`; collected `m_formats`.
- **Dependencies:** QImage and Wayland protocol wrappers.
- **Integration role:** Interface used by backing store/buffer code.
- **Risks / study notes:** `m_formats` is simple list-based capability cache; no duplicate filtering shown (benign but linear lookup).

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandshmbackingstore.cpp`
- **Purpose:** Raster backing-store implementation on Wayland SHM with buffer pooling, dirty tracking, scrolling, decorations, and commit flow.
- **Important symbols/config:** `QWaylandShmBuffer`, `QWaylandShmBackingStore`; memfd/tempfile allocation; stride/page alignment; `MAX_BUFFERS=5`, age-based pruning.
- **Dependencies:** `QWaylandWindow/Display/Screen`, Wayland event queues, shm pool/buffer APIs, Qt painting.
- **Integration role:** Core path for non-GL raster windows (`QBackingStore`) and compose-and-flush image extraction.
- **Risks / study notes:** Complex state machine (front/back/busy/dirty); reconnection path recreates event queue/buffers; blocking dispatch failure calls `_exit(-1)` (hard process termination); fractional DPR disables scroll optimization.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandshmbackingstore_p.h`
- **Purpose:** Private declarations for SHM buffer and SHM backing store classes.
- **Important symbols/config:** buffer age/dirty-region APIs, margin-aware image view, backing-store overrides (`beginPaint/flush/scroll/toImage`).
- **Dependencies:** `QWaylandBuffer`, QPA backing store/window interfaces.
- **Integration role:** Type contract used by integration window/backing-store creation.
- **Risks / study notes:** Raw pointer containers (`QList<QWaylandShmBuffer*>`) require strict ownership discipline.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandshmwindow.cpp`
- **Purpose:** SHM-specific `QWaylandWindow` subclass.
- **Important symbols/config:** sets RGB channel sizes and alpha handling from requested format; `windowType()` returns `Shm`; alpha adjustment when client-side decoration toggles.
- **Dependencies:** `QWaylandWindow` base behavior.
- **Integration role:** Platform window used for raster/non-Vulkan/non-GL fallback paths.
- **Risks / study notes:** Surface format alpha behavior depends on decoration state and requested format; must stay consistent with backing-store format choice.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandshmwindow_p.h`
- **Purpose:** Private declaration for SHM window subclass.
- **Important symbols/config:** Overrides `windowType()` and `createDecoration()`.
- **Dependencies:** `qwaylandwindow_p.h`.
- **Integration role:** Declares SHM window type used by integration factory.
- **Risks / study notes:** Minimal class; behavior mostly inherited.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandsubsurface.cpp`
- **Purpose:** Wrapper around `wl_subsurface` with explicit sync/desync state tracking.
- **Important symbols/config:** `setSync/setDeSync`, hidden `set_sync/set_desync`, `m_synchronized`, mutex guarding sync calls.
- **Dependencies:** `QWaylandWindow` parent/child relation.
- **Integration role:** Manages subsurface synchronization mode and parent child list bookkeeping.
- **Risks / study notes:** Manual parent `mChildren` mutation and destruction ordering are key; sync state mirrored in client-side boolean.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandsubsurface_p.h`
- **Purpose:** Private declaration for subsurface wrapper.
- **Important symbols/config:** exposes window/parent accessors, sync mutex, and sync-state query.
- **Dependencies:** Wayland `wl_subsurface` wrapper and Qt mutex.
- **Integration role:** API for subsurface users in window/shell code.
- **Risks / study notes:** Intentionally hides base protocol methods to enforce state tracking.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandsurface.cpp`
- **Purpose:** Client `wl_surface` wrapper tracking entered outputs and compositor scale/transform preferences.
- **Important symbols/config:** `surface_enter/leave`, `surface_preferred_buffer_scale/transform`, `oldestEnteredScreen`.
- **Dependencies:** `QWaylandDisplay`, `QWaylandScreen`, app screen add/remove signals.
- **Integration role:** Provides per-surface output context used for scaling and screen association.
- **Risks / study notes:** Handles compositor protocol anomalies (duplicate enter/leave) with warnings; screen list may include not-yet-fully-initialized outputs.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandsurface_p.h`
- **Purpose:** Private declaration of `QWaylandSurface`.
- **Important symbols/config:** signals `screensChanged`, `preferredBufferScaleChanged`, `preferredBufferTransformChanged`; optional preferred scale/transform.
- **Dependencies:** Wayland surface wrapper + Qt screen types.
- **Integration role:** Shared surface state carrier for `QWaylandWindow` and input focus mapping.
- **Risks / study notes:** `m_window` friendship indicates tight coupling with `QWaylandWindow` internals.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtabletv2.cpp`
- **Purpose:** Implements Wayland tablet-unstable-v2 stack (manager, seat, tablet, tool, pad) and maps events to Qt pointing/tablet events.
- **Important symbols/config:** `QWaylandTabletSeatV2`, `QWaylandTabletToolV2::State`, cursor-theme logic (under `QT_CONFIG(cursor)`), capability mapping to `QInputDevice::Capability`.
- **Dependencies:** input device/display/surface/window/cursor infrastructure, `QWindowSystemInterface` tablet event APIs.
- **Integration role:** Adds stylus/pad support into the same seat/serial/focus pipeline used by mouse/touch.
- **Risks / study notes:** Frame-based state application is subtle; mapping of tool buttons/types/capabilities may be incomplete for protocol edge cases; multi-tablet seat association is TODO in code comments.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtabletv2_p.h`
- **Purpose:** Private declarations for tablet v2 classes.
- **Important symbols/config:** protocol callback overrides for tablet/tool/pad; pending/applied `State` with custom equality; cursor helper methods.
- **Dependencies:** Wayland tablet unstable v2 protocol, Qt input device classes.
- **Integration role:** Type contracts consumed by seat/input-device integration.
- **Risks / study notes:** Mixed QObject + protocol + `QPointingDevice` inheritance needs careful destruction and signal ordering.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtextinputinterface.cpp`
- **Purpose:** Empty translation unit for the abstract text-input interface.
- **Important symbols/config:** No runtime logic.
- **Dependencies:** Header-only interface implementation.
- **Integration role:** Build artifact anchor for interface module.
- **Risks / study notes:** None beyond keeping ABI/ODR stable for the interface definition.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtextinputinterface_p.h`
- **Purpose:** Defines abstract IM protocol adapter API used by text-input v1/v2/v3 implementations.
- **Important symbols/config:** pure virtuals: `reset/commit/enableSurface/disableSurface/updateState/...`; `TextInputState` enum with v2-compatible values.
- **Dependencies:** Qt locale/rect/query types, Wayland surface pointer.
- **Integration role:** Unifies multiple unstable text-input protocol versions behind one interface used by input context/device code.
- **Risks / study notes:** Version-neutral enum compatibility is explicitly documented; mismatches here affect all IM backends.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtextinputv1.cpp`
- **Purpose:** Implements `zwp_text_input_v1` backend for `QWaylandTextInputInterface`.
- **Important symbols/config:** supported query mask, `QWaylandInputMethodEventBuilder`, reset callback sync guard (`m_resetCallback`), modifiers map conversion.
- **Dependencies:** focus object/window query events, high-DPI cursor rect mapping, xkbcommon optional key conversion.
- **Integration role:** Legacy text-input path providing preedit/commit/delete/keysym handling and state sync to compositor.
- **Risks / study notes:** Surrounding text truncation logic is byte-size sensitive; discard-on-reset-confirmation paths can drop IM events by design; keyboard modifier mapping relies on compositor-provided map names.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtextinputv1_p.h`
- **Purpose:** Private declaration for text-input v1 adapter.
- **Important symbols/config:** inline `show/hide/enable/disable` wrappers; stores seat/surface/serial/preedit/locale/input-direction state.
- **Dependencies:** unstable v1 protocol wrapper, input-method event builder.
- **Integration role:** Contract used by input context selection and runtime dispatch.
- **Risks / study notes:** V1 uses explicit seat activation/deactivation; correctness depends on seat assignment (`setSeat`).

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtextinputv2.cpp`
- **Purpose:** Implements `zwp_text_input_v2` backend with reset-synchronization callback and full/change update modes.
- **Important symbols/config:** `update_state(...)`, `m_resetCallback` via `wl_display_sync`, supported query mask, modifiers map conversion.
- **Dependencies:** `QWaylandDisplay`, focus object/window handling, high-DPI and event builder, optional xkbcommon.
- **Integration role:** Mid-generation IM backend selected when v2 manager is present.
- **Risks / study notes:** Similar truncation and reset-guard semantics as v1; async callback sequencing is central to avoiding stale compositor/client state.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtextinputv2_p.h`
- **Purpose:** Private declaration for text-input v2 adapter.
- **Important symbols/config:** explicit surface `enable/disable`, panel visibility/keyboard rect cache, serial/surface state.
- **Dependencies:** unstable v2 protocol wrapper and event builder.
- **Integration role:** API surface consumed by input context and integration.
- **Risks / study notes:** No seat member in v2 path (surface-oriented enable/disable); callback-driven reset handling must match compositor behavior.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtextinputv3.cpp`
- **Purpose:** Implements `zwp_text_input_v3` backend with preedit style hints, surrounding-text sync, and done/serial transaction handling.
- **Important symbols/config:** `supportedQueries3`, `m_pendingPreeditString/m_currentPreeditString`, `m_pendingDeleteBefore/After`, reselection workaround (`m_condReselection`), optional `set_available_actions`.
- **Dependencies:** focus object/window, input query/event APIs, high-DPI mapping, event builder index conversion.
- **Integration role:** Newer text-input path where enter/leave implicitly enable/disable, translating v3 callbacks to Qt IM events.
- **Risks / study notes:** Complex done-event logic and byte/UTF index conversions are high-risk; explicit workaround for double-click reselection indicates known protocol/application edge cases.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandtextinputv3_p.h`
- **Purpose:** Private declaration for text-input v3 adapter.
- **Important symbols/config:** `StyleHint`, `PreeditInfo`, pending/current preedit caches, content hints/purpose, serial tracking.
- **Dependencies:** unstable v3 protocol wrapper and abstract text-input interface.
- **Integration role:** Defines stateful model used by v3 runtime implementation.
- **Risks / study notes:** Several fields track both Qt-string and Wayland-byte indexes; consistency across conversions is crucial.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandviewport.cpp`
- **Purpose:** Thin wrapper for `wp_viewport` source/destination setters.
- **Important symbols/config:** `setSource(QRectF)` converts to `wl_fixed`; `setDestination(QSize)` forwards integer size.
- **Dependencies:** Wayland viewporter protocol wrapper.
- **Integration role:** Utility for surface cropping/scaling operations where viewporter is used.
- **Risks / study notes:** Minimal logic; numerical conversion precision follows `wl_fixed` semantics.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandviewport_p.h`
- **Purpose:** Private declaration of viewport wrapper.
- **Important symbols/config:** `QWaylandViewport` class with source/destination methods.
- **Dependencies:** viewporter protocol header and Qt geometry types.
- **Integration role:** Declares helper used by higher-level surface/window code.
- **Risks / study notes:** None significant; simple RAII + forwarding wrapper.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandvulkaninstance.cpp`
- **Purpose:** Wayland Vulkan platform instance integration (surface creation, present support checks, frame lifecycle hooks).
- **Important symbols/config:** requires `VK_KHR_wayland_surface`; resolves `vkGetPhysicalDeviceWaylandPresentationSupportKHR` and `vkCreateWaylandSurfaceKHR`; `QT_WAYLAND_FRAME_CALLBACK_TIMEOUT`.
- **Dependencies:** `QBasicPlatformVulkanInstance` base, `QWaylandWindow`, `QWaylandDisplay`, Vulkan WSI functions.
- **Integration role:** Connects Qt Vulkan windows to Wayland `wl_display/wl_surface` and coordinates frame sync with Wayland callbacks.
- **Risks / study notes:** Missing function pointers degrade functionality; present/surface checks depend on valid platform window; timeout/env tuning affects responsiveness.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandvulkaninstance_p.h`
- **Purpose:** Private declaration for Wayland Vulkan instance helper.
- **Important symbols/config:** enforces `VK_USE_PLATFORM_WAYLAND_KHR`; overrides instance/present/frame hooks; stores function pointers and frame timeout.
- **Dependencies:** Qt Vulkan private base and Vulkan headers.
- **Integration role:** Type contract used by `QWaylandIntegration` and Vulkan window class.
- **Risks / study notes:** Compile-time guard against including Vulkan without Wayland WSI is important for build correctness.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandvulkanwindow.cpp`
- **Purpose:** Wayland Vulkan window subclass managing `VkSurfaceKHR` lifetime.
- **Important symbols/config:** `vkSurface()` lazy-creates via `QWaylandVulkanInstance`; `invalidateSurface()` destroys surface before base invalidation.
- **Dependencies:** `QWaylandWindow`, `QVulkanInstance`, `QWaylandVulkanInstance`.
- **Integration role:** Platform window specialization for `QSurface::VulkanSurface`.
- **Risks / study notes:** Requires caller to set `QWindow::setVulkanInstance()` first; teardown order must avoid leaking/double-destroying Vulkan surface.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandvulkanwindow_p.h`
- **Purpose:** Private declaration for Vulkan window subclass.
- **Important symbols/config:** overrides `windowType`, `invalidateSurface`; stores `VkSurfaceKHR m_surface`.
- **Dependencies:** Wayland window and Vulkan instance private headers.
- **Integration role:** Declares concrete Vulkan platform-window type returned by integration.
- **Risks / study notes:** Simple class, but correctness depends on owning handle lifecycle aligned with `QVulkanInstance` handle validity.


# Research: sources/desktop/qtbase/src/plugins/platforms/ohos/qohosinputmethodeventhandler.cpp

Source group: `group-014587-aa1adf3a95bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/CMakeLists.txt`
- **Purpose:** Builds the OHOS QPA platform plugin (`qohos`) for QtBase.
- **Important symbols/configuration:** `qt_internal_add_plugin(QOhosPlatformIntegrationPlugin)`, `PLUGIN_TYPE platforms`, `DEFAULT_IF "ohos" IN_LIST QT_QPA_PLATFORMS`, `EXCEPTIONS`, large source set spanning windowing/input/render/JS bridge.
- **Dependencies:** Qt Core/Gui/OpenGL (+ private APIs), `EGL::EGL`, `Fontconfig`, Node addon (`NodeAddonApi`, `ace_napi.z`, `ace_ndk.z`), OHOS native subsystems (`native_window*`, `pasteboard`, `pixelmap`, `udmf`, `ohinputmethod`, etc.).
- **Integration role:** Central assembly point connecting Qt QPA abstractions to OHOS ArkUI/native APIs.
- **Risks/study notes:** Heavy use of private Qt APIs and many external OHOS libs means high ABI fragility; Vulkan path is conditional via `QT_FEATURE_vulkan` and `VK_USE_PLATFORM_OHOS=1`.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/ohos.json`
- **Purpose:** Plugin metadata key registration.
- **Important symbols/configuration:** `"Keys": ["ohos"]`.
- **Dependencies:** Qt plugin loader metadata contract.
- **Integration role:** Enables runtime selection via platform name (`-platform ohos` / QPA resolution).
- **Risks/study notes:** Minimal file; key mismatch would break plugin discovery.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosapplicationstatetracker.cpp`
- **Purpose:** Custom `QWindowSystemEventHandler` that derives application state from window/view visibility/activity on OHOS.
- **Important symbols/configuration:** `ApplicationStateTracker`, sets `m_trackedViews/m_visibleViews/m_activeViews`, intercepts `WindowStateChanged`, `Expose`, `ApplicationStateChanged`; suppresses forwarding of raw `ApplicationStateChanged`.
- **Dependencies:** `QWindowSystemInterfacePrivate` event types, `QGuiApplicationPrivate`, `QOhosPlatformWindow`, `QOhosView`.
- **Integration role:** Stabilizes app state transitions by computing final state after event queue drains (`tryUpdateApplicationState`).
- **Risks/study notes:** Pointer tracking relies on `destroyed` cleanup; ordering assumptions around pending window-system events are critical.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosapplicationstatetracker.h`
- **Purpose:** Declares factory for the tracker.
- **Important symbols/configuration:** `makeApplicationStateTracker() -> std::shared_ptr<QWindowSystemEventHandler>`.
- **Dependencies:** `qwindowsysteminterface_p.h` private API.
- **Integration role:** Injection point for event handling pipeline.
- **Risks/study notes:** Private-header coupling to Qt internals.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosapppermissions.cpp`
- **Purpose:** Async permission checking/request wrappers over OHOS JS APIs.
- **Important symbols/configuration:** `checkAppPermissionGrantedWithConsumer`, `requestAppPermissionFromUser`, `requestAppPermissionsFromUserWithResult`, `requestAppPermissionsOnSetting`; JS calls to `@ohos.abilityAccessCtrl` and `@ohos.bundle.bundleManager`.
- **Dependencies:** `QtOhos::JsState`, `QNapi::Promise`, `QAbilityPeer`, logging helpers.
- **Integration role:** Shared permission utility used by other services (e.g., clipboard read).
- **Risks/study notes:** Result array shape assumptions are strict; partial/mismatched results degrade to default false. Error handling is log + deny.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosapppermissions_p.h`
- **Purpose:** Private API declarations for OHOS permission helper functions.
- **Important symbols/configuration:** `AppPermissionResult` alias to `QOhosPermissionsHelper::PermissionRequestResult`; overloads with/without explicit `QAbilityPeer`.
- **Dependencies:** Qt private OHOS helpers and plugin core types.
- **Integration role:** Cross-module permission contract inside plugin.
- **Risks/study notes:** Marked unstable internal header.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosbigdataeventlogging.cpp`
- **Purpose:** Builder + sender for OHOS HiAppEvent telemetry events.
- **Important symbols/configuration:** domain `"qtapplication"`, auto `eventTime` param formatting with milliseconds + timezone; `BigEventLoggingEventImpl::trySend()` uses `OH_HiAppEvent_Write`.
- **Dependencies:** `hiappevent` C API via `QArkUi` wrappers, chrono/time formatting, OHOS logging utilities.
- **Integration role:** Provides typed event construction pipeline for analytics/big-data reporting.
- **Risks/study notes:** `std::localtime` is not thread-safe; timestamp formatting buffer expansion has abort-on-overflow guard.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosbigdataeventlogging.h`
- **Purpose:** Public interface for event object and builder abstractions.
- **Important symbols/configuration:** abstract `BigEventLoggingEvent`, `BigEventLoggingEventBuilder`, factory `makeBigEventLoggingEventBuilder`.
- **Dependencies:** `hiappevent/hiappevent.h`, chrono, std types.
- **Integration role:** Decouples event production sites from concrete OHOS API calls.
- **Risks/study notes:** Runtime failure surfaces as `trySend()` bool only.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosclipboardobject.cpp`
- **Purpose:** OHOS pasteboard adapter with data conversion and change notifications.
- **Important symbols/configuration:** `QOhosClipboardObject`, observer subscription for local/remote changes, source attribution (`OurProcess` vs `OtherProcess`) via UDMF marker, lazy fetch factories for `QMimeData`.
- **Dependencies:** OHOS pasteboard/UDMF/image APIs, `QOhosAppPermissions`, JS thread bridge (`runInJsThreadAndWait`, `invokeInJsThread`), conversion helpers.
- **Integration role:** Core backend for Qt clipboard plugin behavior on OHOS.
- **Risks/study notes:** Clipboard read hard-fails to empty data if `READ_PASTEBOARD` missing; multithreaded Qt/JS coordination and lifetime-captured lambdas are complexity hotspots.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosclipboardobject.h`
- **Purpose:** Clipboard object interface and data-source metadata.
- **Important symbols/configuration:** `PasteboardDataSource`, `PasteboardData{dataSource,lazyFetchingData}`, `makeInstance`, `getPasteboardDataWithLazyFetch`, `setMimeDataSync`.
- **Dependencies:** Qt mime types, OHOS pasteboard type, plugin core.
- **Integration role:** Encapsulates pasteboard operations for higher-level platform clipboard code.
- **Risks/study notes:** Class requires JS-thread-backed initialization path.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoscloseeventcontext.cpp`
- **Purpose:** Scaffolding for close-event context propagation.
- **Important symbols/configuration:** thread-local `eventContextDataStack`, context-run wrappers with RAII pop via `qScopeGuard`.
- **Dependencies:** Qt event/core utilities.
- **Integration role:** Intended to annotate close root cause/resolution around execution scopes.
- **Risks/study notes:** Current `getCloseRootCauseForEventOrDefault` and `notifyCloseResolutionFromEventIfValid` are stubs, so context is not yet consumed.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoscloseeventcontext_p.h`
- **Purpose:** Private declaration of close-event contextual API.
- **Important symbols/configuration:** enums `CloseRootCause` and `CloseResolution`; scope helpers + query/notify methods.
- **Dependencies:** Qt core event types, private OHOS common helpers.
- **Integration role:** Contract for close-flow instrumentation.
- **Risks/study notes:** API suggests richer behavior than current implementation provides.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosdeadlockprotector.cpp`
- **Purpose:** Defines static lock flag storage for deadlock guard.
- **Important symbols/configuration:** `QAtomicInt QOhosDeadlockProtector::s_blocked(0)`.
- **Dependencies:** Qt atomics.
- **Integration role:** Shared mutex-like single-entry guard used in event dispatcher.
- **Risks/study notes:** Very small but correctness-critical for stop/start synchronization.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosdeadlockprotector.h`
- **Purpose:** RAII guard preventing re-entrant blocking sections.
- **Important symbols/configuration:** `acquire()` uses `testAndSetAcquire(0,1)`; destructor resets if acquired.
- **Dependencies:** `QAtomicInt`.
- **Integration role:** Prevents deadlock in event-loop stopping path.
- **Risks/study notes:** Process-wide single bit; misuse could serialize unrelated flows.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosdeviceinfo.cpp`
- **Purpose:** Device-info cache and helpers for form-factor/support checks.
- **Important symbols/configuration:** global `s_deviceInfo`, `init/getProperty`, mapping of `deviceType` string to `RecognizedDeviceType`, support policy excludes `phone`.
- **Dependencies:** Qt containers/variant/logging.
- **Integration role:** Capability gating used by display/window logic and feature switches.
- **Risks/study notes:** Global mutable map needs proper initialization ordering; unsupported/missing fields only warn at runtime.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosdeviceinfo_p.h`
- **Purpose:** Private declarations for device property keys and helper APIs.
- **Important symbols/configuration:** large `Type` enum for OS/hardware metadata; `RecognizedDeviceType`.
- **Dependencies:** Qt map/variant + OHOS plugin core.
- **Integration role:** Shared type-safe property namespace across plugin components.
- **Risks/study notes:** Enum-property schema must stay consistent with provider side.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosdisplayinfo.cpp`
- **Purpose:** Converts OHOS JS display object into strongly typed `QOhosDisplayInfo`.
- **Important symbols/configuration:** `makeFromOhosDisplayObject`, SDK gate for `sourceMode` (>=19), forced empty top-left offset, density recomputation from `densityDPI/160`.
- **Dependencies:** `QtOhos::JsState`, `QNapi`, `QOhosDeviceInfo`.
- **Integration role:** Input to screen geometry/scaling/orientation handling.
- **Risks/study notes:** `forceEmptyTopLevelOffsetPixels=true` disables multi-display offset usage; physical size depends on reported DPI quality.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosdisplayinfo.h`
- **Purpose:** Display info data model plus OHOS enum mapping metadata.
- **Important symbols/configuration:** `JsDisplayOrientation`, `DisplaySourceMode`, typed display id, helpers `displayGeometryPixels()`/`physicalSize()`, `OhosEnumMeta` specializations.
- **Dependencies:** Qt geometry/screen types, `qnapi_p.h`, plugin core utilities.
- **Integration role:** Bridge type between JS display API and Qt screen backend.
- **Risks/study notes:** Meta-enum names must match OHOS JS constants exactly.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoseglplatformcontext.cpp`
- **Purpose:** OHOS EGL context subclass integrating swap/presentation hooks.
- **Important symbols/configuration:** overrides `swapBuffers` (then `handleSurfaceContentsUpdated`) and `eglSurfaceForPlatformSurface`.
- **Dependencies:** `QEGLPlatformContext`, `QOhosFloatingWindow`, `QOhosSurface`.
- **Integration role:** OpenGL rendering path for window surfaces in OHOS QPA.
- **Risks/study notes:** Uses `static_cast<QOhosFloatingWindow*>` without runtime check; non-floating surface types would be unsafe.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoseglplatformcontext.h`
- **Purpose:** Declares final EGL platform context specialization.
- **Important symbols/configuration:** `CreateInfo` struct defaults, constructor, private `eglSurfaceForPlatformSurface`.
- **Dependencies:** Qt EGL private context API.
- **Integration role:** Factory/typing boundary for OpenGL context creation.
- **Risks/study notes:** Inherits private Qt API surface contract.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosenums.h`
- **Purpose:** Centralized OHOS enum declarations and `OhosEnumMeta` mappings.
- **Important symbols/configuration:** Namespaced enums for notification/content, ability launch/window/process modes, color mode, support window mode, animation type.
- **Dependencies:** `std::array`, OHOS SDK headers, generic `OhosEnumMeta`.
- **Integration role:** Compile-time mapping for JS enum conversion helpers across plugin.
- **Risks/study notes:** Any OHOS enum rename/addition requires synchronized updates here to avoid conversion failure.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoseventdispatcher.cpp`
- **Purpose:** Custom Unix event dispatcher with suspend/stop orchestration.
- **Important symbols/configuration:** `start/stop/goingToStop`, `m_stopRequest` states (`Running/StopRequest/Stopping`), `QOhosEventDispatcherStopper` global registry.
- **Dependencies:** `QUnixEventDispatcherQPA`, atomics, semaphore, `QOhosDeadlockProtector`, `QtOhos::blockEventLoopsWhenSuspended`.
- **Integration role:** Controls event-loop behavior during app suspend/stop transitions on OHOS.
- **Risks/study notes:** State-machine mismatch logs warnings; incorrect start/stop sequencing can stall processing.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoseventdispatcher.h`
- **Purpose:** Declarations for dispatcher and global stopper singleton.
- **Important symbols/configuration:** atomic stop flags, semaphore, stopper methods `startAll/stopAll/goingToStop`.
- **Dependencies:** Qt core sync + Unix dispatcher private API.
- **Integration role:** Cross-thread control surface for all OHOS dispatchers.
- **Risks/study notes:** Shared mutable dispatcher list guarded by mutex; lifecycle ordering is important.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosfloatingwindow.cpp`
- **Purpose:** Main platform window implementation for standard OHOS windows.
- **Important symbols/configuration:** view creation (`QOhosView::createForWindow`), extensive signal wiring for window events/status/visibility/avoid-area/rect/surface/display id, geometry reconciliation (`updateWindowGeometryFromView/Surface`), focus/cursor hacks, popup focus hijack paths.
- **Dependencies:** `QOhosPlatformWindow`, `QOhosView`, `QOhosWindowProxy`, runtime mode/device helpers, `QWindowSystemInterface`, `QGuiApplicationPrivate`.
- **Integration role:** Core bridge between OHOS window manager semantics and Qt `QWindow` state/exposure/geometry/focus.
- **Risks/study notes:** Many platform-specific hacks/workarounds indicate unstable upstream behavior; geometry logic branches on mode/status and is high regression risk.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosfloatingwindow.h`
- **Purpose:** Declares floating-window subclass API and internal state caches.
- **Important symbols/configuration:** overrides for geometry/visibility/id/z-order/mask/move/activation, handlers for window/view callbacks, cached last event/status/rect/surface size/avoid areas.
- **Dependencies:** platform window/screen/view/surface types.
- **Integration role:** Stateful controller for one Qt top-level/child floating window.
- **Risks/study notes:** Cached optional state can desynchronize if callback ordering changes.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosforeignwindow.cpp`
- **Purpose:** Wraps externally provided ArkUI nodes as Qt foreign windows.
- **Important symbols/configuration:** takes `WindowIdStruct` from `WId`, constructs/owns stack/content nodes, scales geometry with `QHighDpi`, supports reparenting to non-foreign parent views.
- **Dependencies:** ArkUI node APIs, `QEmbeddedWindowNode`, `QOhosPlatformWindow`, `QOhosView`, JS-thread execution helpers.
- **Integration role:** Enables embedding native/foreign OHOS UI content into Qt window hierarchy.
- **Risks/study notes:** Invalid `WId` triggers fatal abort; ownership transfer of external nodes is delicate.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosforeignwindow.h`
- **Purpose:** Interface for foreign window platform backend.
- **Important symbols/configuration:** overrides `isForeignWindow`, geometry/visibility/parenting/id/frameMargins; exposes `embeddedWindowNodeInJsThread()`.
- **Dependencies:** platform window and ArkUI wrappers.
- **Integration role:** Specialized `QPlatformWindow` for non-Qt-rendered content.
- **Risks/study notes:** JS-thread-only node access must be respected by callers.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosimageformat.cpp`
- **Purpose:** Maps `QImage::Format` to OHOS `PIXEL_FORMAT`.
- **Important symbols/configuration:** `tryMapQtPixelFormatToOhosPixelFormat`, little-endian `static_assert`, explicit mappings (RGBA8888, RGB888, Alpha8, ARGB32->BGRA, etc.).
- **Dependencies:** Qt image formats, OHOS pixelmap native enum.
- **Integration role:** Shared conversion for clipboard/render/image interop.
- **Risks/study notes:** Unsupported formats return empty optional; behavior depends on endianness assumption.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosimageformat.h`
- **Purpose:** Declares pixel-format conversion helper.
- **Important symbols/configuration:** returns `QOhosOptional<::PIXEL_FORMAT>`.
- **Dependencies:** Qt image + OHOS pixelmap headers.
- **Integration role:** Reused by components needing image format negotiation.
- **Risks/study notes:** Callers must handle empty mapping.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosinputcontext.cpp`
- **Purpose:** Implements Qt input context backed by OHOS input method controller.
- **Important symbols/configuration:** IM attach/detach state machine, hint/enter-key mapping functions, cursor rect syncing, focus event filter, text commit/preedit handling, keyboard reason tracking (mouse/touch/other), autocorrection `changeSelection`.
- **Dependencies:** `QPlatformInputContext`, `QOhosInputMethodProxy`, `QGuiApplication`/`QInputMethod`, high-DPI mapping, JS-thread invocations.
- **Integration role:** Core IME integration path from Qt focus objects to OHOS soft keyboard and callbacks.
- **Risks/study notes:** Async attach/detach races are managed but complex; frequent null-focus/proxy guards suggest fragile lifecycle timing.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosinputcontext.h`
- **Purpose:** Input context class definition and OHOS enum metadata mappings.
- **Important symbols/configuration:** enums `RequestKeyboardReason/TextInputType/EnterKeyType/Direction`, IM state fields, proxy/focus tracking, query helpers.
- **Dependencies:** Qt QPA input context interfaces + plugin types.
- **Integration role:** Defines the contract consumed by event handlers and platform integration.
- **Risks/study notes:** Mixed Qt/OHOS enum conversions rely on consistent mapping tables.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosinputmethodeventhandler.cpp`
- **Purpose:** Normalizes OHOS touch/mouse/key/gesture/wheel/non-client events into Qt window-system events.
- **Important symbols/configuration:** touch device creation/registration, mouse/keyboard grab handling, auto-repeat count map, dedup batching of move/update events, last touched window tracking with sequence numbers, hacks to reset stuck button states on window destruction.
- **Dependencies:** `QWindowSystemInterface`, `QOhosInputContext`, `QOhosPlatformScreen`, `QOhosWindowProxy`, high-DPI helpers.
- **Integration role:** Main input event translation layer feeding Qt event pipeline.
- **Risks/study notes:** Many edge-case workarounds imply platform event irregularities; ordering and grab translation logic are high-value test targets.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosinputmethodeventhandler.h`
- **Purpose:** Declares input event handler and OHOS event structs.
- **Important symbols/configuration:** `QOhosTouchEventTouchPointData`, `QOhosWheelEvent`, `QOhosMouseEvent`, APIs for native and non-client event streams plus grab controls.
- **Dependencies:** OHOS XComponent API, Qt input/window system interfaces.
- **Integration role:** Shared event ingress API for view/window proxy subsystems.
- **Risks/study notes:** Uses raw `QWindow*` in maps; lifetime cleanup depends on registered destroy handlers.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosinputmethodproxy.cpp`
- **Purpose:** Low-level wrapper around OHOS IMC C API (`TextEditorProxy`/`InputMethodProxy`) with callback registration.
- **Important symbols/configuration:** attach via `OH_InputMethodController_Attach`, callback adapters dispatching to Qt thread, `notifyConfigurationChange`, `notifyCursorUpdate`, `showTextInput`.
- **Dependencies:** OHOS inputmethod C API, ArkUI call wrappers, QString UTF conversion internals, Qt thread bridge helpers.
- **Integration role:** Transport layer used by `QOhosInputContext` for IME attach/control and callback delivery.
- **Risks/study notes:** Static callback map keyed by proxy pointer requires strict unregistering; UTF conversion function has an apparent typo (`ut8Str` vs `utf8Str`) in C++20 path.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosinputmethodproxy.h`
- **Purpose:** Declares IM proxy API and callback interface.
- **Important symbols/configuration:** nested `ClientCallbacks`, `hasAttachedSuccessfully`, show/config/cursor methods, `JsScopeData` storing native proxy handles.
- **Dependencies:** OHOS IMC C API, Qt geometry/core.
- **Integration role:** Abstraction boundary between high-level input context and native IM controller.
- **Risks/study notes:** No explicit detach API; cleanup is lifetime-driven via shared pointer destructors.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosinternalwindowid.cpp`
- **Purpose:** Internal typed window ID generator/converter.
- **Important symbols/configuration:** atomic generator starting at `MainWindowId=2`, `invalidWindowId=1`, napi conversion, formatted string `WIID_*`.
- **Dependencies:** Qt atomics/string, `QNapi`.
- **Integration role:** Stable internal IDs for JS/native/Qt window correlation.
- **Risks/study notes:** ID space is int-based and monotonic; no wrap handling shown.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosinternalwindowid_p.h`
- **Purpose:** Private declaration of `InternalWindowId` value type.
- **Important symbols/configuration:** comparison ops, validity checks, napi/string serialization.
- **Dependencies:** Qt core + N-API wrappers.
- **Integration role:** Type-safety layer replacing raw ints in internal APIs.
- **Risks/study notes:** Internal-only constants (`1` invalid, `2` main) are protocol assumptions.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosjsenv_p.h`
- **Purpose:** Generic conversion framework between Qt JSON types and N-API values.
- **Important symbols/configuration:** template `QOhosJsEnv::QNapiValue<T>` with specializations for `QJsonValue/QJsonArray/QJsonObject/QList<QJsonValue>`, helpers `toNapiValue`/`fromNapiValue`.
- **Dependencies:** `QNapi`, N-API C++ wrappers, Qt JSON containers.
- **Integration role:** Shared glue for JS interop across OHOS plugin code.
- **Risks/study notes:** Unsupported/invalid types resolve to `Napi::Nothing` and default-constructed returns; silent fallback behavior can hide conversion errors if not checked.


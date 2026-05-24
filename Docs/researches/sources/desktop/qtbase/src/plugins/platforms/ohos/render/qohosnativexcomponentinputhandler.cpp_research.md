# Research: sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativexcomponentinputhandler.cpp

Source group: `group-014593-faf4f5452a6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qnativenode.cpp`
- **Purpose:** Implements `QNativeNode` runtime behavior, creating and controlling an ArkUI embedded window node for a Qt `QWindow`.
- **Important symbols/config:** `CallbackReceiver` (surface/input/hover callbacks), `handleSurfaceEvent`, `startDrag`, render-fit mapping via `tryMapRenderFitPolicyToArkUi`, feature gates `isNativeNodeApiKeyEventsEnabled` / `isNativeNodeApiMouseEventsEnabled`.
- **Dependencies:** Heavy bridge to ArkUI/XComponent (`QArkUi::QQtEmbeddedWindowNode`, ArkUI input/drag APIs), Qt thread-safe refs, `QOhosInputMethodEventHandler`, `QOhosSurface`, drag/UDMF conversion helpers.
- **Integration role:** Central adapter between OHOS native node lifecycle and Qt event/surface model; installs handlers for axis, gesture, drag, key, mouse, hover and forwards results to Qt thread.
- **Risks/study notes:** Cross-thread JS/Qt handoff is pervasive (`runInJsThreadAndWait`); hover relies on “last window seen” state; several fatal-abort paths for missing integration pieces; drag completion callback uses async lifetime capture and must remain leak-safe.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qnativenode.h`
- **Purpose:** Public interface for native-node-backed rendering/input host used by OHOS platform plugin.
- **Important symbols/config:** `CreateInfo`, geometry/parent/focus/visibility APIs, drag API, change-handler registration APIs, `surfaceStatusChanged` and `externalContentClickDetected` signals.
- **Dependencies:** `QOhosSurface`, `QArkUi::QQtEmbeddedWindowNode`, `QOhosForeignWindow`, platform render-fit policy.
- **Integration role:** Contract consumed by `QOhosView` and other render path components to operate embedded native nodes.
- **Risks/study notes:** Interface exposes many mutable operations that depend on JS-thread execution semantics not visible in header; callers must assume async/thread-sensitive side effects.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosarkuinativegestureshandler.cpp`
- **Purpose:** Converts ArkUI native gesture events (pinch/rotation) into `QOhosNativeGestureEvent` for Qt dispatch.
- **Important symbols/config:** `getQtGestureType`, `QOhosArkUiNativeGesturesHandler`, `m_lastTotalScale` for relative pinch scaling.
- **Dependencies:** ArkUI gesture/raw input APIs, `makeQOhosNativeGesturesHandler`, touch-device mapping helper.
- **Integration role:** Mid-layer translator used by `QNativeNode` gesture handler registration.
- **Risks/study notes:** Pinch from mouse/touchpad is explicitly ignored; scale normalization depends on event ordering and maintained state.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosarkuinativegestureshandler.h`
- **Purpose:** Declares factory returning ArkUI-gesture consumer bound to a `QWindow`.
- **Important symbols/config:** `makeQOhosArkUiNativeGesturesHandler`.
- **Dependencies:** `QArkUi::NativeGestureInfo`, Qt thread-safe window refs.
- **Integration role:** Header-only entrypoint for native gesture bridge wiring.
- **Risks/study notes:** Behavior hidden in cpp; users only see callback signature.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosbatchingrequestshandler.h`
- **Purpose:** Generic batching/debouncing utility for cross-thread request coalescing.
- **Important symbols/config:** `QtOhosBatchingAsyncMTRequestsHandler`, `updateBatch`, factories for MT and Qt-thread batching (`makeQtOhosBatching*`, `makeQtOhosSimpleBatching*`).
- **Dependencies:** `std::mutex`, shared ownership (`enable_shared_from_this`), task-executor callback.
- **Integration role:** Core infrastructure reused by mouse/touch/gesture/drag handlers to reduce event pressure.
- **Risks/study notes:** Single pending task model means burst behavior is coalesced; correctness depends on update lambdas being fast and exception-safe.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosdrageventutils.cpp`
- **Purpose:** Maps drag/drop operations between ArkUI and Qt enums, and safely extracts operation from drag event.
- **Important symbols/config:** `mapQOhosArkUiDropOperationToQt`, `tryMapQOhosArkUiDropOperationFromQt`, `getQOhosDragEventDropOperation`.
- **Dependencies:** ArkUI drag API and `QArkUi` error-checked wrappers.
- **Integration role:** Shared conversion utility used by drag handlers and `QNativeNode::startDrag`.
- **Risks/study notes:** Fallback defaults to copy in ambiguous cases; unsupported Qt actions return empty optional.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosdrageventutils.h`
- **Purpose:** Declares drag operation conversion helpers.
- **Important symbols/config:** Same three API functions from cpp.
- **Dependencies:** `Qt::DropAction`, ArkUI drag types.
- **Integration role:** Small shared API surface for drag subsystem.
- **Risks/study notes:** Optional return signals partial mapping coverage by design.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosegl.cpp`
- **Purpose:** Manages EGL window surface lifecycle for OHOS native windows.
- **Important symbols/config:** `QOhosEGLSurface::tryGetOrCreateEGLWindowSurface`, rebuild checks (display/config/native window/flags), optional `EGL_BUFFER_PRESERVED`.
- **Dependencies:** EGL APIs, fatal logging helper.
- **Integration role:** Used by `QOhosSurface` to back OpenGL rendering.
- **Risks/study notes:** Creation failures are fatal-abort; `cleanup` depends on valid last display; surface flag changes force recreate.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosegl.h`
- **Purpose:** Declares RAII-style EGL surface wrapper with non-copyable semantics.
- **Important symbols/config:** `SurfaceFlagBits::PreserveBufferContentsOnSwap`, cached current display/config/window.
- **Dependencies:** EGL/GLES headers.
- **Integration role:** Low-level rendering primitive for OHOS surface abstraction.
- **Risks/study notes:** No thread-safety guarantees in interface; caller must serialize usage.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohoshovereventsgenerator.cpp`
- **Purpose:** Synthesizes Qt hover enter/leave from mouse/hover state transitions.
- **Important symbols/config:** `QOhosHoverEventsGeneratorImpl`, `m_hovered`, fallback positions, DPI conversion before dispatch.
- **Dependencies:** `QOhosInputMethodEventHandler`, `QHighDpi`, `QOhosPlatformScreen`.
- **Integration role:** Attached to native mouse pipeline so hover events stay coherent with pointer moves.
- **Risks/study notes:** If no recent mouse point exists, emits hover with `(0,0)` fallback; assumes screen handle exists for scaling.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohoshovereventsgenerator.h`
- **Purpose:** Abstract hover generator interface + factory.
- **Important symbols/config:** `handleQOhosMouseEvent`, `handleQOhosHoverEvent`.
- **Dependencies:** Window ref, input method handler ref.
- **Integration role:** Decouples hover synthesis from specific mouse handler implementation.
- **Risks/study notes:** Statefulness left to implementation; consumers should keep one instance per input stream.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosjswindowregistry.cpp`
- **Purpose:** Tracks JS window refs by ID and supports predicate queries.
- **Important symbols/config:** `registerJsWindow`, `queryByPredicate`, `tryFindJsWindowById`; duplicate ID is fatal.
- **Dependencies:** `QArkUi::JsWindowRef/JsWindowId`, JS-thread deleter helpers.
- **Integration role:** Shared registry for JS-window lifecycle coordination.
- **Risks/study notes:** Uses map mutation from destroy notifier; thread/lifetime assumptions are tied to JS-thread ownership discipline.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosjswindowregistry.h`
- **Purpose:** Declares non-copyable JS window registry.
- **Important symbols/config:** register/query/find API.
- **Dependencies:** STL `map`, function predicates.
- **Integration role:** Contract for registry users in render/window layers.
- **Risks/study notes:** No synchronization primitives in class; expected single-thread (JS-thread) usage.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativeaxiseventhandler.cpp`
- **Purpose:** Handles ArkUI axis events and routes them as wheel events and/or zoom native gestures.
- **Important symbols/config:** `QOhosAxisEventHandler`, `getQtGestureType`, scale normalization transform in `makeQOhosNativeGesturesHandler` wrapper.
- **Dependencies:** ArkUI axis APIs, `QOhosInputMethodEventHandler`, native gesture pipeline.
- **Integration role:** Registered by `QNativeNode` as axis-event callback for XComponent node.
- **Risks/study notes:** Dual-path logic (wheel vs pinch-axis) depends on axis values being mutually meaningful; gesture action mapping fallback defaults to zoom update.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativeaxiseventhandler.h`
- **Purpose:** Declares factory for axis input event consumer.
- **Important symbols/config:** `makeQOhosNativeAxisEventHandler`.
- **Dependencies:** ArkUI input event types and Qt thread-safe refs.
- **Integration role:** Hook point for axis handler injection.
- **Risks/study notes:** Header hides batching/state behavior implemented in cpp.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativedrageventshandler.cpp`
- **Purpose:** Full drag-enter/move/leave/drop bridge between ArkUI drag events and Qt DnD system.
- **Important symbols/config:** `DragEventInfo`, data-type/UDMF extraction, best-effort Qt-thread executor with timeout control, async drop-end flow (`OH_ArkUI_DragEvent_RequestDragEndPending`) gated by env `IO__QT__USE_ASYNC_DROP_END_HANDLING`.
- **Dependencies:** ArkUI drag APIs, Qt DnD internals (`QDragManager`, `QWindowSystemInterface`), UDMF conversions, batching helper.
- **Integration role:** Native drag event handler installed on embedded window node.
- **Risks/study notes:** Complex cross-thread/timeout behavior (50ms move waits, 1500ms async drop timeout) can produce degraded acceptance under load; uses undocumented drag result constants 3/4 as compatibility hack.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativedrageventshandler.h`
- **Purpose:** Declares native drag event handler factory.
- **Important symbols/config:** `makeQOhosNativeDragEventsHandler`.
- **Dependencies:** ArkUI drag/node event types, `QWindow` ref.
- **Integration role:** Public render-layer entrypoint for drag wiring.
- **Risks/study notes:** Consumers must execute returned callback on expected thread path (cpp enforces JS-thread wrap).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativegestureshandler.cpp`
- **Purpose:** Batches and dispatches native gesture events into Qt input method handler.
- **Important symbols/config:** `gestureEventMinAgeForDrop` (20ms), lazy creation of batched Qt request handler, optional per-event transformer.
- **Dependencies:** `QOhosPlatformIntegration::inputMethodEventHandler`, `QHighDpi`, batching helper.
- **Integration role:** Common sink for gesture producers (ArkUI gestures, axis pinch gestures).
- **Risks/study notes:** Event dropping with lookahead can trade fidelity for smoothness; assumes window/screen remain valid during batch processing.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativegestureshandler.h`
- **Purpose:** Defines `QOhosNativeGestureEvent` data model and consumer factory.
- **Important symbols/config:** Event fields include steady-clock `timestamp`, native `gestureTimestamp`, value/positions/type/device.
- **Dependencies:** Qt input device/window types.
- **Integration role:** Shared contract used by gesture-producing handlers.
- **Risks/study notes:** Mixed timestamp domains require careful interpretation in downstream latency analysis.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativekeyeventshandler.cpp`
- **Purpose:** Handles ArkUI key events and forwards normalized key events to Qt handler.
- **Important symbols/config:** Modifier-key filter via `isModifierKey`; dedup using `lastNativeKeyEvent`.
- **Dependencies:** ArkUI key APIs, key modifier reader, key-event conversion helpers.
- **Integration role:** Optional key input path for native node when feature flag enables it.
- **Risks/study notes:** Dedup only for modifier keys; non-modifier repeats still flow through.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativekeyeventshandler.h`
- **Purpose:** Declares key-event handler factory.
- **Important symbols/config:** `makeQOhosNativeKeyEventsHandler`.
- **Dependencies:** ArkUI UI input events, window/input method refs.
- **Integration role:** Wiring surface for key callback installation.
- **Risks/study notes:** No policy knobs in API; behavior fixed in cpp.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativemouseeventshandler.cpp`
- **Purpose:** Converts ArkUI mouse input to Qt mouse events with batching and motion-drop optimization.
- **Important symbols/config:** Button/action mappers, `mouseMotionEventMinAgeForDrop` (20ms), `QOhosNativeNodeMouseInputHandler`, hover-generator integration.
- **Dependencies:** ArkUI pointer/mouse APIs, key modifiers, `QHighDpi`, batching helper, `QOhosInputMethodEventHandler`.
- **Integration role:** Native-node mouse callback path when mouse API feature flag is enabled.
- **Risks/study notes:** Event dropping may reduce high-frequency precision; rejects batch if window/handler refs are stale; relies on screen handle for scaling.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativemouseeventshandler.h`
- **Purpose:** Declares mouse-event handler factory.
- **Important symbols/config:** Requires hover events generator dependency injection.
- **Dependencies:** ArkUI event type, window/input method refs.
- **Integration role:** Exposes composable mouse+hover pipeline construction.
- **Risks/study notes:** Factory contract implies caller manages hover generator lifecycle.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativexcomponentinputhandler.cpp`
- **Purpose:** Handles legacy/native XComponent touch/mouse/hover/key input and forwards to Qt input method handler.
- **Important symbols/config:** `qtAcceptsEvents` gating, key-modifier mapping table (`keysToModifiers`), event batching and move-drop thresholds, dedup of modifier key events.
- **Dependencies:** OH_NativeXComponent APIs, OH input manager, Qt application lifecycle, batching helper, key/touch conversion helpers.
- **Integration role:** Used by `QNativeNode::CallbackReceiver` for surface-bound input dispatch.
- **Risks/study notes:** Contains documented hacks/FIXME (single-window global position assumptions, thread-safe startup check TODO); many early returns on API failures can silently drop user input.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosnativexcomponentinputhandler.h`
- **Purpose:** Declares stateful input handler class for XComponent streams.
- **Important symbols/config:** APIs `handleTouchEvent/handleMouseEvent/handleHoverEvent/handleKeyEvent`, private batched event structs, last-key cache.
- **Dependencies:** `QEnableSharedFromThis`, `QOhosNativeGestureEvent` types, input method handler.
- **Integration role:** Concrete per-node input processor constructed by callback receiver.
- **Risks/study notes:** Class is explicitly stateful; one instance per XComponent stream is required for dedup/drop behavior correctness.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohossurface.cpp`
- **Purpose:** Manages OH native window buffer lifecycle, CPU painting path, and EGL/Vulkan surface bridges.
- **Important symbols/config:** Buffer usage/format setup, `paintOnNativeWindowSurface`, fence wait (`poll` up to 3s), mmap/munmap handling, format mapping, optional Vulkan surface creation.
- **Dependencies:** OH native window/buffer APIs, `QOhosEGLSurface`, optional `QOhosVulkanSurface`, Qt image utilities.
- **Integration role:** Rendering substrate used by `QNativeNode`/`QOhosView` to clear/paint and provide graphics backend surfaces.
- **Risks/study notes:** Fatal abort on critical window setup failures; synchronous fence waiting can stall; format mapping supports little-endian only and limited pixel formats.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohossurface.h`
- **Purpose:** Declares `QOhosSurface` abstraction for native window rendering targets.
- **Important symbols/config:** static `bufferFormat` (`BGRA_8888`), CPU paint API, EGL surface accessor, optional Vulkan accessor.
- **Dependencies:** OH native window/buffer, EGL, optional Vulkan.
- **Integration role:** Main render-surface API exposed to higher view/window layers.
- **Risks/study notes:** Caller-provided paint callbacks execute on current thread and must be safe with mapped native memory semantics.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosview.cpp`
- **Purpose:** High-level view controller linking Qt `QWindow` state to OHOS window proxy and embedded native node.
- **Important symbols/config:** View type resolution (`MainWindow/SubWindow/EmbeddedWindow/FloatWindow`), geometry correction helpers, avoid-area cache, batched `SystemUpdateData` + queued flush, hide/restore policies, property write callbacks from `QOhosPropertiesProvider`.
- **Dependencies:** `QNativeNode`, `QOhosWindowProxy`, `QOhosPlatformWindow`, `QWindowProxyRegistry`, DPI/theme/input integrations, device/runtime mode queries.
- **Integration role:** Core orchestration layer for lifecycle, visibility, focus, geometry, modality, cursor, drag, and surface synchronization across Qt and OHOS.
- **Risks/study notes:** Very stateful with many mode/flag branches and explicit hacks; correctness depends on consistent ordering of view-type transitions, proxy replacement, and deferred property flushes.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosview.h`
- **Purpose:** Declares `QOhosView` API/state model and property-sync machinery.
- **Important symbols/config:** `ViewType`, `WindowHideMethod`, `SystemUpdateData` templated property gates by runtime mode, tuple-driven update dispatch map.
- **Dependencies:** `QNativeNode`, `QOhosWindowProxy`, platform window/property types.
- **Integration role:** Main interface consumed by platform window layer for show/hide/move/resize/state/event plumbing.
- **Risks/study notes:** Template-based mode gating is powerful but easy to misuse; field-level pending updates imply eventual consistency rather than immediate application.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosvulkansurface.cpp`
- **Purpose:** Creates/caches/destroys OHOS Vulkan `VkSurfaceKHR` bound to current native window.
- **Important symbols/config:** `tryGetOrCreateVulkanWindowSurface`, reuse check against `m_surfaceNativeWindow`, optional destroy via stored function pointer.
- **Dependencies:** Vulkan OHOS extension function pointers, logging.
- **Integration role:** Backend helper used by `QOhosSurface` for Vulkan path.
- **Risks/study notes:** If `vkCreateSurfaceOHOS` unavailable, returns null and only logs warning; assumes higher layers satisfy swapchain teardown before surface rebuild.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohosvulkansurface.h`
- **Purpose:** Declares non-copyable Vulkan surface holder with RAII destroy wrapper.
- **Important symbols/config:** Nested `VulkanSurface` destructor calls `destroyFunc`; optional cached surface state.
- **Dependencies:** `vulkan.h`, `vulkan_ohos.h`, native window types.
- **Integration role:** Minimal lifecycle container for OHOS Vulkan surface objects.
- **Risks/study notes:** Lifetime safety depends on valid `destroyFunc` and still-live `VkInstance` at destruction time.


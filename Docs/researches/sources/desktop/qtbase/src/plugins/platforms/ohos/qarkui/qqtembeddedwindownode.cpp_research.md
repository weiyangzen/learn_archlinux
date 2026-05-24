# Research: sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qqtembeddedwindownode.cpp

Source group: `group-014592-5ad580ad2551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/input.cpp`
- **Purpose:** Converts raw OHOS input events (mouse/touch/key) into Qt-side `QArkUi::*Event` structs with validation.
- **Important symbols/config:** `tryMap*` enum guards; `MouseEvent::createFromNativeEvent`, `TouchEvent::createFromNativeEvent`, `KeyEvent::createFromNativeEvent`; `getTouchDeviceType`.
- **Dependencies:** `OH_Input_*` APIs, ArkUI source-type API, `QOhosOptional`, Qt logging, `QPoint`, `std::chrono`.
- **Integration role:** Used as normalization boundary before event dispatch (notably from window-manager filters).
- **Risks:** Unknown enum values are dropped; mouse button error log text appears to report action instead of button; unknown source type defaults to `TouchPad`.
- **Study notes:** Verify enum coverage against OHOS SDK revisions and check intended fallback behavior for unknown source types.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/input.h`
- **Purpose:** Declares normalized input event structs and touch device classification helper.
- **Important symbols/config:** `MouseEvent`, `KeyEvent`, `TouchEvent`, each with `createFromNativeEvent`.
- **Dependencies:** ArkUI input headers, OHOS multimodal input, `QOhosDisplayInfo`, `JsWindowId`.
- **Integration role:** Shared event data contract between raw-native filters and higher Qt input handling.
- **Risks:** `KeyEvent` includes `jsDisplayId`, but the provided `.cpp` path does not populate it.
- **Study notes:** Confirm whether `KeyEvent::jsDisplayId` is intentionally unused or missing assignment.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qarkuiutils.h`
- **Purpose:** Utility layer for ArkUI calls, argument-string rendering, and fail-fast wrappers.
- **Important symbols/config:** `CZString`; `toFloatArray`; `callArkUiOrFailOnErrorResult`; `callArkUiOrFailOnNullResult`; `callArkUi`; `details_qarkuiutils_h::arkUiCallsLogging`.
- **Dependencies:** `qohoscommon_p`, `qohoslogger_p`, `qohosutils`, template meta helpers.
- **Integration role:** Central safety/convenience wrapper used throughout qarkui sources for native API calls.
- **Risks:** Error/null wrappers abort process on failure; logging is compile-time disabled; generic arg formatting can hide complex object detail (`"..."`).
- **Study notes:** Review `Q_OHOS_NAMED_FUNC`/`QOhosNamedFunc` patterns to understand call-site diagnostics.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qembeddedwindownode.cpp`
- **Purpose:** Implements embedded window-node behavior: parenting, geometry, visual attrs, gestures, drag-and-drop, and input event handler attachment.
- **Important symbols/config:** `NativeNodeCallbackDispatcher`; `setParentOrReparent`/`detachFromParentIfPresent`; `set*EventsHandler`; `startDrag`; visual mapping helpers (`setBrightness`, `setContrast`, `setSaturation`).
- **Dependencies:** ArkUI native node/gesture/drag APIs, XComponent attach/detach APIs, `Node`, `DragAction`, pixelmap APIs.
- **Integration role:** Core runtime node abstraction underpinning embedded window composition and event ingress.
- **Risks:** `detachFromParentIfPresent()` does not clear `m_parentDescriptor`; brightness/contrast/saturation assume expected input ranges; drag pointer id hardcoded to `0`.
- **Study notes:** Validate lifecycle invariants around reparent/detach and confirm expected color-adjust mapping ranges with OHOS docs.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qembeddedwindownode.h`
- **Purpose:** Declares `QEmbeddedWindowNode` API and parent/gesture abstractions.
- **Important symbols/config:** `NativeGestureInfo`; `ParentDescriptor`; `SizePolicy`; event/drag/focus/visual setter APIs.
- **Dependencies:** `Node` (`qnativenodeapi`), ArkUI node/gesture/input/drag types, UDMF data types.
- **Integration role:** Base class for concrete embedded node implementations (e.g., `QQtEmbeddedWindowNode`).
- **Risks:** Parent identity relies on weak pointers; lifecycle correctness depends on external ownership graph.
- **Study notes:** Track how returned `shared_ptr<void>` handles govern callback registration lifetimes.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qnativenodeapi.cpp`
- **Purpose:** Wraps `ArkUI_NativeNodeAPI_1` access and implements `Node` ownership/event/attribute mechanics.
- **Important symbols/config:** `nativeNodeApi()` singleton with required-function-pointer checks; `Node::qtManagedNodes`; `setEventHandler` registration path.
- **Dependencies:** ArkUI native interface/node/type APIs, Qt OHOS logging/util helpers.
- **Integration role:** Fundamental adapter used by all node-creation/manipulation code in qarkui.
- **Risks:** Global managed-node set is unsynchronized; native API pointer ownership is explicitly uncertain; many failures are fatal-abort paths.
- **Study notes:** Event dispatch uses `userData` back-pointer (`Node*`) and per-event handler map with RAII registration tokens.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qnativenodeapi.h`
- **Purpose:** Declares `Node` class API and template overloads for ArkUI attribute marshalling.
- **Important symbols/config:** `createOrFail`, `takeOwnershipOfExternalNode`, `isQtManagedNode`, `tryfindChild`, templated `setAttributeOrFail`.
- **Dependencies:** ArkUI node/type headers, OHOS common/plugin utils, tuple utilities.
- **Integration role:** Type-safe API surface for higher-level qarkui code to manipulate ArkUI nodes.
- **Risks:** API is intentionally strict/non-recoverable on invalid native state.
- **Study notes:** Tuple/enum overloads normalize enum values to `int32` arrays before native set calls.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qohosdragaction.cpp`
- **Purpose:** RAII wrapper around ArkUI drag action setup and listener registration.
- **Important symbols/config:** `DragAction::setPointerId`, `setTouchPoint`, `setPixelMaps`, `setData`, `setStatusListener`, `setDragPreviewOption`.
- **Dependencies:** ArkUI drag APIs, qarkui call wrappers, UDMF/pixelmap-related helpers.
- **Integration role:** Execution object used by `QEmbeddedWindowNode::startDrag`.
- **Risks:** Listener callback uses `void*` cast to `std::function*`; safety depends on captured shared-lifetime holder.
- **Study notes:** Maintains both owning shared pixelmaps and raw pointer array for native API compatibility.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qohosdragaction.h`
- **Purpose:** Declares drag action wrapper and retained state needed for native drag lifetime.
- **Important symbols/config:** `m_dragAction`, `m_pixelMaps`, `m_pixelMapsPointers`, `m_udmfData`, listener registration handle.
- **Dependencies:** ArkUI drag/native types, `QOhosUdmfData`.
- **Integration role:** Lightweight API used by window-node drag initiation path.
- **Risks:** Correct behavior depends on call sequencing before `OH_ArkUI_StartDrag`.
- **Study notes:** Private state indicates intentional lifetime pinning of drag payload resources.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qqtembeddedwindownode.cpp`
- **Purpose:** Concrete embedded-node implementation for Qt XComponent surfaces and callback bridging.
- **Important symbols/config:** `XComponentCallbackDispatcher` singleton map; `QQtEmbeddedWindowNode::createOrFail`; surface/input/hover forwarding; geometry/focus/visibility/touch-intercept hooks.
- **Dependencies:** Native XComponent callback APIs, ArkUI node utils, `Node`, `QEmbeddedWindowNode`, JS-main feature flags.
- **Integration role:** Builds and manages the actual Qt-owned XComponent node pair (`stack` + `xcomponent`) and lifecycle callbacks.
- **Risks:** Dispatcher state map is global and not thread-synchronized; duplicate registration throws runtime exception; receiver callbacks assume assigned consumers are callable.
- **Study notes:** Feature flags (`isNativeNodeApiMouseEventsEnabled` / `...KeyEventsEnabled`) gate legacy callback registration.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qqtembeddedwindownode.h`
- **Purpose:** Declares callback receiver interface and final `QQtEmbeddedWindowNode` API.
- **Important symbols/config:** `QXComponentCallbackReceiver`; `CreateInfo`; `AreaChangeEvent`; surface/input/visibility/focus/touch receiver setters.
- **Dependencies:** `QEmbeddedWindowNode`, OHOS native window/input types.
- **Integration role:** Public construction/control surface for Qt-managed embedded XComponent windows.
- **Risks:** Defaults (`focusable=false`, `focusOnTouch=false`) can suppress focus/input unless caller opts in.
- **Study notes:** Header declares `nativeWindowOrNull()`; implementation should be verified in full tree.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qxcomponentregistry.cpp`
- **Purpose:** Registers and retrieves native XComponent handles by parsed `QXComponentId`.
- **Important symbols/config:** `Init(napi_env, exports)`; `tryTakeNodeByXComponentId`; recognized-type gating.
- **Dependencies:** `QNapi`, N-API unwrap, `QXComponentId`, Qt OHOS logging.
- **Integration role:** JS-to-native bridge point for making selected XComponents discoverable to qarkui native code.
- **Risks:** Unsupported IDs are silently ignored (only logs); duplicate IDs trigger fatal abort.
- **Study notes:** Registry intentionally accepts native-node-related ID types, not `RenderXComponent`.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/qxcomponentregistry.h`
- **Purpose:** Singleton registry declaration for XComponent mapping.
- **Important symbols/config:** `instance`, `Init`, `tryTakeNodeByXComponentId`, `m_xComponents`.
- **Dependencies:** `qnapi_p`, `qohoscommon_p`, render `qxcomponent`.
- **Integration role:** Shared lookup service for components discovered from JS exports.
- **Risks:** Mutable global map with no explicit synchronization.
- **Study notes:** `tryTake*` semantics consume entries (transfer-like behavior).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/vsync.cpp`
- **Purpose:** Creates per-window native vsync objects and routes frame-ready callbacks onto JS thread.
- **Important symbols/config:** `VsyncId`; `QOhosVSyncRegistry`; `makeVSyncFrameRequester`; batching via `makeQtOhosBatchingMTRequestsHandler`.
- **Dependencies:** Native vsync/window APIs, qarkui call wrappers, JS-thread invocation helpers.
- **Integration role:** Timing primitive used by rendering paths needing frame-synchronized scheduling.
- **Risks:** Vsync ID counter is static/non-atomic; callback drops timestamp data; relies on `uintptr_t`/pointer cast contract.
- **Study notes:** Registry entries auto-erase through destroy-notifier attached to requester context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/vsync.h`
- **Purpose:** Declares `makeVSyncFrameRequester` factory.
- **Important symbols/config:** Returns `std::function<void()>` request-frame closure.
- **Dependencies:** `OHNativeWindow`, `<functional>`.
- **Integration role:** Minimal public interface for vsync integration.
- **Risks:** None apparent in header-only view.
- **Study notes:** Behavior details are entirely in `vsync.cpp` registry/lifetime logic.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/window.cpp`
- **Purpose:** Window-manager property retrieval and JS-window reference wrapper.
- **Important symbols/config:** `tryGetWindowProperties`; `JsWindowRef::isWindowShown`, `isFocused`, `id`, `jsObject`.
- **Dependencies:** OH window-manager APIs, QNapi object reference, JS window tracker.
- **Integration role:** Bridges native window metadata/state checks with JS-side window object control.
- **Risks:** `JsWindowId` is `double` but native APIs use `int32`; non-OK window-shown statuses mostly collapse to `false`.
- **Study notes:** `isFocused` avoids JS call for closing windows via `JsWindowsTracker`.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/window.h`
- **Purpose:** Declares window ID/property types and `JsWindowRef` interface.
- **Important symbols/config:** `using JsWindowId = TypedId<double,...>`; `WindowProperties`; templated `JsWindowRef::call`.
- **Dependencies:** `qnapi_p`, `qohoscommon_p`, display-info/plugin utilities.
- **Integration role:** Common type contract for window-state and JS interop operations.
- **Risks:** Persistent JS reference can outlive expected object lifecycle if not released via wrapper lifetime.
- **Study notes:** `displayId` is optional in `WindowProperties`.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/window_manager.cpp`
- **Purpose:** Generic template-based registration/dispatch of native mouse/key/touch window event filters.
- **Important symbols/config:** `EventConsumersMap<Traits>`; per-event traits with register/unregister funcs; `filterEvent` + JS-thread batching proxy.
- **Dependencies:** OH native window-manager filter APIs, mapped event types from `input.*`, batching/invoke-in-js-thread helpers.
- **Integration role:** Main event-routing pipe from raw native filters to per-window Qt consumers.
- **Risks:** Duplicate consumer per window is fatal; unregister return values ignored; callbacks are global/static and depend on singleton state correctness.
- **Study notes:** `filterEvent` always returns `false`, so events are observed but not consumed/blocked.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qarkui/window_manager.h`
- **Purpose:** Declares public registration functions for mouse/key/touch consumers by `JsWindowId`.
- **Important symbols/config:** `registerMouseEventsConsumer`, `registerKeyEventsConsumer`, `registerTouchEventsConsumer`.
- **Dependencies:** `window.h`, `input.h`, OHOS common utilities.
- **Integration role:** External API entrypoint for higher layers to subscribe to native window events.
- **Risks:** Subscription lifecycle is tied to returned `shared_ptr<void>` token; dropping token unregisters.
- **Study notes:** Minimal interface; operational semantics live in template implementation in `.cpp`.


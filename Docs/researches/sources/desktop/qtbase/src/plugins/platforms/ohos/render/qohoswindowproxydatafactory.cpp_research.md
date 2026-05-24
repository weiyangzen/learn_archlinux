# Research: sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohoswindowproxydatafactory.cpp

Source group: `group-014594-e831beebe6a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohoswindowproxy.cpp`
- **Purpose:** Concrete Qt↔OHOS window bridge implementation; wraps OHOS JS `window` object operations, events, lifecycle, and input translation behind `QOhosWindowProxy`.
- **Important symbols/config:** `QOhosWindowProxy::JsScopeData`, `eventHandlerDescriptors[]`, thread-hop helpers (`invokeInJsThread...`, `invokeInQtThread`), device/SDK gates (`QOhosDeviceInfo`, `QOhosSettings`), enum/rect mapping helpers, non-client input mapping helpers.
- **Dependencies:** `QNapi`/N-API wrappers, `QtOhos::JsState`, `QArkUi` window/input APIs, pixelmap conversion (`OH_PixelmapNative`), `QOhosJsWindowRegistry`, batching handler utilities.
- **Integration role:** Central runtime object used by platform window/view code to create main/sub/float windows, mutate system-window state, receive system callbacks, and map OHOS events to Qt-facing callbacks.
- **Risks:** Heavy async + lifecycle race surface (`isWindowClosing`, ability termination); API inconsistencies handled via hacks/try-catch (e.g., `setWindowMask`, `destroyWindow` behavior, `createSubWindow` termination path); many operations silently no-op on unsupported device modes.
- **Study notes:** Follow path `create* -> datafactory -> QOhosWindowProxy::create -> JsScopeData`; examine `JsWindowsTracker` and callback registration/unregistration behavior for shutdown correctness.

### `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohoswindowproxy.h`
- **Purpose:** Public/private interface contract for `QOhosWindowProxy`.
- **Important symbols/config:** enums (`WindowEventType`, `WindowStatusType`, `AvoidAreaType`, etc.), structs (`WindowLimits`, `RectChangeOptions`, `WindowCallbacks`, non-client events), factory aliases (`MainWindowCreateInfo`, etc.), `OhosEnumMeta<>` specializations for JS enum mapping.
- **Dependencies:** Qt Core/Gui types, ArkUI window/input types, OHOS plugin core/common helpers, data-factory types.
- **Integration role:** Defines capability surface consumed by OHOS platform integration layers and by factory/registry code.
- **Risks:** API breadth increases behavioral coupling; minor declaration/typo inconsistencies (`setWindowRectAutoSave(bool enabed)`, parameter name `ModalityType ModalityType`) can hide defects.
- **Study notes:** Treat as source-of-truth for allowed operations and callback payload semantics; cross-check with `.cpp` for unsupported/guarded paths.

### `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohoswindowproxydatafactory.cpp`
- **Purpose:** Builds `QOhosWindowProxyData` for main/existing-main/sub/float windows in JS thread, including OHOS window creation and native node/XComponent wiring.
- **Important symbols/config:** `makeWindowProxyDataFor*` functions; unique name generator `makeOhosUniqueSystemWindowName`; `LocalStorage` setup with `createInfo`; `onAppear` callback path to deliver proxy data; content pages (`pages/SubWindowNativeNode`, `pages/FloatWindowNativeNode`); focus-disable pre-load hack.
- **Dependencies:** `QtOhos::JsState`/`QAbilityPeer`, `QXComponentRegistry`, `QNapi::Promise` chains, `QOhosWindowProxyData` structs.
- **Integration role:** Mandatory construction pipeline used by `QOhosWindowProxy::createMainWindow/createSubWindow/createFloatWindow`.
- **Risks:** Multiple `qOhosReportFatalErrorAndAbort` hard-fail branches (missing peer/XComponent/create failures); static unique-counter naming assumes single-threaded JS usage; correctness depends on JS `onAppear` callback firing.
- **Study notes:** Validate creation flow timing: window creation → local storage injection → `loadContent` → `onAppear` → registry handoff.

### `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qohoswindowproxydatafactory.h`
- **Purpose:** Declares factory data model and JS-thread construction APIs for proxy data.
- **Important symbols/config:** `WindowProxyType`, create-info structs per window class, `QOhosWindowProxyData` payload, overloaded subwindow factory signatures.
- **Dependencies:** display/internal window ID abstractions, `QAbilityPeer`, `QXComponentNode`, `QNapi::Object` references.
- **Integration role:** Shared contract between window proxy implementation and creation logic.
- **Risks:** Many required fields are plain members (few defaults), so caller completeness is critical.
- **Study notes:** Use as checklist for required metadata when introducing new window creation modes.

### `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qwindowproxyregistry.cpp`
- **Purpose:** Runtime registry mapping Qt windows to OHOS JS window IDs and ability instance IDs.
- **Important symbols/config:** `registerQWindowWithWindowProxy`, `tryMapInternalWindowIdToJsWindowId`, `findQWindowByJsWindowIdOrNull`, predicate-based queries via `QOhosWindowProxy::queryQtManagedWindowIdsByPredicate`.
- **Dependencies:** `QOhosPlatformWindow` (internal ID), `qGuiApp->allWindows()`, `QOhosWindowProxy`, ArkUI JS window identifiers.
- **Integration role:** Enables reverse lookups and filtered window queries (focused/visible system windows) across Qt and OHOS layers.
- **Risks:** Consistency invariant between two maps enforced by fatal abort; reverse lookup is linear scan; stale entries possible if destroy-notifier handle is dropped incorrectly.
- **Study notes:** Track ownership of returned destroy notifier from `registerQWindowWithWindowProxy`; losing it likely leaks map entries.

### `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qwindowproxyregistry.h`
- **Purpose:** Singleton interface for Qt-window ↔ system-window registry and query helpers.
- **Important symbols/config:** two map stores (`JsWindowId -> InternalWindowId`, `InternalWindowId -> qAbilityInstanceId`), focus/visibility query APIs.
- **Dependencies:** OHOS common types, `QOhosWindowProxy`, STL maps.
- **Integration role:** Shared service used by platform/window management code for cross-layer identity resolution.
- **Risks:** Global singleton state increases lifetime/order sensitivity during shutdown/tests.
- **Study notes:** Confirm call sites always use `instance()` and preserve registration token lifespan.

### `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qxcomponent.cpp`
- **Purpose:** Implements `QXComponentId` creation/recognition and native XComponent ID extraction.
- **Important symbols/config:** prefix constants (`__nnMainWindow_`, `__nnSubWindow_`, `__nnFloatWindow_`, `RenderXComponent_`), `RecognizedType` detection, `tryCreateFromXComponent` via `OH_NativeXComponent_GetXComponentId`.
- **Dependencies:** OHOS ACE native XComponent API, optional wrappers (`QOhosOptional`), fatal error helper.
- **Integration role:** Canonical ID scheme used by window/data-factory code and XComponent registry handoff.
- **Risks:** Prefix-based type recognition is string-convention fragile; native API failures are fatal.
- **Study notes:** Keep prefix contract synchronized with ArkUI-side producers and registry consumers.

### `sources/desktop/qtbase/src/plugins/platforms/ohos/render/qxcomponent.h`
- **Purpose:** Declares typed wrapper for native `OH_NativeXComponent*` and ID abstraction `QXComponentId`.
- **Important symbols/config:** `QXComponent<Type>` template (`Render` vs `Node`), pointer validity checks (fatal on null), `QXComponentId::RecognizedType`, factories for each ID namespace.
- **Dependencies:** Qt/NAPI private headers, OHOS native XComponent headers, internal window ID types.
- **Integration role:** Low-level type-safe glue for native node/render component plumbing across OHOS platform plugin modules.
- **Risks:** Raw pointer wrapper has no ownership semantics; lifetime correctness must be guaranteed externally.
- **Study notes:** Distinguish `QXComponentRender` vs `QXComponentNode` usage paths when tracing rendering vs native node attachment.


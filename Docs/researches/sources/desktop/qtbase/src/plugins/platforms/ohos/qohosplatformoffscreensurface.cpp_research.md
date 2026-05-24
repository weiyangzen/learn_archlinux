# Research: sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformoffscreensurface.cpp

Source group: `group-014588-5f1978853ae7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosjsmain.cpp`
- **Purpose:** Main OHOS N-API entry/bridge for Qt platform plugin lifecycle: ability stage callbacks, app process startup, Qt main-thread launch, child-process mode, and teardown.
- **Important symbols/config:** `setupQtApplicationImpl`, `handleDefaultQAbilityInstanceStartup`, `makeQtThreadWithMainFuncLauncher`, `AppFunctionsImpl`, `s_hotStartEnabled`, `IO__QT__OHOS__ENABLE_HOT_START`, `IO__QT__OHOS__QT_MAIN_THREAD_STACK_SIZE`, many `io.qt.*` Want params.
- **Dependencies:** Heavy on `QNapi`/Node-API, OHOS ability APIs, Qt core/gui internals, dynamic loading (`dlopen/dlsym`), permission helpers, device info, watchdog, child-process setup helpers.
- **Integration role:** Central coordinator linking JS Ability lifecycle to Qt app lifecycle (main function call, window-stage setup, state transitions, process routing, permission/bootstrap setup, exported N-API methods).
- **Risks:** Large global mutable state and cross-thread synchronization complexity; fatal-abort paths on many errors; hardcoded `resourceDir` fallback; `_Exit` in destroy path; behavior depends on Want/env correctness.
- **Study notes:** Read first as control-plane root. Track hot-start iteration fields and `QAbilityInstancesManager` interactions to understand reuse/restart semantics.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosjsmain.h`
- **Purpose:** Public declarations for runtime flags/state helpers used by other OHOS platform components.
- **Important symbols/config:** `isOhosNoUiChildMode`, backing-store debug toggles, native key/mouse event toggles, `quitApplicationFromJsThread`, `updateApplicationState`.
- **Dependencies:** Consumers across integration/backing store/input code.
- **Integration role:** Narrow API exposing state managed in `qohosjsmain.cpp`.
- **Risks:** Global-state getters can hide ordering assumptions.
- **Study notes:** Use as index of cross-module runtime toggles.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosjsutils.cpp`
- **Purpose:** JS-thread utility helpers (event registration with `on/off`, delayed task scheduling, timeout helpers, resolved promise creation, JS error code extraction).
- **Important symbols/config:** `registerOnOffMethodsBasedEventHandler`, `startDelayedJsThreadTask`, `setJsTimeout`, `makeResolvedPromise`, `tryGetCodeFromJsBusinessError`.
- **Dependencies:** `QNapi`, JS thread runner utilities, destroy notifiers.
- **Integration role:** Reused plumbing for safe subscription/unsubscription and async JS/Qt coordination.
- **Risks:** Lifetime-sensitive references; incorrect alive checks can leak handlers or call `off` on dead sources.
- **Study notes:** Key to understanding callback lifetime patterns used across plugin.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosjsutils.h`
- **Purpose:** Declarations + templates for JS utility layer.
- **Important symbols/config:** `OnOffMethodsBasedEventHandlerOptions`, `adaptAsyncCallResultToJsPromise<T>`, `getOptionalProperty<T>`.
- **Dependencies:** Template users in lifecycle/ability handlers.
- **Integration role:** Standardizes async-to-promise conversion and optional-prop handling.
- **Risks:** Template capture semantics; ensure single resolve behavior.
- **Study notes:** Template bodies explain common async bridging idiom.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoskeyevent.cpp`
- **Purpose:** Base class ctor/dtor definitions for key event abstraction.
- **Important symbols/config:** `QOhosKeyEvent`.
- **Dependencies:** Interface consumed by concrete key-event implementations.
- **Integration role:** Minimal linkage unit.
- **Risks:** None significant.
- **Study notes:** Behavior is in derived classes.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoskeyevent.h`
- **Purpose:** Defines normalized Qt key-event payload and abstract converter interface.
- **Important symbols/config:** `QOhosQtKeyEvent`, virtual `tryConvertToQOhosQtKeyEvent`, `equals`.
- **Dependencies:** Used by native-node/other event adapters.
- **Integration role:** Contract for event conversion pipeline.
- **Risks:** Equality semantics rely on derived implementations.
- **Study notes:** Start here before reading concrete converters.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoskeyeventconverthelpers.cpp`
- **Purpose:** Converts OHOS modifier/key state into Qt modifiers/text/key semantics.
- **Important symbols/config:** `convertOhosToQtKeyboardModifiersWithNumpad`, `tryConvertQtKeyCodeToKeyText`, `convertCurrentOhosKeyModifiersForQGuiApplication`.
- **Dependencies:** `OhosKeyboardModifier`, Qt key enums.
- **Integration role:** Shared conversion logic for key event adapters.
- **Risks:** Hardcoded key-char mapping (layout/locale limitations); naming typo (“Modificator”) but consistent.
- **Study notes:** Crucial for text generation correctness under Shift/Caps/NumLock.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoskeyeventconverthelpers.h`
- **Purpose:** Declares conversion helper API.
- **Important symbols/config:** Same helpers as cpp.
- **Dependencies:** Included by native key event code.
- **Integration role:** Boundary of key conversion utility namespace.
- **Risks:** None beyond implementation limits.
- **Study notes:** Map function usage in `qohosnativenodekeyevent.cpp`.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoskeymodifiers.cpp`
- **Purpose:** Reads current OHOS key modifier state (from ArkUI event or key-state API) and maps to Qt/OHOS flags.
- **Important symbols/config:** `readKeyModifiersFromOhosUiInputEvent`, `readKeyModifiersFromKeyState`, `convertOhosToQtKeyboardModifiers`.
- **Dependencies:** ArkUI UI input API, OH input key-state APIs, logging/fatal helpers.
- **Integration role:** Source of truth for modifier flags used by key conversion.
- **Risks:** Fatal abort if key-state allocation fails; partial key-state read failures degrade silently with warnings.
- **Study notes:** Understand fallback path: event metadata first, then global key-state polling.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoskeymodifiers.h`
- **Purpose:** Defines OHOS modifier enum, key-to-modifier mapping struct, and conversion/read APIs.
- **Important symbols/config:** `enum class OhosKeyboardModifier`, `OhosKeyToModifier`.
- **Dependencies:** Input conversion modules.
- **Integration role:** Shared type definitions for modifier handling.
- **Risks:** Bitflag enum requires consistent `QFlags` usage.
- **Study notes:** Inspect when extending modifier support.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosmimedata.cpp`
- **Purpose:** Lazy/memoized `QMimeData` factory helpers for clipboard/drag payload retrieval.
- **Important symbols/config:** `makeQOhosLazyFetchMimeDataFactory`, `makeQOhosMimeDataFactory`, internal `SuppliersBasedMimeData`.
- **Dependencies:** `QInternalMimeData`, supplier abstractions.
- **Integration role:** Defers expensive data fetch until specific MIME format is requested.
- **Risks:** Supplier side effects run at first retrieval; thread-safety depends on call site.
- **Study notes:** Useful pattern for cross-process pasteboard data.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosmimedata.h`
- **Purpose:** Declarations for MIME-data factory helpers.
- **Important symbols/config:** Two factory functions (lazy and eager-value-backed).
- **Dependencies:** Clipboard/drag code.
- **Integration role:** Small utility API.
- **Risks:** None notable.
- **Study notes:** Pair with cpp for lazy-fetch behavior details.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosmtblockingcallsgateway_p.h`
- **Purpose:** Template gateway for coordinating blocking cross-thread master/slave calls with deadlock/timeout states.
- **Important symbols/config:** `QOhosMtBlockingCallsGateway<SlaveContext>`, `MasterThreadTaskResult`, `runInSlaveThreadAndWaitForContinue`, `tryInvokeInMasterThreadAndTryWaitForContinue`.
- **Dependencies:** Executors for master/slave scheduling, mutex/CV/future primitives.
- **Integration role:** Internal synchronization primitive for mixed JS/Qt thread workflows.
- **Risks:** Complex state machine; possible race misuse if callers violate expected continuation contract.
- **Study notes:** Understand `m_masterWaiting` deadlock-cancel path before reuse.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosnativenodekeyevent.cpp`
- **Purpose:** Concrete `QOhosKeyEvent` for ArkUI native key events; maps ArkUI keycodes/actions to Qt events.
- **Important symbols/config:** Large maps (`ohosNativeNodeQtKeyMap`, shift map, numpad-special map), `QOhosNativeNodeKeyEvent::tryConvertToQOhosQtKeyEvent`.
- **Dependencies:** ArkUI key enums, key modifier helpers, key text conversion helpers.
- **Integration role:** Core adapter turning native-node keyboard input into Qt input events.
- **Risks:** Static mapping completeness/accuracy risk; unknown keycodes degrade to `Qt::Key_unknown` with warning.
- **Study notes:** If key behavior bugs occur, inspect map precedence: shift-map -> numpad-special -> default map.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosnativenodekeyevent.h`
- **Purpose:** Factory declarations for native-node key event objects.
- **Important symbols/config:** `makeQOhosNativeNodeKeyEvent`, `makeEmptyQOhosNativeNodeKeyEvent`.
- **Dependencies:** Used by input event handlers.
- **Integration role:** Encapsulates concrete type creation.
- **Risks:** None major.
- **Study notes:** Empty-event factory used for initialization/sentinel states.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosnouichildprocess.cpp`
- **Purpose:** Parent-child setup data exchange for no-UI child process mode via temp files keyed by PID.
- **Important symbols/config:** Hardcoded temp dir, send timeout/retry constants, `sendChildProcessSetupData`, `readChildProcessSetupData`.
- **Dependencies:** POSIX file ops (`open/read/write/rename/unlink`), JSON serialization.
- **Integration role:** Bootstraps child process with app context/modules when launched via OHOS child process manager.
- **Risks:** File-based IPC race/cleanup sensitivity; hardcoded path assumption; silent recovery can leave empty config.
- **Study notes:** Review atomic write strategy (`.tmp` + rename) and timeout cleanup behavior.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosnouichildprocess.h`
- **Purpose:** Declarations for child-process setup-data send/read API.
- **Important symbols/config:** `readChildProcessSetupData`, `sendChildProcessSetupData`.
- **Dependencies:** Used by startup/child-run paths in `qohosjsmain.cpp`.
- **Integration role:** Simple IPC API surface.
- **Risks:** None beyond cpp behavior.
- **Study notes:** Pair with cpp for reliability constraints.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohospermissionshelperimpl.cpp`
- **Purpose:** OHOS-specific implementation of `QOhosPermissionsHelper` using JS-thread app permission APIs.
- **Important symbols/config:** `QOhosPermissionsHelperImpl`, `getFocusedWindowOrNull`, `requestPermissionsFromUserIfNeeded`, `requestPermissionsOnSettingIfNeeded`.
- **Dependencies:** `QOhosAppPermissions`, window-to-ability mapping, thread-safe QObject refs.
- **Integration role:** Bridges Qt permission requests to active ability/window context.
- **Risks:** Asynchronous context lifetime complexity; focused-window lookup failure returns all-false.
- **Study notes:** Trace callbacks to ensure result delivery occurs on Qt thread and context is alive.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohospermissionshelperimpl.h`
- **Purpose:** Exposes singleton getter for permissions helper implementation.
- **Important symbols/config:** `getQOhosPermissionsHelperImpl`.
- **Dependencies:** Installed from Qt thread init in `qohosjsmain.cpp`.
- **Integration role:** Dependency injection point for Qt permissions subsystem.
- **Risks:** Global singleton lifecycle assumptions.
- **Study notes:** Minimal header; behavior in cpp.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohospixelmapconversions.cpp`
- **Purpose:** Bidirectional conversion between Qt `QImage` and OHOS `OH_PixelmapNative`/NAPI pixel maps.
- **Important symbols/config:** `createNativePixelMapFromQImage`, `createQImageFromNativePixelMap`, `createNapiPixelMapFromQImage`, alpha/pixel-format mapping helpers.
- **Dependencies:** ArkUI pixelmap C APIs, `qohosimageformat` mappings, endian handling.
- **Integration role:** Shared imaging bridge for clipboard/screen capture/drag/etc.
- **Risks:** Format/stride/endian edge cases; debug byte logging in `readPixelMapDataAsRgba` can be very noisy.
- **Study notes:** Validate unsupported pixel formats fallback path (defaults to RGBA conversion).

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohospixelmapconversions.h`
- **Purpose:** Declarations for pixelmap conversion utilities.
- **Important symbols/config:** creation/read/wrap helpers and NAPI pixelmap creation.
- **Dependencies:** Consumers in screen capture and other media paths.
- **Integration role:** Public utility surface within plugin.
- **Risks:** Pointer ownership depends on shared_ptr deleter semantics.
- **Study notes:** Use wrapper helpers to avoid release leaks.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformbackingstore.cpp`
- **Purpose:** Raster backing store implementation flushing `QImage` content into OHOS native window buffers, with optional vsync scheduling and dirty-region merge.
- **Important symbols/config:** `QOhosPlatformBackingStore`, nested `QImageView`, `BufferRegionHandler`, `FlushData`, `WindowContextManager`; region transform for OHOS coordinates.
- **Dependencies:** `QOhosSurface`, native window ops, ArkUI vsync requester, Qt window/platform window abstractions.
- **Integration role:** Primary software-rendered window presentation path.
- **Risks:** Multi-window context/state complexity; stale region bookkeeping can cause visual artifacts; fatal abort on format mismatch.
- **Study notes:** Focus on `flush()` -> scheduled flush -> `flushImmediate()` pipeline and region merge behavior per buffer handle.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformbackingstore.h`
- **Purpose:** Declares raster backing-store class and helper nested types.
- **Important symbols/config:** `CreateInfo` (`debugDrawFlushedRegion`, `enableVsync`), context/region manager APIs.
- **Dependencies:** Used by platform integration factory.
- **Integration role:** Interface/contracts for raster path internals.
- **Risks:** Nested ownership graphs can be tricky when resizing/reinitializing.
- **Study notes:** Header structure mirrors cpp pipeline stages.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformbackingstoregl.cpp`
- **Purpose:** Experimental GL-backed `QPlatformBackingStore` implementation using FBO + texture blit between windows.
- **Important symbols/config:** `QOhosPlatformBackingStoreGL`, `tryRecreatePaintDeviceIfNeeded`, `flush`, `beginPaint`, `makeSourceTransform`.
- **Dependencies:** OpenGL context/FBO/blitter APIs, platform window/view geometry and DPR.
- **Integration role:** Optional backing-store alternative toggled via runtime flag in integration.
- **Risks:** Context management and cross-window blits are fragile; minimal error handling; feature appears test/transition-oriented.
- **Study notes:** Compare with raster path to understand why flag-gated rollout exists.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformbackingstoregl.h`
- **Purpose:** Declares factory function for GL backing-store instance.
- **Important symbols/config:** `makeGlOhosPlatformBackingStore`.
- **Dependencies:** Called by `QOhosPlatformIntegration::createPlatformBackingStore`.
- **Integration role:** Injection point for GL path.
- **Risks:** None in header.
- **Study notes:** Behavior fully in cpp.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformclipboard.cpp`
- **Purpose:** OHOS clipboard backend integrating Qt `QPlatformClipboard` with `QOhosClipboardObject`.
- **Important symbols/config:** `m_mimeDataIsOurs`, static `shareInAppOnlyFlagRef`, lazy-fetch on read, `setInAppOnlyPasteboardShareOption`.
- **Dependencies:** `QOhosClipboardObject`, pasteboard notifications, MIME factory behavior.
- **Integration role:** Clipboard read/write path with source tracking and optional in-app-only sharing hint.
- **Risks:** Cache invalidation across processes; share-option static flag is global and reset by hack comment.
- **Study notes:** `mimeData()` fallback logic intentionally retries if previous fetch returned empty due to inactive windows.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformclipboard.h`
- **Purpose:** Clipboard backend class declaration.
- **Important symbols/config:** overrides for `mimeData/setMimeData/supportsMode/ownsMode`, lazy-fetch helper.
- **Dependencies:** Platform integration/ native interface function exposure.
- **Integration role:** Qt platform clipboard implementation contract.
- **Risks:** `ownsMode()` always false may affect ownership semantics expectations.
- **Study notes:** Check interaction with native interface `setInAppOnlyPasteboardShareOption`.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformcursor.cpp`
- **Purpose:** Cursor backend: applies cursor to platform window and reports native pixel cursor position.
- **Important symbols/config:** `changeCursor`, `pos`.
- **Dependencies:** `QOhosPlatformWindow`, high-DPI conversion helpers.
- **Integration role:** Minimal cursor adapter for OHOS windows.
- **Risks:** No-op if window/cursor missing; relies on primary screen for position conversion.
- **Study notes:** Straightforward wrapper.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformcursor.h`
- **Purpose:** Cursor backend declaration.
- **Important symbols/config:** `QOhosPlatformCursor` overrides.
- **Dependencies:** Used by `QOhosPlatformScreen`.
- **Integration role:** Cursor provider class.
- **Risks:** None.
- **Study notes:** Implementation only in cpp.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformdialoghelper.cpp`
- **Purpose:** Dialog helper factory for OHOS theme/dialog integration.
- **Important symbols/config:** `QOhosDialogs::createHelper` returns file dialog helper for `FileDialog`.
- **Dependencies:** `makeQOhosPlatformFileDialogHelper`.
- **Integration role:** Theme-level dialog dispatch.
- **Risks:** Only file dialog supported; others return null.
- **Study notes:** Extend here when adding more native dialogs.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformdialoghelper.h`
- **Purpose:** Declarations for dialog helper factory and file-dialog helper creator.
- **Important symbols/config:** `createHelper`, `makeQOhosPlatformFileDialogHelper`.
- **Dependencies:** platform theme integration.
- **Integration role:** Small factory API.
- **Risks:** None.
- **Study notes:** Mirrors cpp behavior.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformdrag.cpp`
- **Purpose:** Drag-and-drop backend implementation around `QOhosView::startDrag` with event filtering and nested event loop.
- **Important symbols/config:** `QOhosPlatformDragImpl::drag`, `handlePreDrop`, `updateDropAction`, `DragEventFilterObject`.
- **Dependencies:** Input-method event handler, platform integration/window/view, Qt drag APIs.
- **Integration role:** Executes drag gesture flow and returns resolved drop action to Qt.
- **Risks:** Local event loop + broad event filter can affect responsiveness/reentrancy; depends on touched/current window heuristics.
- **Study notes:** Key behavior point is temporary filter blocking keyboard/mouse/wheel events during drag.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformdrag.h`
- **Purpose:** Abstract OHOS drag backend interface + factory.
- **Important symbols/config:** `handlePreDrop`, `updateDropAction`, `makeQOhosPlatformDrag`.
- **Dependencies:** Used by integration capability `drag()`.
- **Integration role:** Encapsulates OHOS-specific drag control hooks.
- **Risks:** None in declaration.
- **Study notes:** Implementation currently single concrete class.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformfiledialoghelper.cpp`
- **Purpose:** Native file dialog helper bridging Qt `QFileDialogOptions` to OHOS document picker APIs.
- **Important symbols/config:** option mapping helpers, `convertQtNameFiltersToOhosStandard`, async result callbacks, `exec/show/hide`.
- **Dependencies:** `QOhosWindowManager`, focus/window ID mapping, event loop, QFileInfo/URL conversions.
- **Integration role:** Provides open/save native picker behavior for Qt file dialogs.
- **Risks:** Cannot programmatically close picker (platform limit); uses event loop; conversion of filter syntax may miss edge cases.
- **Study notes:** Understand result mapping paths for open vs save and selected suffix index handling.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformfontdatabase.cpp`
- **Purpose:** Font database integration using OHOS JS font APIs + fontconfig, including fallback/default font strategy.
- **Important symbols/config:** `setOhosNoUiChildMode`, `registerSystemFonts`, `getInstalledFontPaths`, `defaultFont`.
- **Dependencies:** JS APIs (`@ohos.font`, `@ohos.graphics.text`), fontconfig (`FcConfigAppFontAddDir`), Qt font DB APIs.
- **Integration role:** Populates available fonts and fallback chains for text rendering.
- **Risks:** Heavy async JS collection path; global `ohosNoUiChildMode` disables font discovery in child mode; abort on missing fontconfig config.
- **Study notes:** Default font prefers `"HarmonyOS Sans SC"` if present, otherwise queries JS generic font.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformfontdatabase_p.h`
- **Purpose:** Declaration of OHOS font database subclass of `QFontconfigDatabase`.
- **Important symbols/config:** overrides for `populateFontDatabase`, fallback resolution, `defaultFont`.
- **Dependencies:** used by platform integration.
- **Integration role:** Font backend type definition.
- **Risks:** Private header subject to change.
- **Study notes:** Keep in sync with cpp global mode flag.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformintegration.cpp`
- **Purpose:** Core `QPlatformIntegration` implementation for OHOS: initializes graphics/input/theme/services, capabilities, backing stores, platform windows, and event dispatcher.
- **Important symbols/config:** constructor EGL init, `createPlatformBackingStore`, `hasCapability`, `initialize`, `createPlatformTheme`, `getAvailableDeviceTypes`.
- **Dependencies:** Nearly all OHOS plugin subsystems (screen manager, input handler, drag/clipboard, theme, OpenGL/Vulkan adapters, JS input-device APIs).
- **Integration role:** Central assembly of the platform plugin and policy gate for runtime mode/toggles.
- **Risks:** Startup failure paths abort; behavior branches on no-UI child mode and runtime flags; capability correctness critical for Qt feature paths.
- **Study notes:** Read alongside `qohosjsmain` to connect initialization order and flag propagation.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformintegration.h`
- **Purpose:** Declaration of OHOS platform integration class and exposed policies.
- **Important symbols/config:** `WindowGeometryPersistencePolicy`, theme/clipboard/drag/screen/system-locale APIs.
- **Dependencies:** Qt platform abstraction interfaces + OHOS-specific components.
- **Integration role:** Contract for the plugin’s main integration object.
- **Risks:** Typo in include guard/class comment (`INTERATION`) is cosmetic but could confuse search.
- **Study notes:** Useful map of capabilities owned by integration object.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformnativeinterface.cpp`
- **Purpose:** Exposes native resources/functions through `QPlatformNativeInterface`.
- **Important symbols/config:** Vulkan surface retrieval via `"vkSurface"`; function exports (`tagWindowOrWidgetAsSubWindowOf`, `setInAppOnlyPasteboardShareOption`, `setSurfaceConsumer`).
- **Dependencies:** Platform window/clipboard, optional Vulkan surface creation path.
- **Integration role:** Escape hatch for Qt/native interop consumers.
- **Risks:** Stringly-typed function/resource names; Vulkan path depends on proper window/surface/instance setup.
- **Study notes:** Check function name strings when calling via Qt native interface APIs.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformnativeinterface.h`
- **Purpose:** Declaration of native interface subclass.
- **Important symbols/config:** overrides for `nativeResourceForWindow`, `platformFunction`, `customEvent`.
- **Dependencies:** integrated by `QOhosPlatformIntegration`.
- **Integration role:** Type definition for native extension points.
- **Risks:** None in header.
- **Study notes:** behavior entirely in cpp.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformoffscreensurface.cpp`
- **Purpose:** Offscreen surface wrapper skeleton around EGL surface.
- **Important symbols/config:** constructor stores format/display, obtains config; actual surface creation is commented/HACK.
- **Dependencies:** EGL helpers.
- **Integration role:** Placeholder offscreen surface support.
- **Risks:** `m_surface` often stays `EGL_NO_SURFACE`; destructor calls `eglDestroySurface` unconditionally.
- **Study notes:** Current integration returns `nullptr` for offscreen surfaces, so this likely unused/legacy.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformoffscreensurface.h`
- **Purpose:** Offscreen surface class declaration.
- **Important symbols/config:** `isValid()` based on `m_surface != EGL_NO_SURFACE`.
- **Dependencies:** EGL platform context types.
- **Integration role:** Potential offscreen surface backend.
- **Risks:** Guard name suggests texture-specific legacy naming.
- **Study notes:** Keep aligned with currently disabled create path.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformplugin.cpp`
- **Purpose:** Qt plugin entry for OHOS platform integration (`QPlatformIntegrationPlugin`).
- **Important symbols/config:** metadata file `ohos.json`, `create()` key check for `"ohos"`.
- **Dependencies:** `QOhosPlatformIntegration`.
- **Integration role:** Plugin discovery/instantiation hook.
- **Risks:** Returns raw pointer/null style; standard Qt plugin pattern.
- **Study notes:** Starting point when tracing plugin load.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformscreen.cpp`
- **Purpose:** Screen abstraction for OHOS display info, geometry/DPI/orientation updates, top-level lookup, and window/screen capture.
- **Important symbols/config:** `setDisplayInfo`, `grabWindow`, `getAvailableArea`, permission-checked screen capture via `ohos.permission.CUSTOM_SCREEN_CAPTURE`.
- **Dependencies:** display manager, window proxy registry, pixelmap conversions, app permissions, high-DPI helpers.
- **Integration role:** Connects system display state to Qt screen model and screenshot APIs.
- **Risks:** Async JS/C API capture path complexity; permission-denied returns empty pixmap; DPI change path mutates window geometry for embedded windows.
- **Study notes:** `grabWindow` has two paths: per-window snapshot (`wId!=0`) vs full display capture.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformscreen.h`
- **Purpose:** Declaration of OHOS platform screen class.
- **Important symbols/config:** overrides for geometry/DPI/orientation/cursor/topLevelAt/grabWindow; display info setters.
- **Dependencies:** platform cursor/display info types.
- **Integration role:** Screen backend contract used by screen manager/integration.
- **Risks:** Declares methods (`notifyWindowVisibleAndActivated`, `removeWindow`) not shown here; verify implementation elsewhere if referenced.
- **Study notes:** Header gives complete public surface for display management paths.


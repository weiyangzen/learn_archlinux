# Research: sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmoffscreensurface.cpp

Source group: `group-014599-cc9ffde2f8e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/CMakeLists.txt`
- **Purpose:** Defines the `QWasmIntegrationPlugin` platform plugin build, feature-gated sources, resources, and install/copy support assets.
- **Important symbols/config:** `qt_internal_add_plugin(... OUTPUT_NAME qwasm ...)`, feature switches (`QT_FEATURE_clipboard`, `draganddrop`, `opengl`), defines `QT_EGL_NO_X11`, bundled fonts/resources, support files (`wasm_shell.html`, `qtloader.js`, `asan.js`).
- **Dependencies / integration role:** Links `Qt::Core/Gui` (+private), optionally `Qt::OpenGL`; this file is the composition root for the whole wasm QPA plugin.
- **Risks / study notes:** Asset-copy logic has dual paths (install + build-dir copy) that can drift; runtime behavior depends heavily on compile-time feature flags.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/asan.js`
- **Purpose:** Sets Emscripten ASan runtime options for wasm runs.
- **Important symbols/config:** `Module.ASAN_OPTIONS=...` with `log_path=stdout`, `halt_on_error=0`, strict checks enabled.
- **Dependencies / integration role:** Loaded as support JS beside wasm runtime, affects sanitizer diagnostics at runtime.
- **Risks / study notes:** Non-halting mode can hide fatality during testing; verbose settings may impact performance/noise.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/main.cpp`
- **Purpose:** Plugin entrypoint implementing Qt platform integration factory for `"wasm"`.
- **Important symbols/config:** `QWasmIntegrationPlugin : QPlatformIntegrationPlugin`, `Q_PLUGIN_METADATA(... FILE "wasm.json")`, `create()` returns `new QWasmIntegration` when system is `wasm`.
- **Dependencies / integration role:** Minimal bridge between Qt plugin loader and `QWasmIntegration`.
- **Risks / study notes:** Only exact platform key match creates integration; mismatch yields `nullptr`.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qtloader.js`
- **Purpose:** Primary JS loader API (`qtLoad`) for bootstrapping modularized Emscripten Qt apps.
- **Important symbols/config:** `config.qt.*` contract (entryFunction, environment, preload, qtdir, localFonts, callbacks), custom `instantiateWasm`, `preRun`, `locateFile`, `onExit/onAbort` wrapping, deprecated `QtLoader` compatibility shim.
- **Dependencies / integration role:** Sits between web page config and Emscripten module; prepares FS/env, startup sequencing, exit semantics.
- **Risks / study notes:** Requires exported `ENV`/`FS` for some features; async preload/module race/error handling is complex; compatibility API is deprecated and should be migrated away.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmaccessibility.cpp`
- **Purpose:** Implements wasm accessibility backend by mirroring Qt accessibility tree into DOM/ARIA elements.
- **Important symbols/config:** `QWasmAccessibility`, static singleton, `QT_WASM_ENABLE_ACCESSIBILITY`, `m_elements` map, per-role element creation/update handlers, HTML event bridge back to Qt actions.
- **Dependencies / integration role:** Uses `QPlatformAccessibility`, `QAccessible*`, Emscripten `val`, `QWasmWindow/QWasmScreen`, suspend/resume event dispatch; central a11y adapter between Qt and browser assistive tech.
- **Risks / study notes:** Large role/event matrix has many `TODO` branches and partial coverage; pointer-cast storage in `data-qta11yinterface` is fragile under lifetime changes; known fallthrough bug risk (`handleToolUpdate` case in role switch); DOM focus/parent relinking logic is intricate.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmaccessibility.h`
- **Purpose:** Declares wasm accessibility interface and no-op stub when accessibility is disabled.
- **Important symbols/config:** `QWasmAccessibility` methods for tree management, event handling, DOM sync; `QWasmAccessibilityEnable()` C entry.
- **Dependencies / integration role:** Inherits `QPlatformAccessibility`; typed around `QAccessibleInterface`, `QWindow`, `emscripten::val`.
- **Risks / study notes:** API surface is broad; maintenance burden is high due to many per-role/per-event handlers and DOM helper methods.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmbackingstore.cpp`
- **Purpose:** Raster backing-store implementation that uploads dirty `QImage` regions to browser `ImageData`.
- **Important symbols/config:** `m_image`, `m_dirty`, `m_webImageDataArray`; `flush()` queues compositor updates; `updateTexture()` clips DPR-scaled dirty regions.
- **Dependencies / integration role:** Connects `QPlatformBackingStore` painting to `QWasmCompositor` and `dom::drawImageToWebImageDataArray`.
- **Risks / study notes:** DPR scaling and dirty-region merging are correctness-sensitive; full-width expansion heuristic trades accuracy for speed.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmbackingstore.h`
- **Purpose:** Interface for wasm backing store implementation.
- **Important symbols/config:** Overrides `paintDevice/beginPaint/flush/resize/toImage`; exposes `getUpdatedWebImage`.
- **Dependencies / integration role:** Holds compositor link and Emscripten `val` image buffer.
- **Risks / study notes:** Lifecycle coordination with window/compositor is essential to avoid stale buffers.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmbase64iconstore.cpp`
- **Purpose:** Loads window-control SVG resources and caches base64 strings globally.
- **Important symbols/config:** `Q_GLOBAL_STATIC(Base64IconStore, ...)`, icon enum order maps to resource paths.
- **Dependencies / integration role:** Used by drag/default UI pieces needing inline `data:image/...;base64`.
- **Risks / study notes:** Hard assert on missing resource means packaging issues fail hard.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmbase64iconstore.h`
- **Purpose:** Declares icon cache with enum-indexed retrieval.
- **Important symbols/config:** `IconType` (`Maximize`, `QtLogo`, `Restore`, `X`), `getIcon() -> string_view`.
- **Dependencies / integration role:** Lightweight utility used by wasm window/drag visuals.
- **Risks / study notes:** Enum ordering must stay aligned with storage initialization.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmclipboard.cpp`
- **Purpose:** Implements clipboard integration using modern Clipboard API with legacy event fallback.
- **Important symbols/config:** `m_hasClipboardApi`, `processKeyboard()`, `writeToClipboardApi()`, synthetic Ctrl+C/X/V events, browser `cut/copy/paste` handlers.
- **Dependencies / integration role:** Bridges Qt `QPlatformClipboard` and browser clipboard/dataTransfer behavior; interacts with `QWasmIntegration` and `dom::DataTransfer`.
- **Risks / study notes:** Browser inconsistencies (Safari/execCommand, permissions API) require fallbacks; async promise errors can silently degrade UX.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmclipboard.h`
- **Purpose:** Clipboard class declaration and keyboard-processing contract.
- **Important symbols/config:** `ProcessKeyboardResult` enum to coordinate native/browser handling strategy.
- **Dependencies / integration role:** `QObject + QPlatformClipboard` hybrid with event handlers.
- **Risks / study notes:** Correct interpretation of `ProcessKeyboardResult` is critical in caller logic to avoid duplicate or missing copy/paste.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmcompositor.cpp`
- **Purpose:** Schedules and delivers window update/expose requests, then paints via animation frames.
- **Important symbols/config:** `requestUpdateWindow`, `requestUpdate`, `deliverUpdateRequests`, `m_requestUpdateWindows`, `m_drawCallbackHandle`.
- **Dependencies / integration role:** Uses `QWasmAnimationFrameMultiHandler`, `QWindowSystemInterface`, `QWasmWindow` paint path.
- **Risks / study notes:** Update coalescing and delivery-type matching (`Expose` vs `UpdateRequest`) are subtle and impact rendering correctness.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmcompositor.h`
- **Purpose:** Declares compositor update/paint orchestration APIs.
- **Important symbols/config:** `UpdateRequestDeliveryType`, pending update map keyed by `QWasmWindow*`.
- **Dependencies / integration role:** Owned by `QWasmScreen`, central scheduler for frame production.
- **Risks / study notes:** Header declares methods (`setVisible`, `onScreenDeleting`, etc.) not shown in snippet implementation; worth checking for out-of-line defs elsewhere.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmcssstyle.cpp`
- **Purpose:** Embeds runtime CSS for screen/window decorations, resize handles, a11y helper classes, drag image class.
- **Important symbols/config:** Large `Style` raw string; `createStyleElement(parent)` injects stylesheet into shadow DOM.
- **Dependencies / integration role:** Styles all wasm-managed DOM UI scaffolding generated by screen/window logic.
- **Risks / study notes:** CSS correctness drives hit-testing and resize behavior; typo-prone calc/position rules can break interactions.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmcssstyle.h`
- **Purpose:** Declares CSS style-element factory.
- **Important symbols/config:** `QWasmCSSStyle::createStyleElement(emscripten::val parent)`.
- **Dependencies / integration role:** Called from `QWasmScreen` during shadow DOM setup.
- **Risks / study notes:** Minimal API, but stylesheet lifetime ties to shadow-root lifecycle.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmcursor.cpp`
- **Purpose:** Maps Qt cursors to CSS cursor values, including custom bitmap cursor data URLs.
- **Important symbols/config:** `cursorToCss()`, exhaustive `Qt::CursorShape` switch with static assertion.
- **Dependencies / integration role:** `QWasmCursor::changeCursor()` delegates to `QWasmWindow::setWindowCursor`.
- **Risks / study notes:** Unsupported new Qt cursor enums require updates; base64 bitmap cursor generation can be expensive.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmcursor.h`
- **Purpose:** Declares wasm cursor backend.
- **Important symbols/config:** Override `changeCursor`.
- **Dependencies / integration role:** Plugged into `QWasmScreen::cursor()`.
- **Risks / study notes:** Small, but behavior depends on downstream window DOM application.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmdom.cpp`
- **Purpose:** DOM/data-transfer utilities for drag/drop/clipboard and image copy to browser buffers.
- **Important symbols/config:** `dom::DataTransfer` wrapper, `toMimeDataWithFile` async conversion, `setDataFromMimeData`, `drawImageToWebImageDataArray`, `mapPoint`, CSS-class sync helper.
- **Dependencies / integration role:** Shared utility layer consumed by clipboard, drag, backingstore, and event coordinate mapping.
- **Risks / study notes:** Async file handling and temporary-file lifecycle are delicate; mixed custom encoding (`QB64`) must remain symmetric with decode paths.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmdom.h`
- **Purpose:** Declares DOM helper APIs and `DataTransfer` abstraction.
- **Important symbols/config:** conversion APIs (`toMimeDataWithFile`, preview), drag image/drop effect setters.
- **Dependencies / integration role:** Central header for wasm DOM interop utilities.
- **Risks / study notes:** Callback ownership semantics (`QMimeData*`) must be followed precisely to avoid leaks/use-after-free.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmdrag.cpp`
- **Purpose:** Implements drag-and-drop bridge between Qt drag system and browser native drag events.
- **Important symbols/config:** `QWasmDrag::DragState`, internal `DragImage` generation (pixmap/text/default icon), handlers for drag start/over/drop/enter/leave/end.
- **Dependencies / integration role:** Extends `QSimpleDrag`; coordinates with `QWindowSystemInterface`, `dom::DataTransfer`, `QWasmScreen/QWasmWindow`.
- **Risks / study notes:** Async drop file decode vs event-loop-driven drag state is race-prone; hidden DOM drag-image insertion/removal has browser-specific behavior.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmdrag.h`
- **Purpose:** Declares wasm drag implementation hooks and `QPlatformDrag` override.
- **Important symbols/config:** Native event entrypoints + `drag(QDrag*)`.
- **Dependencies / integration role:** Installed by `QWasmIntegration` when drag/drop feature enabled.
- **Risks / study notes:** Correct sequencing of native handler calls is critical for consistent accepted action state.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmevent.cpp`
- **Purpose:** Normalizes browser events into Qt-friendly event structs.
- **Important symbols/config:** key translation (`webKeyToQtKey`, dead-key logic), modifier mapping with platform-specific ctrl/meta swap, pointer/drag/wheel constructors.
- **Dependencies / integration role:** Foundation types used by wasm window/event dispatch path.
- **Risks / study notes:** Keyboard internationalization and dead-key handling are complex; incorrect mapping can break shortcuts/text input.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmevent.h`
- **Purpose:** Declares typed wasm event wrappers (`KeyEvent`, `MouseEvent`, `PointerEvent`, `DragEvent`, `WheelEvent`).
- **Important symbols/config:** `EventType`, `PointerType`, `DeltaMode`, utility conversion functions for buttons/event types.
- **Dependencies / integration role:** Shared transport structures across wasm input handling.
- **Risks / study notes:** Static conversion assumptions (e.g., button bitfield compatibility) should be revalidated if browser APIs evolve.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmeventdispatcher.cpp`
- **Purpose:** QtGui-side event dispatcher specialization over `QEventDispatcherWasm`.
- **Important symbols/config:** override `sendPostedEvents()` to also call `QWindowSystemInterface::sendWindowSystemEvents`.
- **Dependencies / integration role:** Ensures posted Qt events and window-system events are both pumped.
- **Risks / study notes:** Ordering affects reentrancy and latency of GUI event delivery.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmeventdispatcher.h`
- **Purpose:** Declaration for wasm event dispatcher adapter.
- **Important symbols/config:** subclass of `QEventDispatcherWasm`, override hook.
- **Dependencies / integration role:** Created by `QWasmIntegration::createEventDispatcher`.
- **Risks / study notes:** Minimal surface; behavior mostly inherited from QtCore private dispatcher.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmfiledialoghelper.cpp`
- **Purpose:** Native file dialog helper backed by browser file picker/save picker via wasm local file access APIs.
- **Important symbols/config:** `showFileDialog()`, open/save callbacks, optional blocking `exec()` loop.
- **Dependencies / integration role:** `QPlatformFileDialogHelper` implementation used by wasm theme for `FileDialog`.
- **Risks / study notes:** Many API methods are stubs/no-ops (`setDirectory`, filters, etc.); behavior parity with desktop dialogs is limited.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmfiledialoghelper.h`
- **Purpose:** Declares wasm file dialog helper.
- **Important symbols/config:** overrides dialog helper virtuals; stores `m_selectedFiles` and `m_eventLoop`.
- **Dependencies / integration role:** Instantiated by `QWasmTheme::createPlatformDialogHelper`.
- **Risks / study notes:** `cleanFilterList` declared but not shown in snippet implementation; verify definition exists.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmfontdatabase.cpp`
- **Purpose:** Font database backend: loads bundled DejaVu fonts and optional browser local fonts via Local Font Access API.
- **Important symbols/config:** config from `Module.qt.localFonts` (`requestPermission`, `familiesCollection`, `extraFamilies`), async font blob loading, pending-font refcount notifications.
- **Dependencies / integration role:** Extends `QFreeTypeFontDatabase`; emits `fontDatabaseChanged` when async loads complete.
- **Risks / study notes:** Async counter (`g_pendingFonts`) is global and error-sensitive; typo/unknown config values fall back quietly; permission/API availability varies by browser.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmfontdatabase.h`
- **Purpose:** Declares wasm font database API and local-font loading controls.
- **Important symbols/config:** `FontFamilyLoadSet`, static ref/deref/end functions, overload to populate families from JS array or QStringList.
- **Dependencies / integration role:** Accessed via `QWasmIntegration::fontDatabase`.
- **Risks / study notes:** Header typo in parameter name (`famliies`) is cosmetic but hints at low-level API churn.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasminputcontext.cpp`
- **Purpose:** Input method bridge for text/composition/IME events from browser input APIs to Qt input method events.
- **Important symbols/config:** handlers for `beforeinput/input/composition*`, preedit state (`m_preeditString`, replacement ranges), `updateInputElement()` sync with focused object/hints.
- **Dependencies / integration role:** `QPlatformInputContext` backend, interacts with `QWasmWindow` hidden input element and accessibility mode.
- **Risks / study notes:** Input-type handling is partial with warnings for unsupported types; range math and replace logic are complex and prone to edge-case bugs.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasminputcontext.h`
- **Purpose:** Declares wasm input context interface/state.
- **Important symbols/config:** methods for preedit commit/replace, callbacks for browser events, focus/geometry updates.
- **Dependencies / integration role:** Owned by `QWasmIntegration` unless external input context requested.
- **Risks / study notes:** Public mutable flag `m_ignoreNextInput` is stateful and timing-sensitive.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmintegration.cpp`
- **Purpose:** Core wasm QPA integration implementation (screens, windows, input, clipboard, drag, theme/services, font DB, event dispatcher).
- **Important symbols/config:** singleton `s_instance`; EMSCRIPTEN_BINDINGS exposing screen/font APIs; container-element/screen mapping; resize/DPI handlers; capability declarations.
- **Dependencies / integration role:** Central orchestrator connecting Qt platform abstractions to wasm/browser implementations.
- **Risks / study notes:** Lifecycle complexity is high (screen add/remove, JS callbacks, feature-gated subsystems); assumes module properties are correctly provided by loader (`qtContainerElements`, `qtFontDpi`).

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmintegration.h`
- **Purpose:** Public integration class declaration for wasm platform plugin.
- **Important symbols/config:** overrides for major QPA factory methods; screen/container management APIs; pointers to clipboard/accessibility/font/services/input/drag.
- **Dependencies / integration role:** Shared hub interface referenced across plugin components.
- **Risks / study notes:** Singleton + mutable raw pointers require strict lifetime ordering.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmkeytranslator.cpp`
- **Purpose:** Static mapping tables and helpers for translating web keyboard identifiers to Qt keys.
- **Important symbols/config:** constexpr sorted mapping arrays, dead-key accent mapping tables, `mapWebKeyTextToQtKey`.
- **Dependencies / integration role:** Consumed by event/key processing for keyboard normalization.
- **Risks / study notes:** Mapping completeness is locale-sensitive; adding new keys requires updates in multiple constexpr tables.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmkeytranslator.h`
- **Purpose:** Declares key translation entrypoint.
- **Important symbols/config:** `std::optional<Qt::Key> mapWebKeyTextToQtKey(const char*)`.
- **Dependencies / integration role:** Used by `qwasmevent.cpp`.
- **Risks / study notes:** Only direct key-text mapping API exposed; dead-key composition handled outside.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmoffscreensurface.cpp`
- **Purpose:** Offscreen surface implementation via browser `OffscreenCanvas` if available.
- **Important symbols/config:** allocates OffscreenCanvas, registers under `Module.specialHTMLTargets` with synthetic id.
- **Dependencies / integration role:** Enables GL contexts for offscreen rendering paths.
- **Risks / study notes:** Browser support gaps (notably Safari) produce invalid surfaces; callers must check `isValid()`.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmoffscreensurface.h`
- **Purpose:** Declares offscreen surface wrapper.
- **Important symbols/config:** `id()` accessor for synthetic target, `isValid()` override.
- **Dependencies / integration role:** Used by `QWasmOpenGLContext` to select canvas selector.
- **Risks / study notes:** ID registration/removal symmetry is required to avoid stale `specialHTMLTargets` entries.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmopenglcontext.cpp`
- **Purpose:** WebGL-backed Qt OpenGL context implementation.
- **Important symbols/config:** one-context-per-surface model (`s_contexts`), WebGL attribute setup/fallback (v2->v1), context-lost validity checks, `qtDoNothing` workaround for Emscripten destroy bug.
- **Dependencies / integration role:** Implements `QPlatformOpenGLContext` for wasm windows/offscreen surfaces.
- **Risks / study notes:** Context cannot migrate across surfaces; destroy workaround depends on Emscripten internals; WebGL capability mismatch can fail late.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmopenglcontext.h`
- **Purpose:** Declares wasm OpenGL context backend.
- **Important symbols/config:** overrides make/swap/current/valid/proc resolution and static destroy helpers.
- **Dependencies / integration role:** Instantiated by integration for `QOpenGLContext`.
- **Risks / study notes:** Shared static map must remain coherent with surface lifetimes.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmplatform.cpp`
- **Purpose:** Detects coarse platform type from browser navigator fields.
- **Important symbols/config:** `platform()` static cached probe of `navigator.platform` and `userAgent`.
- **Dependencies / integration role:** Used for modifier mapping and platform behavior tweaks (e.g., Mac shortcuts).
- **Risks / study notes:** UA/platform sniffing is brittle and may misclassify on future browsers.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmplatform.h`
- **Purpose:** Declares platform enum and detection function.
- **Important symbols/config:** `Platform { Generic, MacOS, Windows, Linux, Android, iOS }`.
- **Dependencies / integration role:** Shared by input/event/theme behavior branches.
- **Risks / study notes:** Enum may need expansion as runtime environments diversify.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmscreen.cpp`
- **Purpose:** Represents a Qt screen mapped to a host DOM container/shadow DOM subtree and manages window tree root behavior.
- **Important symbols/config:** shadow DOM setup, injected CSS, compositor ownership, geometry updates via CSS size and element bounds, input devices registration.
- **Dependencies / integration role:** Core screen abstraction bridging QPA screen APIs to DOM layout; parent of wasm windows/compositor.
- **Risks / study notes:** Shadow DOM/container lifecycle is delicate; resize/geometry mapping depends on browser layout APIs and may drift with embedding contexts.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmscreen.h`
- **Purpose:** Declares wasm screen functionality and tree-node interfaces.
- **Important symbols/config:** geometry/dpi/cursor APIs, window traversal (`allWindows`), mapping helpers, resize observer hooks.
- **Dependencies / integration role:** Used by integration/window/compositor/event flow.
- **Risks / study notes:** Multiple inheritance (`QObject`, `QPlatformScreen`, `QWasmWindowTreeNode`) increases coupling complexity.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmservices.cpp`
- **Purpose:** Implements desktop services URL opening via browser `window.open`.
- **Important symbols/config:** `openUrl()` always opens `_blank` and returns true.
- **Dependencies / integration role:** QPA services backend for links.
- **Risks / study notes:** Browser popup blocking/security policies may prevent opening despite returning success.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmservices.h`
- **Purpose:** Declares wasm platform services class.
- **Important symbols/config:** override `openUrl(const QUrl&)`.
- **Dependencies / integration role:** Provided by `QWasmIntegration::services()`.
- **Risks / study notes:** Very thin wrapper; no failure reporting granularity.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmtheme.cpp`
- **Purpose:** WebAssembly platform theme handling: palette, font choices, system preference tracking, native dialog selection.
- **Important symbols/config:** media-query driven `colorScheme/contrast/motion`, callback registration, lazy fusion palette rebuild, file dialog helper creation.
- **Dependencies / integration role:** Implements `QPlatformTheme` behavior aligned with browser preferences and wasm-specific dialog support.
- **Risks / study notes:** Theme updates are synchronous via `QWindowSystemInterface`; media-query coverage is partial by browser and may differ from OS intent.


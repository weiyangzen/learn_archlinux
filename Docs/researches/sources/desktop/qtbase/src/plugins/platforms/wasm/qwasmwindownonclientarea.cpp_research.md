# Research: sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindownonclientarea.cpp

Source group: `group-014600-423ecea43807`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmtheme.h`
- **Purpose:** Declares the WASM platform theme adapter (`QWasmTheme`) for palettes, fonts, color scheme, contrast, motion preferences, and dialog policy.
- **Important symbols/config:** media query constants (`prefers-color-scheme`, `prefers-contrast`, `prefers-reduced-motion`), `registerCallbacks(...)` template wiring JS `matchMedia(...).change` handlers into `QWasmEventHandler` storage.
- **Dependencies:** `QPlatformTheme`, `QPalette`, `QFont`, Emscripten `val`, `qstdweb` event wrappers.
- **Integration role:** Bridges browser user-preference media queries to Qt theme APIs and hint propagation.
- **Risks:** `registerCallbacks` has container-type branching via `if constexpr` and a single-item assert for non-vector containers; misuse can silently break callback registration patterns.
- **Study notes:** Implementation file should confirm how `m_paletteIsDirty`, `requestColorScheme`, and media callback side effects trigger repaint/theme updates.

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindow.cpp`
- **Purpose:** Main WASM `QPlatformWindow` implementation: DOM element creation, event registration, geometry/state management, input translation, and compositor interaction.
- **Important symbols/config:** `m_decoratedWindow/m_window/m_canvas/m_focusHelper/m_inputElement`, `registerEventHandlers()`, `setGeometry()`, `applyWindowState()`, `deliverPointerEvent()`, `processWheel()`, `shutdown()`.
- **Dependencies:** `QWasmCompositor`, `QWasmScreen`, `QWasmBackingStore`, `QWasmWindowTreeNode`, `QWindowSystemInterface`, Emscripten DOM APIs, optional clipboard/drag/accessibility subsystems.
- **Integration role:** Core bridge from browser pointer/keyboard/IME/drag/wheel events to Qt event pipeline; maintains z-order/activation via tree+stack; maps Qt window states to CSS/DOM.
- **Risks:** Complex cross-domain state sync (Qt state vs DOM state) can drift; pointer capture and touch-map lifecycle errors can cause stuck input; fullscreen/maximized sizing depends on late screen geometry refresh; minimized state explicitly unsupported.
- **Study notes:** Trace event acceptance/preventDefault paths, native-handle wrapping path, and modal/transient activation rules when debugging focus or stacking bugs.

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindow.h`
- **Purpose:** Declares `QWasmWindow` API, overrides, and internal state used by `qwasmwindow.cpp`.
- **Important symbols/config:** multiple inheritance (`QPlatformWindow`, `QWasmWindowTreeNode<>`, `QNativeInterface::Private::QWasmWindow`), event handler fields, state fields (`m_state`, `m_flags`, pointer capture, touch map).
- **Dependencies:** same wasm platform modules (`integration`, `screen`, `compositor`, `nonclientarea`, `event`, tree/stack infra).
- **Integration role:** Defines contract surface between Qt’s platform abstraction and wasm backend internals.
- **Risks:** Large mutable state surface increases coupling and regression risk; some members appear legacy/rarely used (`m_wantCapture`, `m_hasTitle`, `m_needsCompositor`, RAF id usage tied to compositor behavior).
- **Study notes:** Good map for locating behavior quickly (geometry/state/input/non-client methods grouped clearly).

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindownonclientarea.cpp`
- **Purpose:** Implements custom non-client UI in DOM: title bar buttons, drag-to-move, edge/corner resizing.
- **Important symbols/config:** `WebImageButton`, `Resizer::ResizerElement`, `ResizeConstraints`, `TitleBar`, `NonClientArea::updateResizability()`.
- **Dependencies:** `qstdweb::EventCallback`, `qwasmdom`, `QWasmWindow`, `QWindowSystemInterface`, base64 icon store.
- **Integration role:** Emulates desktop window chrome behavior in browser-rendered windows and forwards interaction back to `QWasmWindow`.
- **Risks:** Pointer capture handling is central; missed release/incorrect id handling can lock drag/resize. Constraint math depends on parent/container DOM rect correctness.
- **Study notes:** Follow `onNonClientEvent()` forwarding path to see how non-client interactions still produce Qt mouse semantics.

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindownonclientarea.h`
- **Purpose:** Declares non-client area helper classes and resize/titlebar abstractions.
- **Important symbols/config:** `NonClientArea`, `WebImageButton::Callbacks`, `ResizeConstraints`, `Resizer`, `TitleBar`, edge-to-CSS mapping (`cssClassNameForEdges`).
- **Dependencies:** Qt geometry/types, Emscripten `val`, `qstdweb::EventCallback`.
- **Integration role:** Encapsulates browser DOM widgets used by `QWasmWindow` for window decorations.
- **Risks:** Callback ownership/move-only semantics are intentional; misuse could leave interactive elements without handlers.
- **Study notes:** Header is a useful ownership/lifetime guide (which object owns event callbacks and DOM elements).

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindowstack.h`
- **Purpose:** Declares generic z-order stack model with priority regions (bottom/regular/top) plus transient-parent-aware placement.
- **Important symbols/config:** `PositionPreference` enum, `pushWindow/removeWindow/raise/lower/windowPositionPreferenceChanged`, top-window callback.
- **Dependencies:** Qt containers (`QList`), window interface assumptions (`transientParent`, `windowFlags`, `isModal`).
- **Integration role:** Backend-independent ordering primitive used by wasm window tree for layering and activation behavior.
- **Risks:** Correctness depends on invariants across iterator partitions (`m_regularWindowsBegin`, `m_alwaysOnTopWindowsBegin`).
- **Study notes:** Real behavior is in `.inc`; this file defines the ordering contract and required `Window` interface.

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindowstack.inc`
- **Purpose:** Implements stack algorithms for insertion, removal, raise/lower, and preference transitions.
- **Important symbols/config:** `invariant()`, recursive `raiseImpl/lowerImpl` handling transient children, `getWindowPositionPreference(...)`.
- **Dependencies:** STL rotate/find/transform patterns + Qt list iterators.
- **Integration role:** Enforces dynamic z-order rules that `QWasmWindowTreeNode` translates into CSS `z-index`.
- **Risks:** Iterator-region math is subtle; incorrect distance updates can corrupt partition boundaries. Recursive raise/lower on transient descendants may amplify complexity in deep trees.
- **Study notes:** Good candidate for focused unit tests around boundary moves and transient-parent missing cases (`qWarning` fallback path).

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindowtreenode.cpp`
- **Purpose:** Defines static active-index counter storage.
- **Important symbols/config:** `uint64_t QWasmWindowTreeNodeBase::s_nextActiveIndex`.
- **Dependencies:** tree node header only.
- **Integration role:** Global monotonic activation ordering shared by all tree nodes/windows.
- **Risks:** Global mutable counter is process-wide; wraparound is theoretical but practically distant.
- **Study notes:** Activation recency logic lives in `.inc`; this file only anchors static storage.

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindowtreenode.h`
- **Purpose:** Declares tree node abstraction combining parent/child hierarchy, stacking, activation, and z-order callbacks.
- **Important symbols/config:** `QWasmWindowTreeNodeChangeType`, `onParentChanged`, `onSubtreeChanged`, `setAsActiveNode`, `bringToTop/sendToBottom`, `m_childStack`, `m_activeIndex`.
- **Dependencies:** `QWasmWindowStack`, QVariant, forward-declared Emscripten val.
- **Integration role:** Structural layer above stack: manages hierarchy and propagation to ancestors.
- **Risks:** Template + virtual mix increases conceptual load; callers must ensure consistent parent-child transitions.
- **Study notes:** Read with `.inc` to understand activation propagation and insertion side effects.

### `sources/desktop/qtbase/src/plugins/platforms/wasm/qwasmwindowtreenode.inc`
- **Purpose:** Implements parent-change bookkeeping, subtree notifications, active-node propagation, and z-order assignment.
- **Important symbols/config:** auto-activation on insertion unless tooltip/popup or `_q_showWithoutActivating`; `onTopWindowChanged()` assigns increasing z from base `3`.
- **Dependencies:** parent stack operations and window activation hooks.
- **Integration role:** Connects structural mutations to runtime behavior (focus, active flags, z-order updates).
- **Risks:** Auto-activation policy may have edge cases for special window types/custom properties; recursive `setAsActiveNode` depends on stable parent chains.
- **Study notes:** Key file for debugging “window appears but wrong active/z-order” issues.

### `sources/desktop/qtbase/src/plugins/platforms/wasm/wasm.json`
- **Purpose:** Plugin metadata key registration.
- **Important symbols/config:** `"Keys": ["wasm"]`.
- **Dependencies:** Qt plugin loader metadata conventions.
- **Integration role:** Allows Qt to resolve/select this platform plugin by key.
- **Risks:** Minimal; incorrect key would break plugin discovery.
- **Study notes:** Pure declarative metadata.

### `sources/desktop/qtbase/src/plugins/platforms/wasm/wasm_shell.html`
- **Purpose:** HTML shell template for Qt WASM app bootstrap/loading UI.
- **Important symbols/config:** placeholders `@APPNAME@`, `@APPEXPORTNAME@`, `@PRELOAD@`; `qtLoad(...)`; spinner/screen toggling; `containerElements: [screen]`.
- **Dependencies:** generated app JS (`@APPNAME@.js`) and `qtloader.js`.
- **Integration role:** Runtime entrypoint page wiring Qt loader callbacks (`onLoaded`, `onExit`) to visible UI state.
- **Risks:** Template typo risk in substitutions; JS error path logs only to console; viewport meta and CSS choices strongly affect input scaling/mobile behavior.
- **Study notes:** Check generated output after substitution when diagnosing startup/blank-screen issues.


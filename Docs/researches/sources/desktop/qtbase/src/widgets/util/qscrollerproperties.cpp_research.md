# Research: sources/desktop/qtbase/src/widgets/util/qscrollerproperties.cpp

Source group: `group-014855-c0106a7ff402`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/util/qcolormap.cpp`
- **Purpose:** Deprecated `QColormap` implementation (guarded by `QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)`) mapping `QColor` to device pixel values and back.
- **Important symbols/config:** `QColormapPrivate` (refcounted singleton-like `screenMap`), `initialize()/cleanup()`, mode/depth detection from `QGuiApplication::primaryScreen()`, 16-bit conversion helpers (`qt_convRgbTo16`, `qt_conv16ToRgb`), direct-mode pixel packing for 24/32-bit.
- **Dependencies:** `QGuiApplication`, `QScreen`, `QColor`, `QMutex`, atomic refcount helpers.
- **Integration role:** Legacy compatibility layer for color depth-aware pixel conversion in Qt Widgets.
- **Risks:** Global static lifecycle + manual refcount can be fragile; indexed/gray paths are mostly stubbed (`pixel()` returns `0`, `colormap()` empty), so behavior is incomplete for non-direct modes.

### `sources/desktop/qtbase/src/widgets/util/qcolormap.h`
- **Purpose:** Public deprecated API declaration for `QColormap`.
- **Important symbols/config:** `Mode { Direct, Indexed, Gray }`, `instance()`, `pixel()`, `colorAt()`, `size()/depth()/mode()`, deprecation and removal guard macros.
- **Dependencies:** QtWidgets export macros, QtGui RGB/window defs, QtCore atomics/list.
- **Integration role:** Header exposed to legacy consumers; implementation hidden via `QColormapPrivate *d`.
- **Risks:** API is intentionally aging out; consumers should plan migration away from it.

### `sources/desktop/qtbase/src/widgets/util/qcolormap.qdoc`
- **Purpose:** Documentation for deprecated `QColormap`.
- **Important symbols/config:** Describes mode semantics and expected behavior for `size()`, `pixel()`, `colorAt()`, `colormap()`, `initialize()/cleanup()`.
- **Dependencies:** Qt doc system (`qdoc` comments).
- **Integration role:** Defines user-facing contract, including direct/indexed/gray interpretation.
- **Risks:** Docs imply broader indexed/gray behavior than current code paths implement in practice.

### `sources/desktop/qtbase/src/widgets/util/qcompleter.cpp`
- **Purpose:** Full `QCompleter` behavior: matching engine, proxy completion model, popup/inline UX, event filtering, tree/file-path completion.
- **Important symbols/config:** `QCompletionModel`, `QCompletionEngine` plus `QSortedModelEngine`/`QUnsortedModelEngine`, cache with size trimming (~1MB), `filterMode`, `caseSensitivity`, `modelSorting`, `CompletionMode`, filesystem-specific logic behind `QT_CONFIG(filesystemmodel)`.
- **Dependencies:** Model/view stack (`QAbstractItemModel`, `QAbstractProxyModel`, views/selection), optional `QFileSystemModel`, event system, Wayland native interface branches.
- **Integration role:** Core autocomplete facility reused by widgets like `QLineEdit`/`QComboBox`; wraps arbitrary models and handles both flat and hierarchical completion.
- **Risks:** Performance sensitive (`completionCount()` forces full scan), many behavioral branches by mode/platform/config, and event-filter complexity can cause subtle focus/navigation regressions.

### `sources/desktop/qtbase/src/widgets/util/qcompleter.h`
- **Purpose:** Public API for completer configuration and usage.
- **Important symbols/config:** Properties for prefix/sorting/filter/mode/column/role/maxVisible/case/wrap; signals `activated`/`highlighted`; virtual `pathFromIndex()` and `splitPath()` extension points.
- **Dependencies:** QObject/property system, item model abstractions, Qt config gate `QT_REQUIRE_CONFIG(completer)`.
- **Integration role:** Stable user-facing surface for attaching completion to widgets and custom models.
- **Risks:** Misconfigured `filterMode` or sorting assumptions can silently degrade behavior/performance.

### `sources/desktop/qtbase/src/widgets/util/qcompleter_p.h`
- **Purpose:** Private internals for completer engine/model/delegate.
- **Important symbols/config:** `QCompleterPrivate`, `QIndexMapper`, `QMatchData`, engine/cache classes, `QCompletionModel`, custom delegate highlighting current row.
- **Dependencies:** Private Qt headers (`qobject_p`, `qabstractproxymodel_p`), widgets/model-view internals.
- **Integration role:** Implements matching/caching mechanics hidden from public ABI.
- **Risks:** Private API can change anytime; cache keyed by `QModelIndex`/strings requires careful invalidation correctness.

### `sources/desktop/qtbase/src/widgets/util/qflickgesture.cpp`
- **Purpose:** Internal gesture recognizer that translates mouse/touch streams into scroller input and gesture states.
- **Important symbols/config:** `PressDelayHandler` (delays/replays mouse press/release), `QFlickGesture`, `QFlickGestureRecognizer::recognize()`, support for widget + optional graphics view events, active-scroller priority checks.
- **Dependencies:** `QScroller`, gesture framework, event types, pointing devices; conditional graphics view and gesture config.
- **Integration role:** Bridge between raw input and kinetic scrolling (`QScroller::handleInput`), including event consumption strategy.
- **Risks:** Synthetic event injection and grab/ungrab workarounds are delicate; incorrect sequencing can break widget pressed/released state consistency.

### `sources/desktop/qtbase/src/widgets/util/qflickgesture_p.h`
- **Purpose:** Private declarations for internal flick gesture and recognizer.
- **Important symbols/config:** `QFlickGesturePrivate` holds receiver/scroller/button/mac wheel flag; recognizer stores configured trigger button (`NoButton` means touch).
- **Dependencies:** Gesture private API, scroller API, Qt config `QT_NO_GESTURES`.
- **Integration role:** Internal contract used by `QScroller::grabGesture`.
- **Risks:** Private header; behavior can shift across Qt versions without source compatibility guarantees.

### `sources/desktop/qtbase/src/widgets/util/qscroller.cpp`
- **Purpose:** Kinetic scrolling engine/state machine, gesture hookup, segment-based motion/overshoot/snap computation, and event emission (`QScrollPrepareEvent`, `QScrollEvent`).
- **Important symbols/config:** Global scroller registries (`qt_allScrollers`, `qt_activeScrollers`), state handlers (`Pressed/Dragging/Scrolling/Inactive`), segment queues, overshoot policies, snap APIs, `QScrollTimer` animation driver.
- **Dependencies:** `QScrollerProperties`(+private), gesture recognizer (`QFlickGestureRecognizer`), QWidget/GraphicsView, animation/timing classes.
- **Integration role:** Central runtime for touch/mouse flicking behavior across Qt Widgets targets.
- **Risks:** Complex physics/state transitions and multiple coordinate spaces are regression-prone; relies on target handling of prepare/scroll events and correct DPI/screen data.

### `sources/desktop/qtbase/src/widgets/util/qscroller.h`
- **Purpose:** Public API for kinetic scrolling control and gesture registration.
- **Important symbols/config:** `State`, `ScrollerGestureType`, `Input`; static per-target scroller access; `grabGesture` API; movement controls (`scrollTo`, `ensureVisible`, snapping).
- **Dependencies:** QObject, QPointF, `QScrollerProperties`, compile-time `QT_REQUIRE_CONFIG(scroller)`.
- **Integration role:** Entry point apps/widgets use to enable and tune inertial scrolling.
- **Risks:** Misuse of `handleInput` timestamps/coords or gesture registration can produce erratic scroll behavior.

### `sources/desktop/qtbase/src/widgets/util/qscroller_p.h`
- **Purpose:** Private scroller implementation details and state storage.
- **Important symbols/config:** `QScrollerPrivate`, `ScrollSegment`, handler methods for each state/input pair, segment creation/recalc helpers, snap calculations, frame-rate skip.
- **Dependencies:** Private properties header, optional animation and gesture internals.
- **Integration role:** Holds physics/runtime internals behind public `QScroller`.
- **Risks:** Large mutable state surface; invariants (segments, overshoot, content ranges) must remain consistent to avoid visual/logic glitches.

### `sources/desktop/qtbase/src/widgets/util/qscrollerproperties.cpp`
- **Purpose:** Implements `QScrollerProperties` storage, defaults, metric get/set, equality, and process-wide default override.
- **Important symbols/config:** `QScrollerPropertiesPrivate::defaults()`, `userDefaults/systemDefaults`, metric conversions via `QVariant`, meta-type registration for enums.
- **Dependencies:** Qt core/meta-type, easing curves, private properties struct.
- **Integration role:** Parameter source consumed by `QScroller` physics and gesture timing.
- **Risks:** Global mutable defaults are process-wide and not retroactive to existing instances; invalid metric values can materially alter UX.

### `sources/desktop/qtbase/src/widgets/util/qscrollerproperties.h`
- **Purpose:** Public declaration of scroll tuning API.
- **Important symbols/config:** Enums `OvershootPolicy`, `FrameRates`, `ScrollMetric`; `scrollMetric()/setScrollMetric()`, static default setters.
- **Dependencies:** QVariant/metatype, QtWidgets export/config.
- **Integration role:** Public customization interface for kinetic scrolling behavior.
- **Risks:** Metric semantics are subtle (physical units, curve interactions); wrong combinations can feel non-native.

### `sources/desktop/qtbase/src/widgets/util/qscrollerproperties_p.h`
- **Purpose:** Private POD-like storage for all scroller parameters.
- **Important symbols/config:** Fields for delays, thresholds, velocities, overshoot, snapping, frame rate; `defaults()` and equality.
- **Dependencies:** QEasingCurve and public properties enums.
- **Integration role:** Backing data object used by both `QScrollerProperties` and `QScrollerPrivate`.
- **Risks:** No validation at struct level; correctness depends on higher-layer clamping/usage.

### `sources/desktop/qtbase/src/widgets/util/qsystemtrayicon.cpp`
- **Purpose:** High-level `QSystemTrayIcon` API implementation plus fallback balloon widget (`QBalloonTip`) and QPA hookups.
- **Important symbols/config:** `setVisible` install/remove flow, context menu wiring, `showMessage()` overloads, activation/messageClicked signal forwarding, optional menu/label/pushbutton features.
- **Dependencies:** QPA tray interface, widget classes for fallback balloon UI, style/icons, High DPI helpers.
- **Integration role:** Cross-platform tray abstraction with shared behavior; delegates platform specifics to private backends.
- **Risks:** Platform behavior differences (activation reasons, message display support) and tooltip/message constraints can cause inconsistent UX.

### `sources/desktop/qtbase/src/widgets/util/qsystemtrayicon.h`
- **Purpose:** Public system tray icon API.
- **Important symbols/config:** Properties `toolTip`, `icon`, `visible`; `ActivationReason`, `MessageIcon`; availability/support queries and message display slots.
- **Dependencies:** QObject, QIcon, optional menu support, compile guard `QT_NO_SYSTEMTRAYICON`.
- **Integration role:** App-facing entry for tray icon lifecycle and notifications.
- **Risks:** APIs succeed only when tray backend exists and user/system policies permit notifications.

### `sources/desktop/qtbase/src/widgets/util/qsystemtrayicon_p.h`
- **Purpose:** Private tray internals and fallback balloon-tip class declarations.
- **Important symbols/config:** `QSystemTrayIconPrivate` with `qpa_sys`, `sys` fallback pointer, watcher, install/update/remove helpers; `QBalloonTip` widget methods.
- **Dependencies:** private QObject internals, QPA tray types, widget classes.
- **Integration role:** Shared internal abstraction across QPA-only and X11 fallback implementations.
- **Risks:** Dual-path backend logic increases maintenance burden; ownership/lifetime across `QPointer` and manual deletes must stay consistent.

### `sources/desktop/qtbase/src/widgets/util/qsystemtrayicon_qpa.cpp`
- **Purpose:** Generic QPA-backed implementation for tray private methods.
- **Important symbols/config:** Theme-created `QPlatformSystemTrayIcon`, `install_sys_qpa/remove_sys_qpa`, geometry conversion via `QHighDpi::fromNativePixels`, message/menu/icon/toolTip forwarding.
- **Dependencies:** `QGuiApplicationPrivate::platformTheme()`, QPA interfaces, optional menu support.
- **Integration role:** Preferred backend on platforms/plugins that provide native tray integration.
- **Risks:** Behavior depends heavily on platform plugin quality/capabilities; runtime availability checks may differ from actual UX guarantees.

### `sources/desktop/qtbase/src/widgets/util/qsystemtrayicon_x11.cpp`
- **Purpose:** X11-specific fallback implementation when no QPA tray is available, including legacy tray window discovery and custom tray widget.
- **Important symbols/config:** `locateSystemTray()` via native resource `"traywindow"`, `QSystemTrayIconSys` widget event/paint handling, `QSystemTrayWatcher` for tray window changes, fallback `QBalloonTip` usage.
- **Dependencies:** XCB/native interface resources, QWidget-based painting/events, optional menu/tooltip/wheel support.
- **Integration role:** Ensures tray functionality on X11 environments lacking full QPA tray support.
- **Risks:** Platform-specific assumptions and signal-by-string connection to plugin internals are brittle; fallback paths can diverge from modern desktop behavior.

### `sources/desktop/qtbase/src/widgets/util/qundogroup.h`
- **Purpose:** Thin forwarding header exposing `QUndoGroup` from `QtGui`.
- **Important symbols/config:** Includes `<QtGui/QUndoGroup>`; no local API.
- **Dependencies:** QtGui module.
- **Integration role:** Maintains include compatibility from QtWidgets path.
- **Risks:** Minimal; purely a compatibility shim.

### `sources/desktop/qtbase/src/widgets/util/qundostack.h`
- **Purpose:** Thin forwarding header exposing `QUndoStack` from `QtGui`.
- **Important symbols/config:** Includes `<QtGui/QUndoStack>`; no local implementation.
- **Dependencies:** QtGui module.
- **Integration role:** Include-path compatibility shim.
- **Risks:** Minimal; wrapper only.

### `sources/desktop/qtbase/src/widgets/util/qundoview.cpp`
- **Purpose:** Implements `QUndoView` list widget and internal `QUndoModel` that mirrors `QUndoStack` state.
- **Important symbols/config:** `QUndoModel` maps row 0 to empty state label, later rows to command texts; selection change drives `QUndoStack::setIndex`; optional `QUndoGroup` binding updates active stack.
- **Dependencies:** `QListView`, `QAbstractItemModel`, `QItemSelectionModel`, `QUndoStack`, optional `QUndoGroup`.
- **Integration role:** UI visualization/controller for undo history navigation.
- **Risks:** `beginResetModel()/endResetModel()` on every stack change is simple but coarse; typo field name `m_emty_label` is harmless but notable for maintainability.

### `sources/desktop/qtbase/src/widgets/util/qundoview.h`
- **Purpose:** Public API for undo history view widget.
- **Important symbols/config:** Constructors for stack/group, properties `emptyLabel` and `cleanIcon`, slots `setStack`/`setGroup`.
- **Dependencies:** `QListView`, optional `QUndoGroup`, `QUndoStack`, `QIcon`.
- **Integration role:** User-facing widget in Widgets module for undo/redo stacks.
- **Risks:** Behavior depends on connected stack/group lifetimes and active-stack changes; no additional guardrails beyond model logic.


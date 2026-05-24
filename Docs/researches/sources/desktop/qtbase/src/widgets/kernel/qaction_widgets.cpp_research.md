# Research: sources/desktop/qtbase/src/widgets/kernel/qaction_widgets.cpp

Source group: `group-014844-2611876f685e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/kernel/qaction.h`
- **Purpose:** Widgets-layer shim header that re-exports `QAction` from `QtGui` for source compatibility in `QtWidgets`.
- **Important symbols/config:** Includes `<QtGui/QAction>` only; no new declarations.
- **Dependencies:** `QtGui` action API.
- **Integration role:** Lets widgets code include `qaction.h` while actual class ownership stays in `QtGui`.
- **Risks:** Low local risk; potential confusion about module ownership when tracing behavior (implementation is not here).
- **Study notes:** Treat as compatibility wrapper, not an implementation point.

### `sources/desktop/qtbase/src/widgets/kernel/qaction_widgets.cpp`
- **Purpose:** Widgets-specific `QActionPrivate` behavior (`QtWidgetsActionPrivate`) and hookup into `QApplicationPrivate`.
- **Important symbols/config:** `QApplicationPrivate::createActionPrivate()`, `QtWidgetsActionPrivate::destroy()`, `contextMatcher()`, `menu()/setMenu()` under `QT_CONFIG(menu)`.
- **Dependencies:** `QApplicationPrivate`, `QWidget`, optional `QGraphicsWidget`, optional `QMenu` internals, `QShortcutMap`.
- **Integration role:** Bridges generic action core (`QtGui`) to widget association cleanup, widget shortcut context matching, and menu override-action wiring.
- **Risks:** Lifetime/order sensitivity in `destroy()` when removing actions from associated objects; runtime type assumptions guarded by `Q_ASSERT_X` in `setMenu()`.
- **Study notes:** Key place for “why actions behave differently in widgets apps vs gui-only apps.”

### `sources/desktop/qtbase/src/widgets/kernel/qaction_widgets_p.h`
- **Purpose:** Private declaration of `QtWidgetsActionPrivate`, extending `QActionPrivate`.
- **Important symbols/config:** `destroy()` override, `contextMatcher()` override (`QT_CONFIG(shortcut)`), `QPointer<QMenu> m_menu` and menu overrides (`QT_CONFIG(menu)`).
- **Dependencies:** `QtGui/private/qaction_p.h`, optional `QtWidgets/qmenu.h`, `QPointer`.
- **Integration role:** Declares widget-specific private action contract consumed by `qaction_widgets.cpp`.
- **Risks:** Private API volatility (explicit warning); direct dependency on private headers increases refactor fragility.
- **Study notes:** Good map of feature-gated action extensions in widgets builds.

### `sources/desktop/qtbase/src/widgets/kernel/qactiongroup.h`
- **Purpose:** Widgets-layer shim header re-exporting `QActionGroup` from `QtGui`.
- **Important symbols/config:** Includes `<QtGui/QActionGroup>` only.
- **Dependencies:** `QtGui` action-group API.
- **Integration role:** Compatibility include point for widgets code.
- **Risks:** Same as `qaction.h`: behavior is elsewhere.
- **Study notes:** Not an implementation file; avoid spending debugging time here.

### `sources/desktop/qtbase/src/widgets/kernel/qapplication.cpp`
- **Purpose:** Core `QApplication` runtime for `QtWidgets`: startup/shutdown, global style/palette/font state, widget event dispatch, focus/activation, popup/modality, input routing, touch/gesture, drag/drop, tooltip timing.
- **Important symbols/config:** `QApplicationPrivate::init()/initialize()/~QApplication`, `notify()`, `event()`, `compressEvent()`, `setStyle()/style()`, `setPalette()/setFont()`, `setActiveWindow()`, `dispatchEnterLeave()`, popup grab helpers, touch translation helpers; many `QT_CONFIG(...)` gates (`graphicsview`, `style_stylesheet`, `draganddrop`, `wheelevent`, `tooltip`, `gestures`, etc.).
- **Dependencies:** Very broad: `QtCore` event loop/timers/threading, `QtGui` windows/input/style hints/platform theme, `QtWidgets` widget/layout/style classes, QPA/private internals, optional module-private helpers.
- **Integration role:** Central coordinator between platform events (`QGuiApplicationPrivate`) and widget semantics (propagation, style polish, palette/font propagation, modality rules, popup grabs, synthetic enter/leave).
- **Risks:** High complexity and state coupling (`static` globals, focus/popup/modal stacks, accepted-state propagation); subtle regressions likely in event ordering, spontaneous vs synthesized events, or cleanup ordering at shutdown.
- **Study notes:** Read by concern slices, not top-to-bottom: startup, notify path, mouse/wheel/touch paths, style/palette/font mutation, popup/modal control. Track `QTBUG` comments for known edge-case zones.

### `sources/desktop/qtbase/src/widgets/kernel/qapplication.h`
- **Purpose:** Public `QApplication` API definition for widget apps.
- **Important symbols/config:** `qApp` macro cast, properties (`cursorFlashTime`, `doubleClickInterval`, `styleSheet`, etc.), static global-access APIs (`style`, `palette`, `font`, widget queries), event overrides (`notify`, `event`, deprecated `compressEvent` pre-Qt7), `focusChanged` signal.
- **Dependencies:** `QGuiApplication` base and widget-facing types (`QWidget`, `QStyle`, palettes/fonts/events).
- **Integration role:** Declares the public contract implemented mainly in `qapplication.cpp` and backed by `QApplicationPrivate`.
- **Risks:** API surface is large and mostly global/static; misuse can cause app-wide side effects.
- **Study notes:** Use alongside `qapplication_p.h` to map public API to private machinery.

### `sources/desktop/qtbase/src/widgets/kernel/qapplication_p.h`
- **Purpose:** Private backend definition for `QApplication`.
- **Important symbols/config:** Global static state (`app_style`, `focus_widget`, `widgetPalettes`, `enabledAnimations`, etc.), event helpers (`notify_helper`, `pickMouseReceiver`, `sendMouseEvent`), modality/popup/focus utilities, touch translation functions, factory hooks (`createActionPrivate`, `createShortcutPrivate`).
- **Dependencies:** `QGuiApplicationPrivate`, widgets/private infra, QPA internals, optional gestures/dragdrop.
- **Integration role:** Internal control plane that `qapplication.cpp` uses to implement behavior and feature-gated platform/widget glue.
- **Risks:** Private-state heavy design; ordering and reentrancy bugs are possible if invariants break.
- **Study notes:** This header is the best index of `QApplication` internal subsystems.

### `sources/desktop/qtbase/src/widgets/kernel/qboxlayout.cpp`
- **Purpose:** Implementation of `QBoxLayout`, `QHBoxLayout`, `QVBoxLayout` geometry management.
- **Important symbols/config:** `QBoxLayoutPrivate`, `QBoxLayoutItem`, `setupGeom()`, `calcHfw()`, `effectiveMargins()` (macOS-specific adjustments), `setGeometry()`, insert/add/stretch APIs, direction flipping and spacer “magic” handling.
- **Dependencies:** `QLayout` framework, layout engine (`qGeomCalc` via `qlayoutengine_p.h`), `QStyle` spacing queries, widget size policy/geometry.
- **Integration role:** Converts child item constraints/stretch/spacing into final positions and sizes; ties style-driven spacing and layout-direction (RTL/LTR) behavior to widget geometry.
- **Risks:** Geometry math is sensitive to direction changes, hidden items, HFW caching, and spacer transformations; regressions can appear as subtle layout drift.
- **Study notes:** Core algorithm lives in `setupGeom()` + `setGeometry()`; inspect cache invalidation (`dirty`, `hfwWidth`) when debugging stale layouts.

### `sources/desktop/qtbase/src/widgets/kernel/qboxlayout.h`
- **Purpose:** Public API for box layouts and horizontal/vertical convenience subclasses.
- **Important symbols/config:** `QBoxLayout::Direction`, add/insert/stretch APIs, geometry overrides (`sizeHint`, `setGeometry`, `hasHeightForWidth`), `QHBoxLayout`/`QVBoxLayout` thin wrappers.
- **Dependencies:** `QLayout` and widget layout item types.
- **Integration role:** Exposes high-level layout construction while delegating computation to `qboxlayout.cpp`.
- **Risks:** API allows many mutation paths (insert/take/stretch/direction) that depend on correct invalidation semantics.
- **Study notes:** Pair with `qboxlayout.cpp` for behavior; header alone describes capabilities, not policy details.


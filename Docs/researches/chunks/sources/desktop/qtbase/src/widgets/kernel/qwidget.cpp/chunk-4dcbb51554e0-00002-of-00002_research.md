## `sources/desktop/qtbase/src/widgets/kernel/qwidget.cpp` (CHUNK `chunk-4dcbb51554e0-00002-of-00002`)

### Purpose
This chunk implements most of QWidget’s runtime behavior: visibility/show-hide lifecycle, event dispatch, geometry/layout updates, parenting/reparenting, painting/update scheduling, input/IM handling, stacking, native window bridging, and focus-chain maintenance.

### Important Symbols / Configuration
- Visibility + lifecycle:
  - `QWidget::show/hide/setVisible`, `QWidgetPrivate::setVisible/show_helper/show_sys/hide_helper/hide_sys`
  - `QWidgetPrivate::handleClose`, `QWidgetPrivate::close`
  - Child propagation: `showChildren`, `hideChildren`
- Event router:
  - `QWidget::event(QEvent*)` large switch handling mouse/key/tablet/touch/IM/paint/move/resize/context menu/drag-drop/window state/theme/etc.
  - Default virtual handlers (`mousePressEvent`, `paintEvent`, `closeEvent`, etc.) mostly ignore/accept defaults.
- Geometry/layout:
  - `adjustSize`, `sizeHint`, `minimumSizeHint`, `updateGeometry_helper`, `setLayout/takeLayout`, `setSizePolicy`
- Parenting/window flags:
  - `setParent(...)`, `setWindowFlags/setWindowFlag`, `QWidgetPrivate::setParent_sys`
  - Reparenting native windows: `reparentWidgetWindows`, `reparentWidgetWindowChildren`
  - RHI/texture-window transitions during reparent
- Paint/update pipeline:
  - `repaint(...)` (immediate via repaint manager `UpdateNow`)
  - `update(...)` (deferred; posts `QUpdateLaterEvent` if in paint event)
  - `setBackingStore`, `backingStore`
- Attributes:
  - `setAttribute`, `testAttribute_helper`, `setAttribute_internal`
  - Handles many `Qt::WA_*` side effects (drops, native window, modality, translucency, IM, etc.)
- Input/focus/grabs:
  - IM: `inputMethodEvent`, `inputMethodQuery`, `setInputMethodHints`, `updateMicroFocus`
  - Mouse/keyboard grabs: `grabMouse/releaseMouse`, `grabKeyboard/releaseKeyboard`
  - Focus chain internals: `removeFromFocusChain`, `insertIntoFocusChain`, `takeFromFocusChain`, consistency checks
- Compile-time gates used heavily:
  - `QT_CONFIG(graphicsview|accessibility|draganddrop|tooltip|whatsthis|wheelevent|tabletevent|im|opengles2|xcb)`
  - Platform branches: `Q_OS_MACOS`, `Q_OS_WIN`

### Dependencies
- Core/event infra: `QCoreApplication`, `QApplication/QApplicationPrivate`, `QEvent` subclasses
- Windowing/QPA: `QWindow`, `QWidgetWindow`, `QPlatformIntegration`, `QPlatformWindow`, `QScreen`, `QBackingStore`
- Layout/style: `QLayout`, `QStyle`, `QStyleOption`
- Rendering/dirty tracking: `QWidgetRepaintManager`
- Optional subsystems: `QGraphicsProxyWidget`, `QAccessible`, `QToolTip`, `QWhatsThis`, `QGestureManager`, XCB window type APIs

### Integration Role
This is a central “orchestration layer” between user-facing QWidget APIs and lower-level windowing/painting/layout/focus systems. It translates attribute and state changes into:
- platform window operations,
- event delivery semantics,
- repaint/backing-store scheduling,
- hierarchy and focus-chain consistency,
- optional subsystem notifications (accessibility, graphicsview, IM, gestures).

### Risks / Hotspots
- State-flag coupling is dense (`WA_WState_Hidden`, `WA_WState_ExplicitShowHide`, `WA_WState_Created`, `WA_UpdatesDisabled`, etc.); regressions can be subtle.
- Reparenting path is high-risk: hides widget, mutates focus chain, reparents QWindows, may recreate native window for RHI compatibility.
- Event-switch breadth makes behavior interactions easy to break (especially spontaneous vs non-spontaneous show/hide, window-state transitions).
- Update/repaint reentrancy safeguards rely on posting `QUpdateLaterEvent`; misuse can cause missed or recursive paints.
- Focus chain helpers assume consistency; debug-only checks may hide release-mode corruption symptoms.

### Study Notes
- Read alongside the first chunk of `qwidget.cpp` for object construction/destruction and earlier private helpers.
- For platform behavior, cross-check `QWidgetWindow` and QPA backends (`qxcbwindow`, platform integration capabilities).
- For paint/update behavior, inspect `QWidgetRepaintManager` and backing-store internals.
- For focus behavior, trace calls from `focusNextPrevChild`, `setFocus`, and tab-chain APIs into these private helpers.

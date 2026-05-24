# Research: sources/desktop/qtbase/src/widgets/widgets/qwidgetresizehandler.cpp

Source group: `group-014867-2a7b67e3c555`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/widgets/qtoolbarlayout.cpp`
- **Purpose:** Implements `QToolBar` item layout, overflow handling, extension button behavior, and optional multi-row expansion animation.
- **Important symbols/config:** `QToolBarItem`, `QToolBarLayout::layoutActions`, `expandedSize`, `setExpanded`, `setUsePopupMenu`, `createItem`; guarded by `QT_CONFIG(toolbutton)`, `QT_CONFIG(dockwidget)`, `Q_OS_MACOS`.
- **Dependencies:** `QToolBar`, `QToolButton`, `QWidgetAction`, `QMenu`, `QStyle` metrics, private `QMainWindowLayout`, `QToolBarExtension`, `qGeomCalc`.
- **Integration role:** Bridges toolbar actions/widgets with style-driven geometry and main-window docking/animation rules.
- **Risks:** Complex show/hide + geometry cycles (explicitly noted), ownership split for `QWidgetAction::requestWidget/releaseWidget`, overflow menu excludes default widget-actions (extension can be disabled while overflow exists), heavy reliance on style metrics/orientation/RTL transforms.
- **Study notes:** Follow flow `insertAction -> createItem -> updateGeomArray -> setGeometry/layoutActions`; check `dirty`/cache invalidation and popup vs expanding modes.

### `sources/desktop/qtbase/src/widgets/widgets/qtoolbarlayout_p.h`
- **Purpose:** Private declarations for toolbar layout internals.
- **Important symbols/config:** `QToolBarItem` (`action`, `customWidget`), `QToolBarLayout` state (`expanded`, `animating`, `dirty`, `expanding`, `empty`, `expandFlag`, `geomArray`, `popupMenu`); `QT_REQUIRE_CONFIG(toolbar)`.
- **Dependencies:** `QLayout`, private `qlayoutengine_p.h` (`QLayoutStruct`), forward-declared `QToolBarExtension`, `QMenu`.
- **Integration role:** Internal contract consumed by `qtoolbarlayout.cpp`; not public API.
- **Risks:** ABI/API instability by design; many mutable state flags increase maintenance complexity.
- **Study notes:** Use as map for member state meanings when reading `.cpp`.

### `sources/desktop/qtbase/src/widgets/widgets/qtoolbarseparator.cpp`
- **Purpose:** Paints toolbar separator widget with style-aware orientation.
- **Important symbols/config:** `QToolBarSeparator::initStyleOption`, `sizeHint`, `paintEvent`, `setOrientation`.
- **Dependencies:** `QStyle`, `QStyleOption`, `QPainter`, `QToolBar`.
- **Integration role:** Created by toolbar layout for separator actions.
- **Risks:** Minimal; appearance fully style-driven.
- **Study notes:** Separator extent comes from `PM_ToolBarSeparatorExtent`.

### `sources/desktop/qtbase/src/widgets/widgets/qtoolbarseparator_p.h`
- **Purpose:** Private header for `QToolBarSeparator`.
- **Important symbols/config:** `orient` field, orientation slot, size/paint overrides; `QT_REQUIRE_CONFIG(toolbar)`.
- **Dependencies:** `QWidget`, forward decls for `QStyleOption`, `QToolBar`.
- **Integration role:** Internal type used by toolbar layout.
- **Risks:** Private header, no compatibility guarantees.
- **Study notes:** Straightforward class; behavior is fully in `.cpp`.

### `sources/desktop/qtbase/src/widgets/widgets/qtoolbox.cpp`
- **Purpose:** Implements `QToolBox` (accordion-like tab stack with one visible page).
- **Important symbols/config:** `QToolBoxButton` (custom tab button), `QToolBoxPrivate::Page` (`button`, `QScrollArea`, `widget`), `insertItem`, `setCurrentIndex`, `_q_widgetDestroyed`, `setItemEnabled`.
- **Dependencies:** `QFramePrivate`, `QVBoxLayout`, `QScrollArea`, `QStyleOptionToolBox`, optional tooltip support.
- **Integration role:** Public widget container with style-aware tab painting and page lifecycle management.
- **Risks:** Page removal relies on destruction path correctness; `removeItem()` reparents widget then triggers internal cleanup; dynamic relayout on inserts may affect index/current-page transitions.
- **Study notes:** Track ownership: toolbox owns button/scroll-area wrappers; user-owned page widget survives `removeItem()`.

### `sources/desktop/qtbase/src/widgets/widgets/qtoolbox.h`
- **Purpose:** Public API for toolbox container widget.
- **Important symbols/config:** Properties `currentIndex`, `count`; item CRUD and item metadata APIs; `currentChanged` signal.
- **Dependencies:** `QFrame`, `QIcon`, private slots via `Q_PRIVATE_SLOT`.
- **Integration role:** External interface over private implementation in `.cpp`.
- **Risks:** Subclass hooks `itemInserted/itemRemoved` require careful override behavior.
- **Study notes:** Inline overloads funnel to `insertItem(index, widget, icon, text)`.

### `sources/desktop/qtbase/src/widgets/widgets/qtoolbutton.cpp`
- **Purpose:** Implements tool button rendering, action binding, auto-raise behavior, and popup menu modes.
- **Important symbols/config:** `QToolButtonPrivate`, `initStyleOption`, `sizeHint`, `actionEvent`, `setDefaultAction`, `setMenu`, `showMenu`, popup handlers (`onButtonPressed`, `popupTimerDone`); guarded by `QT_CONFIG(menu/toolbar/mainwindow)`.
- **Dependencies:** `QAbstractButton`, `QAction`, `QMenu` + private `qmenu_p.h`, `QToolBar`, style hints/complex controls.
- **Integration role:** Core control used directly and by `QToolBarLayout::createItem`.
- **Risks:** Reentrancy around popup menu event loop, state-machine complexity (`buttonPressed`, `menuButtonDown`, timers), menu/action mutation during triggered slots (mitigated by `actionsCopy`), style/platform-specific positioning edge cases.
- **Study notes:** Key paths: action synchronization (`setDefaultAction`) and popup behavior (`Delayed/MenuButton/Instant`).

### `sources/desktop/qtbase/src/widgets/widgets/qtoolbutton.h`
- **Purpose:** Public `QToolButton` interface.
- **Important symbols/config:** Properties for popup mode, style, auto-raise, arrow type; enum `ToolButtonPopupMode`; `triggered(QAction*)`.
- **Dependencies:** `QAbstractButton`, optional `QMenu`.
- **Integration role:** API surface for toolbar/menu-capable buttons.
- **Risks:** Behavior differs by compile-time menu support and parent toolbar context.
- **Study notes:** `initStyleOption` is protected extension point for subclasses.

### `sources/desktop/qtbase/src/widgets/widgets/qwidgetanimator.cpp`
- **Purpose:** Animates widget geometry transitions (or applies immediately when animation disabled).
- **Important symbols/config:** `animate`, `abort`, `animating`, `AnimationRule`; `QT_CONFIG(animation/mainwindow)`.
- **Dependencies:** `QPropertyAnimation`, `QStyle::SH_Widget_Animation_Duration`, private `QMainWindowLayout`.
- **Integration role:** Used by main-window layout machinery (e.g., toolbar/dock transitions).
- **Risks:** Lifecycle coupling through `destroyed` lambda + map updates; `animating()` logic appears counterintuitive (returns `!all_of(non-null)`), worth verification.
- **Study notes:** Final geometry may be moved to offscreen negative coords for hide semantics.

### `sources/desktop/qtbase/src/widgets/widgets/qwidgetanimator_p.h`
- **Purpose:** Private declaration for animator utility.
- **Important symbols/config:** `AnimationRule {Run, Stop}`, `AnimationMap` (`QHash<QWidget*, QPointer<QPropertyAnimation>>`).
- **Dependencies:** `QObject`, `QPointer`, optional `QMainWindowLayout`.
- **Integration role:** Internal utility class; not public API.
- **Risks:** Private API churn; state correctness depends on map cleanup discipline.
- **Study notes:** Read with `.cpp` to understand map semantics.

### `sources/desktop/qtbase/src/widgets/widgets/qwidgetlinecontrol.cpp`
- **Purpose:** Internal text-edit engine backing line-edit behavior: text storage, cursor/selection, IME/preedit, undo/redo, masking, validation, clipboard, completion, painting.
- **Important symbols/config:** `updateDisplayText`, `processKeyEvent`, `processInputMethodEvent`, `finishChange`, `parseInputMask`, `internalInsert/Delete/Undo/Redo`, `setEchoMode`; optional paths for completer, validator, accessibility, clipboard, shortcut.
- **Dependencies:** `QTextLayout`, `QInputMethod`, `QClipboard`, `QValidator`, `QCompleter`, `QPlatformTheme`, accessibility events.
- **Integration role:** Core non-public logic reused by `QLineEdit`-style widgets; central for input correctness and UX behavior.
- **Risks:** High complexity/statefulness (cursor, selection, preedit, timers, history), many platform/keymap branches, password-mode security-sensitive behavior, input-mask parser/transform logic is parser-like and error-prone if modified.
- **Study notes:** Start with state fields + signal emission points (`finishChange`, `emitCursorPositionChanged`); then follow edit ops (`insert/backspace/del`) and IME path.

### `sources/desktop/qtbase/src/widgets/widgets/qwidgetlinecontrol_p.h`
- **Purpose:** Private class definition for line-control engine.
- **Important symbols/config:** Large state surface (bitfields, timers, history `Command` enum, mask data struct), signals (`textChanged`, `accepted`, `inputRejected`, etc.); `QT_REQUIRE_CONFIG(lineedit)`.
- **Dependencies:** `QInputControl`, `QTextLayout`, `QLineEdit`, optional completer/validator.
- **Integration role:** Internal contract used by implementation and friend `QLineEdit`.
- **Risks:** Dense mutable state; subtle invariants across undo history, selection, and preedit handling.
- **Study notes:** Map helper methods to subsystems: mask (`parseInputMask`...), undo (`addCommand/internalUndo`), cursor blink timers, accessibility hooks.

### `sources/desktop/qtbase/src/widgets/widgets/qwidgetresizehandler.cpp`
- **Purpose:** Event-filter helper providing mouse/keyboard interactive resize handles for widgets/windows.
- **Important symbols/config:** `eventFilter`, `mouseMoveEvent`, `keyPressEvent`, `doResize`, `MousePosition` mode logic; `RANGE` edge threshold.
- **Dependencies:** `QWidget`, `QMouseEvent/QKeyEvent`, `QCursor`, `QApplication`, private `qSmartMinSize`, screen geometry APIs.
- **Integration role:** Reusable internal behavior for resizable framed widgets/dialog-like components.
- **Risks:** Global static direction flags (`resizeHorizontalDirectionFixed`, `resizeVerticalDirectionFixed`) are process-wide state; edge-clamp/platform workaround branches (`xcb`) may produce platform-specific quirks.
- **Study notes:** Understand two phases: hover mode detection vs active drag resize; geometry constrained by min/max + parent bounds.

### `sources/desktop/qtbase/src/widgets/widgets/qwidgetresizehandler_p.h`
- **Purpose:** Private declaration for resize handler.
- **Important symbols/config:** Public enable/control API, `activate` signal, internal `MousePosition` enum and resize-state fields.
- **Dependencies:** `QObject`, `QPoint`, forward-declared input events.
- **Integration role:** Internal helper class interface for widget resizing behavior.
- **Risks:** Private API instability; behavior tightly coupled to event-filter installation on target widget.
- **Study notes:** Small API; most behavior details live in `.cpp`.


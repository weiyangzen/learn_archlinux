# Research: sources/desktop/qtbase/src/widgets/accessible/qaccessiblewidgetfactory_p.h

Source group: `group-014750-42c90e955538`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/accessible/complexwidgets.cpp`
- **Purpose:** Implements accessibility interfaces for “complex” widgets: `QTabBar`, `QComboBox`, `QAbstractScrollArea`/`QScrollArea`.
- **Important symbols/config:** `QAccessibleTabButton`, `QAccessibleTabBar`, `QAccessibleComboBox`, `QAccessibleAbstractScrollArea`; guarded by `QT_CONFIG(accessibility)` plus feature gates (`tabbar`, `combobox`, `scrollarea`, etc.).
- **Dependencies:** Heavy use of `QAccessible::*` registry/query APIs, `QTabBarPrivate` (`leftB/rightB`), item view APIs for combo popup, scrollbars/corner widget.
- **Integration role:** Supplies concrete child trees, role/state/text/action behavior consumed by assistive tech and created via widget factory.
- **Risks:** Manual child-interface caching (`m_childInterfaces`) must stay in sync with dynamic tabs; `childCount()` for tab bar always adds 2 scroll-button slots even when absent; private API coupling (`d_func()` fields) is brittle.
- **Study notes:** Track how action names map to UX (`pressAction`, `showMenuAction`), and how geometry is translated to global coords.

### `sources/desktop/qtbase/src/widgets/accessible/complexwidgets_p.h`
- **Purpose:** Private declarations for accessibility classes implemented in `complexwidgets.cpp`.
- **Important symbols/config:** Declares `QAccessibleAbstractScrollArea`, `QAccessibleScrollArea`, `QAccessibleTabBar`, `QAccessibleComboBox`; all under `QT_CONFIG(accessibility)` and per-widget feature flags.
- **Dependencies:** Inherits `QAccessibleWidgetV2`; uses `QAccessibleSelectionInterface`; stores child cache as `QHash<int, QAccessible::Id>`.
- **Integration role:** ABI-private contract used by factory and implementation files.
- **Risks:** Private header (`_p`) can change without notice; subclasses depend on Qt internal behavior.
- **Study notes:** Use this file to understand interface surface (what’s overridden) before reading implementation.

### `sources/desktop/qtbase/src/widgets/accessible/itemviews.cpp`
- **Purpose:** Core accessibility implementation for table/list/tree item views, including cells, headers, selection, and model-change cache maintenance.
- **Important symbols/config:** `QAccessibleTable`, `QAccessibleTree`, `QAccessibleList`, `QAccessibleTableCell`, `QAccessibleTableHeaderCell`; `modelChange()` handles reset/insert/remove/data-changed.
- **Dependencies:** `QAbstractItemView` + `QAbstractItemModel` + `QItemSelectionModel`; `QTreeViewPrivate::viewItems`; `QPersistentModelIndex`; `QAccessible` interface registry.
- **Integration role:** Provides IA2-style table abstractions and selection semantics to screen readers across `QTableView/QTreeView/QListView`.
- **Risks:** Complex logical-index math around optional headers; cache reindexing can desync on edge cases (comments already note root-index issues); frequent static_cast assumptions on child roles/types.
- **Study notes:** Follow `logicalIndex()`, `child()`, and `modelChange()` together; they define identity and lifetime of exposed accessible children.

### `sources/desktop/qtbase/src/widgets/accessible/itemviews_p.h`
- **Purpose:** Private declarations for item-view accessibility classes and related cell/header helper objects.
- **Important symbols/config:** Multi-interface class `QAccessibleTable` (`TableInterface` + `SelectionInterface` + widget base), plus `QAccessibleTree`, `QAccessibleList`, `QAccessibleTableCell`, `QAccessibleTableHeaderCell`, `QAccessibleTableCornerButton`.
- **Dependencies:** `QAccessible` interfaces, `QPointer`, `QPersistentModelIndex`, `QAbstractItemView`, headers; hard requirement `QT_REQUIRE_CONFIG(itemviews)`.
- **Integration role:** Defines polymorphic contract used by factory and by runtime queries (`interface_cast`).
- **Risks:** Friend-heavy internal coupling; direct role-based casting in callers demands strict role correctness.
- **Study notes:** Header gives the clearest map of which interfaces each class supports.

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblecolorwell.cpp`
- **Purpose:** Accessibility for `QColorWell` (color grid), exposing each swatch as a list item.
- **Important symbols/config:** `QAccessibleColorWell`, nested `QAccessibleColorWellItem`; enabled only with `QT_CONFIG(colordialog)`.
- **Dependencies:** Private `QColorWell` API (`rgbValues`, `numRows/numCols`, `cellGeometry`, current/selected row/column); `QAccessible` child-id registry.
- **Integration role:** Adds a new accessible object type for color dialogs in modern Qt code.
- **Risks:** Selection-state expression appears suspicious (`well->selectedColumn() == childIndex` passed as second arg to `index(...)`), likely a logic bug; lazy child creation + reverse lookup can be O(n).
- **Study notes:** Newer (2025) code path; compare style/lifetime patterns vs older accessible classes.

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblecolorwell_p.h`
- **Purpose:** Private declaration of `QAccessibleColorWell`.
- **Important symbols/config:** `m_childIds` as `std::vector<std::optional<QAccessible::Id>>`; methods `child`, `indexOfChild`, `childCount`, `colorWell`.
- **Dependencies:** `QAccessibleWidgetV2`; compiled only with `accessibility` + `colordialog`.
- **Integration role:** Private bridge between color-well widget and accessibility factory.
- **Risks:** Persistent child-id container sized from `childCount()`; if grid dimensions ever changed dynamically, consistency must be revalidated.
- **Study notes:** Small header; primary interest is child caching strategy using `optional`.

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblemenu.cpp`
- **Purpose:** Accessibility implementation for `QMenu`, `QMenuBar`, and per-`QAction` menu items.
- **Important symbols/config:** `QAccessibleMenu`, `QAccessibleMenuBar`, `QAccessibleMenuItem`, helper `getOrCreateMenu`.
- **Dependencies:** `QMenu`, `QMenuBar`, `QAction`, style hints, `qt_accStripAmp`/`qt_accHotKey`, widget-private window handle access.
- **Integration role:** Converts menu/action hierarchy into accessible roles/actions (`PopupMenu`, `MenuItem`, `Separator`, show/press).
- **Risks:** Interface object ownership relies on global accessibility cache; parent resolution for menus traverses associated objects and can be fragile in unusual ownership setups.
- **Study notes:** `doAction()` logic differs for menubar vs popup menu; useful for understanding keyboard/screen-reader menu activation semantics.

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblemenu_p.h`
- **Purpose:** Private declarations for menu accessibility classes.
- **Important symbols/config:** Class declarations for `QAccessibleMenu`, `QAccessibleMenuBar`, `QAccessibleMenuItem`; action interface on menu item.
- **Dependencies:** `QAccessibleWidgetV2`, `QPointer<QWidget>`, forward-declared `QMenu/QMenuBar/QAction`.
- **Integration role:** Internal API consumed by factory and implementation.
- **Risks:** `QAccessibleMenuItem` stores raw `QAction*` plus guarded owner pointer; action lifetime assumptions matter.
- **Study notes:** Good quick reference for which overrides exist without reading implementation details.

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblewidget.cpp`
- **Purpose:** Base widget accessibility implementation (`QAccessibleWidget`) and V2 attributes extension (`QAccessibleWidgetV2`).
- **Important symbols/config:** Name/description/help/accelerator logic, relation building (`Label`, `Controlled`), default actions (`setFocus`, `showMenu`), state computation, locale attribute support.
- **Dependencies:** `QWidget`, `QApplication`, label/groupbox relations, private widget data (`in_destructor`), platform window title access.
- **Integration role:** Foundation class inherited by nearly all widget-specific accessible classes in this directory.
- **Risks:** Relies on private internals (`d_func`, receiver lists); relation discovery via signal names can miss dynamic patterns or cost runtime overhead.
- **Study notes:** Understand this file first; many subclasses only override deltas from these defaults.

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblewidget.h`
- **Purpose:** Public header (QtWidgets export) defining `QAccessibleWidget` and `QAccessibleWidgetV2`.
- **Important symbols/config:** Inheritance from `QAccessibleObject` + `QAccessibleActionInterface`; V2 adds `QAccessibleAttributesInterface`.
- **Dependencies:** Qt GUI accessibility interfaces and QWidget globals.
- **Integration role:** Core base ABI used by all specialized widget accessible implementations.
- **Risks:** API stability constraints here are stricter than `_p` headers; behavior changes ripple widely.
- **Study notes:** Interface surface mirrors implementation file; use to map available extension points.

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblewidgetfactory.cpp`
- **Purpose:** Central classname-based factory (`qAccessibleFactory`) that instantiates per-widget accessibility adapters.
- **Important symbols/config:** Large `if/else` chain keyed by class name literals; guarded by many `QT_CONFIG(...)`; early destructor guard via `QWidgetPrivate::data.in_destructor`.
- **Dependencies:** Includes all `_p` accessible headers (`simplewidgets`, `rangecontrols`, `complexwidgets`, `itemviews`, etc.).
- **Integration role:** Main integration hub wiring concrete QWidget classes to corresponding `QAccessibleInterface` implementations.
- **Risks:** String/classname dispatch is brittle for renamed/private classes and can miss subclasses unless classnames match expected exact values.
- **Study notes:** Best entry point to discover coverage of accessible implementations across QtWidgets.

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblewidgetfactory_p.h`
- **Purpose:** Private declaration of `qAccessibleFactory`.
- **Important symbols/config:** Single function prototype mapping `(classname, QObject*) -> QAccessibleInterface*`.
- **Dependencies:** Minimal forward declarations.
- **Integration role:** Shared declaration used where factory is registered/invoked.
- **Risks:** None major beyond global factory coupling.
- **Study notes:** Minimal; mainly for linkage visibility.

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblewidgets.cpp`
- **Purpose:** Accessibility implementations for assorted widgets (text edits, stacked/toolbox/mdi/calendar/dock/main window, etc.) plus shared child-widget filtering helper.
- **Important symbols/config:** `_q_ac_childWidgets`, `QAccessibleTextWidget` text/selection/attributes machinery, `QAccessiblePlainTextEdit`, `QAccessibleTextEdit`, `QAccessibleDockWidget`, `QAccessibleMainWindow`, etc.
- **Dependencies:** QTextDocument/QTextCursor APIs, many widget modules via feature flags, helper functions in `qaccessiblehelper_p.h`.
- **Integration role:** “Catch-all” module for multi-widget accessible behaviors not in simple/range/complex/itemviews files.
- **Risks:** Large surface with many conditional paths; attribute formatting for IA2 text is intricate and easy to regress; some TODO/FIXME markers indicate known gaps.
- **Study notes:** For text accessibility, focus on `QAccessibleTextWidget` methods (`attributes`, boundary text helpers, cursor/selection ops).

### `sources/desktop/qtbase/src/widgets/accessible/qaccessiblewidgets_p.h`
- **Purpose:** Private declarations for classes implemented in `qaccessiblewidgets.cpp`.
- **Important symbols/config:** Declares text interfaces (`QAccessibleTextWidget`, plain/rich text edit), container widgets (stacked/toolbox/mdi/calendar/dock/main window).
- **Dependencies:** Multiple accessibility interfaces and widget forward declarations; feature-guarded blocks mirror implementation.
- **Integration role:** Internal contract for factory instantiation and compilation unit boundaries.
- **Risks:** Extensive conditional compilation can create platform/feature skew if declaration and implementation drift.
- **Study notes:** Use as index of non-simple/range accessible classes.

### `sources/desktop/qtbase/src/widgets/accessible/rangecontrols.cpp`
- **Purpose:** Accessibility for value/range controls: spin boxes, sliders, scrollbars, dials.
- **Important symbols/config:** `QAccessibleAbstractSpinBox` (value + text/editable text forwarding), `QAccessibleAbstractSlider` (value + orientation attribute), specific subclasses for concrete widgets.
- **Dependencies:** Widget value properties (`value/min/max/singleStep`), line-edit accessibility forwarding (`QAccessibleLineEdit`), controlling signals (`valueChanged`).
- **Integration role:** Unifies range-control semantics for assistive clients (current/min/max/step, editable state, value text).
- **Risks:** Spinbox text interface is delegated to an internal line-edit adapter pointer created lazily; lifecycle assumptions around underlying line edit matter.
- **Study notes:** The forwarding pattern in `QAccessibleAbstractSpinBox` is a key reusable design in this module.

### `sources/desktop/qtbase/src/widgets/accessible/rangecontrols_p.h`
- **Purpose:** Private declarations for range-control accessibility classes.
- **Important symbols/config:** Multi-interface declarations for `QAccessibleAbstractSpinBox` and `QAccessibleAbstractSlider`; concrete subclasses (`SpinBox`, `DoubleSpinBox`, `ScrollBar`, `Slider`, `Dial`).
- **Dependencies:** Accessibility interfaces (`Value`, `Text`, `EditableText`, `Attributes`) and relevant widget forward declarations.
- **Integration role:** Internal type definitions used by factory and implementation.
- **Risks:** Method signatures for text boundary methods are dense and easy to mismatch.
- **Study notes:** Read with `rangecontrols.cpp` to map which interfaces each control actually exposes.

### `sources/desktop/qtbase/src/widgets/accessible/simplewidgets.cpp`
- **Purpose:** Accessibility for foundational widgets: buttons/toolbuttons, display widgets, group boxes, line edits, progress bars, window containers, message boxes.
- **Important symbols/config:** `QAccessibleButton`, `QAccessibleToolButton`, `QAccessibleDisplay`, `QAccessibleGroupBox`, `QAccessibleLineEdit`, `QAccessibleProgressBar`, `QAccessibleWindowContainer`, `QAccessibleMessageBox`.
- **Dependencies:** Many widget types + style metrics; uses helper functions (`qt_accHotKey`, `qt_accStripAmp`) and private line-edit internals for character geometry.
- **Integration role:** Core behavior layer for common controls; many higher-level controls rely on these semantics (e.g., spinbox delegates text APIs to line-edit adapter).
- **Risks:** Role/action logic varies by widget mode (checkable, popup, split button) and is easy to regress; some geometry/state depends on style internals.
- **Study notes:** Good place to learn Qt’s mapping of native widget semantics to accessible roles/actions/states.

### `sources/desktop/qtbase/src/widgets/accessible/simplewidgets_p.h`
- **Purpose:** Private declarations for simple-widget accessibility classes.
- **Important symbols/config:** Declares button/toolbutton/display/groupbox/lineedit/progress/messagebox/window-container accessible classes and exposed interfaces.
- **Dependencies:** `QAccessibleWidgetV2` plus optional interfaces (`ImageInterface`, `TextInterface`, `EditableTextInterface`, `ValueInterface`), widget forward declarations.
- **Integration role:** Shared internal API between factory and `simplewidgets.cpp`.
- **Risks:** Broad reach; declaration drift would break many factory mappings.
- **Study notes:** Useful checklist of which simple widgets provide advanced interfaces beyond base widget accessibility.


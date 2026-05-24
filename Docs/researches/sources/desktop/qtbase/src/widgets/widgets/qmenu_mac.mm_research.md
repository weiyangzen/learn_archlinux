# Research: sources/desktop/qtbase/src/widgets/widgets/qmenu_mac.mm

Source group: `group-014863-ce9fce013f55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/widgets/qmenu.cpp`
- **Purpose:** Core `QMenu` behavior implementation: action layout, painting, popup/exec lifecycle, input handling, submenu chaining, tear-off menus, and native platform menu synchronization.
- **Important symbols/config:**
  - `QTornOffMenu`/`QTornOffMenuPrivate`: detached menu window clone with shared actions and dynamic resizing.
  - `QMenuPrivate::popup()`, `exec()`, `hideMenu()`, `setCurrentAction()`, `activateAction()`: central state machine for showing, selecting, triggering, and hiding.
  - `QMenuSloppyState`: submenu hover-delay/sloppy-triangle logic driven by style hints.
  - `QMenuPrivate::QMenuScroller` and `scrollMenu(...)`: overflow scrolling for tall menus.
  - Heavy feature gating via `QT_CONFIG(...)` (`effects`, `menubar`, `tooltip`, `whatsthis`, `accessibility`, `shortcut`, `wayland`, etc.).
- **Dependencies:** `QAction`/`QActionGroup`, `QStyle` metrics/hints, `QWidgetAction`, `QMenuBar`, `QPlatformMenu`/`QPlatformMenuItem`, `QGuiApplicationPrivate` cursor/screen state, optional animation/effects and accessibility subsystems.
- **Integration role:** Bridges high-level actions and signals (`triggered`, `hovered`) to both QWidget-rendered menus and backend-native menus; coordinates submenu chains with `QMenuBar` and parent popup stacks.
- **Risks/hotspots:**
  - Reentrancy/lifetime hazards around nested event loops (`exec()`), deferred delete, and signal cascades (explicit guards like `QPointer`, recursion guard, custom `Reposter`).
  - Platform-specific geometry/positioning branches (X11/Wayland/macOS/RTL/multi-screen) are correctness-sensitive.
  - Large method complexity (`popup`, `keyPressEvent`, `updateActionRects`) increases regression risk for edge-case navigation.
- **Study notes:** Start from `QMenuPrivate::popup()` and `setCurrentAction()` to understand runtime flow, then trace `actionEvent()` (action model changes), `paintEvent()` (render path), and `activateAction()` (signal propagation semantics).

### `sources/desktop/qtbase/src/widgets/widgets/qmenu.h`
- **Purpose:** Public `QMenu` API declaration for creating and interacting with popup/context/sub menus.
- **Important symbols/config:**
  - Properties: `tearOffEnabled`, `title`, `icon`, `separatorsCollapsible`, `toolTipsVisible`.
  - Main API: `addMenu`, `addSection`, `popup`, `exec`, `setActiveAction`, `menuAction`, `menuInAction`.
  - Protected overrides define event/paint/input extensibility points.
  - Optional macOS native hooks (`toNSMenu`, `setAsDockMenu`) under platform guards.
- **Dependencies:** Inherits `QWidget`; depends on `QAction`, `QIcon`, `QStyleOptionMenuItem`, `QPlatformMenu`; private implementation via `QMenuPrivate`.
- **Integration role:** Stable external contract consumed by app code, while private slots/friend classes connect to `QMenuPrivate`/`QMenuBar` internals.
- **Risks/hotspots:** API keeps backward compatibility paths (deprecated `addAction` overloads), so behavior overlap with `QWidget::addAction` can confuse maintenance.
- **Study notes:** Map each public method to `qmenu.cpp` implementation; check which behavior is property-driven vs style-hint-driven.

### `sources/desktop/qtbase/src/widgets/widgets/qmenu_mac.mm`
- **Purpose:** macOS-specific bridge from `QMenu`/`QMenuBar` to Cocoa `NSMenu`.
- **Important symbols/config:**
  - `QMenu::toNSMenu()`, `setAsDockMenu()`.
  - `QMenuPrivate::moveWidgetToPlatformItem(...)`: reparents `QWidgetAction` widgets into native menu items using native window/view handles.
  - `QMenuBar::toNSMenu()` in `QT_CONFIG(menubar)` block.
- **Dependencies:** AppKit/Foundation, `QCocoaMenu`/`QCocoaMenuBar` via `QPlatformMenu` internals, `QNativeInterface::Private`.
- **Integration role:** Enables native menu rendering/behavior on macOS and dock-menu support while preserving Qt action model.
- **Risks/hotspots:** Native reparenting/window-flag sequencing is fragile; widget lifecycle and visibility transitions can break if Cocoa/window assumptions change.
- **Study notes:** Compare with generic `QPlatformMenu` path in `qmenu.cpp` to see what is platform-neutral vs Cocoa-specialized.

### `sources/desktop/qtbase/src/widgets/widgets/qmenu_p.h`
- **Purpose:** Private implementation contract for `QMenu` internals (not public API).
- **Important symbols/config:**
  - `QMenuSloppyState`: hover trajectory + timeout logic for submenu usability.
  - `QMenuPrivate`: full menu state (actions geometry, scroll, delayed popup timer, active submenu, caused popup stack, platform menu pointer, tear-off state, search buffer).
  - `PositionFunction` hook for custom popup placement.
  - Helper utilities (`pick/perp` orientation helpers, `QSetValueOnDestroy` RAII).
- **Dependencies:** `QWidgetPrivate`, `QPlatformMenu`, timers, pointers, style hints, optional menubar includes.
- **Integration role:** Internal state hub used by `qmenu.cpp` and cooperating classes (`QMenuBarPrivate`, macOS bridge).
- **Risks/hotspots:** Dense bitfield/state-machine coupling makes invariants subtle (e.g., `currentAction`, `activeMenu`, `aboutToHide`, `eventLoop`, `syncAction` consistency).
- **Study notes:** Treat this as the field map when reading `qmenu.cpp`; many bugs are state-transition bugs, not isolated function bugs.

### `sources/desktop/qtbase/src/widgets/widgets/qmenubar.cpp`
- **Purpose:** `QMenuBar` implementation: action layout, painting, keyboard/mouse navigation, popup orchestration, extension overflow button, and native menubar integration.
- **Important symbols/config:**
  - `QMenuBarPrivate::updateGeometries()`, `calcActionRects()`, `popupAction()`, `setCurrentAction()`.
  - `QMenuBarExtension` (`QToolButton`) for hidden/overflow actions.
  - Event handlers for alt-navigation, mnemonics, shortcut activation, reparent handling.
  - `QPlatformMenuBar` sync in `actionEvent()` for native/global menubars.
- **Dependencies:** `QMenu`, `QMenuPrivate`, style metrics/hints, optional accessibility/whatsthis/mainwindow/toolbutton, platform theme/integration.
- **Integration role:** Top-level dispatcher from menubar actions into `QMenu` popups; also adapts to native menubar backends and keeps action shortcuts in sync.
- **Risks/hotspots:**
  - Geometry + overflow + RTL interactions are easy to regress.
  - Native vs widget menubar bifurcation (`isNativeMenuBar`) creates dual behavior paths.
  - Alt-key event-filter logic is global and stateful; can be brittle with focus/activation changes.
- **Study notes:** Follow flow `mouse/key event -> setCurrentAction -> popupAction -> QMenu::popup`; inspect `actionEvent()` for platform sync side effects.

### `sources/desktop/qtbase/src/widgets/widgets/qmenubar.h`
- **Purpose:** Public `QMenuBar` API declaration for creating and controlling menu bars.
- **Important symbols/config:**
  - Properties: `defaultUp`, `nativeMenuBar`.
  - Core API: `addMenu`, `insertMenu`, `setActiveAction`, `actionGeometry`, `setCornerWidget`, native menubar controls.
  - Signals: `triggered`, `hovered`.
  - Protected virtual/event overrides for subclass customization.
- **Dependencies:** Inherits `QWidget`; includes `QMenu`; references `QPlatformMenuBar`, `QStyleOptionMenuItem`; private link via `QMenuBarPrivate`.
- **Integration role:** App-facing menubar contract; delegates popup behavior to `QMenu` and backend-native menubar via private implementation.
- **Risks/hotspots:** Public API must preserve behavior across native and non-native modes; subtle differences may surprise consumers.
- **Study notes:** Pair with `qmenubar.cpp` to understand which methods are thin forwarders and which alter persistent UI/navigation state.

### `sources/desktop/qtbase/src/widgets/widgets/qmenubar_p.h`
- **Purpose:** Private state and helper API for `QMenuBar` internals.
- **Important symbols/config:**
  - `QMenuBarPrivate` fields for action rect cache, current/hover action, popup/keyboard/alt states, hidden actions, corner widgets, timers.
  - Methods for layout (`calcActionRects`, `updateGeometries`), navigation (`getNextAction`, `setKeyboardMode`), popup control (`popupAction`), platform sync helpers.
- **Dependencies:** `QWidgetPrivate`, `QMenu` internals (`qmenu_p.h` include), `QPlatformMenuBar`/`QPlatformMenu`.
- **Integration role:** Coordinates between user events, action model, `QMenu` popup chain, and native menubar backend.
- **Risks/hotspots:** Packed state flags and cross-object ownership (`platformMenuBar`, `activeMenu`, event filters on parent chain) can produce hard-to-debug focus/popup issues.
- **Study notes:** Use this file to decode private flags seen in `qmenubar.cpp` branches; especially `popupState`, `keyboardState`, `closePopupMode`, and `itemsDirty`.


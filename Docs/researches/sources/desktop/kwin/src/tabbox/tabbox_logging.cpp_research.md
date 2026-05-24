# Research: sources/desktop/kwin/src/tabbox/tabbox_logging.cpp

Source group: `group-011445-e0eb1103fb45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/tabbox/clientmodel.cpp`
- **Purpose:** Implements `ClientModel` (`QAbstractItemModel`) for Alt-Tab entries: window caption/icon/state plus activation/close actions.
- **Important symbols:** `data()`, `createClientList()`, `createFocusChainClientList()`, `createStackingOrderClientList()`, `close(int)`, `activate(int)`, role mapping in `roleNames()`.
- **Config behavior:** Uses `tabBox->config()` for switching order (`FocusChainSwitching` vs `StackingOrderSwitching`), minimized grouping, and optional desktop pseudo-entry.
- **Dependencies:** Global `TabBox::tabBox` handler, `Window`, `TabBoxConfig`, Qt model APIs, `KLocalizedString` for “Peek at Desktop”.
- **Integration role:** Core model consumed by QML switcher via `TabBoxHandler`; drives current selection, closing, and activation.
- **Risks / notes:** Raw `Window *` storage relies on external lifetime guarantees; partial reset has known TODO (“new clients not added at correct position”); stacking-order path marked TODO; list equality short-circuit avoids reset churn.

## `sources/desktop/kwin/src/tabbox/clientmodel.h`
- **Purpose:** Declares the tabbox window-list model and exported roles for QML/UI consumers.
- **Important symbols:** Role enum (`ClientRole`, `CaptionRole`, `DesktopNameRole`, `WIdRole`, `MinimizedRole`, `CloseableRole`, `IconRole`), `createClientList()`, `index(Window *)`, slots `close()` and `activate()`.
- **Dependencies:** Inherits `QAbstractItemModel`; depends on `tabboxhandler.h` and `Window`.
- **Integration role:** Contract between tabbox core and switcher UI; QML reads role names and invokes model actions.
- **Risks / notes:** `clientList()` returns `m_mutableClientList` (working list), not `m_clientList` (published model snapshot), which is subtle during rebuild/reset phases.

## `sources/desktop/kwin/src/tabbox/switcheritem.cpp`
- **Purpose:** Runtime bridge object exposed to QML for switcher visibility, selected index, geometry, and behavior flags.
- **Important symbols:** `setVisible()`, `screenGeometry()`, `setCurrentIndex()`, `setAllDesktops()`, `setNoModifierGrab()`, `setAutomaticallyHide()`.
- **Config behavior:** `screenGeometry()` switches between active and primary output based on `TabBoxConfig::showScreenMode()`.
- **Dependencies:** Global `tabBox`, `Workspace` output APIs, Qt object/property/signal system.
- **Integration role:** Synchronizes QML selection with `TabBoxHandler::currentIndex` and emits change signals for switcher UI layout.
- **Risks / notes:** `compositing()` hardcoded `true` (placeholder-like); assumes active output availability; `setModel()` emits change unconditionally.

## `sources/desktop/kwin/src/tabbox/switcheritem.h`
- **Purpose:** Declares QML-facing property surface for the tab switcher container.
- **Important symbols:** `Q_PROPERTY` set for `model`, `screenGeometry`, `visible`, `allDesktops`, `currentIndex`, `noModifierGrab`, `compositing`, `automaticallyHide`, and default `item`.
- **Dependencies:** `QObject`, `QRect`, `QAbstractItemModel`.
- **Integration role:** Primary QML binding point (`TabBoxSwitcher`) used by loaded switcher layouts.
- **Risks / notes:** Mutable control methods are public “for usage from outside”; behavior relies on external sequencing from `TabBoxHandlerPrivate::show()/hide()`.

## `sources/desktop/kwin/src/tabbox/tabbox.cpp`
- **Purpose:** Main Alt-Tab controller: config loading, shortcut registration, input handling, model reset/navigation, show/hide/accept flow.
- **Important symbols:** `TabBoxHandlerImpl` filter methods (`checkDesktop/activity/applications/minimized/multiscreen`, `clientToAddToList()`), `TabBox::reset()`, `nextPrev()`, `startKDEWalkThroughWindows()`, `KDEOneStepThroughWindows()`, `CDEWalkThroughWindows()`, `matchShortcuts()`, `keyPress()`, `reconfigure()`.
- **Config behavior:** Maintains four modes (default/alternative/current-app variants), reads `TabBox` + `TabBoxAlternative` config groups, border/touch activation, delay time.
- **Dependencies:** `Workspace`, `FocusChain`, `VirtualDesktopManager`, input subsystem, `KGlobalAccel`, `KConfig`, effects.
- **Integration role:** Orchestrates TabBox lifecycle and delegates UI/model operations to `TabBoxHandler`.
- **Risks / notes:** Several timing/state edges (delayed show, mode switch with `QTimer::singleShot(50)` replay); grab methods are minimal flags (not hard-grab logic here); TODOs in behavior paths indicate known limitations.

## `sources/desktop/kwin/src/tabbox/tabbox.h`
- **Purpose:** Public interface for TabBox controller and KWin-side `TabBoxHandlerImpl`.
- **Important symbols:** `TabBoxMode` switching APIs, input handlers, `toggle()/toggleMode()`, signal surface (`tabBoxAdded/Closed/Updated`), `Direction` enum and shortcut matcher.
- **Dependencies:** `input_event.h`, `tabboxhandler.h`, Qt key/model/timer types.
- **Integration role:** Entry point used by KWin workspace/input/edge systems to drive Alt-Tab.
- **Risks / notes:** State management uses several booleans (`m_isShown`, `m_tabGrab`, `m_noModifierGrab`, `m_forcedGlobalMouseGrab`) requiring strict transition correctness.

## `sources/desktop/kwin/src/tabbox/tabbox_logging.cpp`
- **Purpose:** Defines logging category for tabbox subsystem.
- **Important symbols:** `Q_LOGGING_CATEGORY(KWIN_TABBOX, "kwin_tabbox", QtWarningMsg)`.
- **Dependencies:** Qt logging.
- **Integration role:** Central category for warnings/debug around switcher loading and runtime behavior.
- **Risks / notes:** Default level `QtWarningMsg` suppresses lower-severity output unless overridden by logging rules.

## `sources/desktop/kwin/src/tabbox/tabbox_logging.h`
- **Purpose:** Logging category declaration header.
- **Important symbols:** `Q_DECLARE_LOGGING_CATEGORY(KWIN_TABBOX)`.
- **Dependencies:** `QLoggingCategory`, `QDebug`.
- **Integration role:** Included by tabbox sources to use consistent category-based logs.
- **Risks / notes:** None beyond standard category wiring.

## `sources/desktop/kwin/src/tabbox/tabboxconfig.cpp`
- **Purpose:** Implements mutable configuration object for tabbox filtering, ordering, display, and layout.
- **Important symbols:** `TabBoxConfigPrivate` fields, getters/setters, assignment operator, default-value initialization.
- **Config behavior:** Encodes all selection axes (desktop/activity/app/minimized/screen), switching strategy, screen target, highlight/show flags, and layout name.
- **Dependencies:** Qt `QString`; no runtime KConfig reads here (that happens in `TabBox::loadConfig`).
- **Integration role:** Shared config object pushed into `TabBoxHandler`; directly influences model composition and UI behavior.
- **Risks / notes:** `layoutName() const` returns non-const reference (const-correctness hole); manual d-pointer ownership and custom assignment require careful copy semantics review.

## `sources/desktop/kwin/src/tabbox/tabboxconfig.h`
- **Purpose:** Defines `TabBoxConfig` API and all policy enums.
- **Important symbols:** Enums for desktop/activity/application/minimized/show-desktop/grouping/multiscreen/switching/show-screen, defaults (`default*()`), accessor/mutator interface.
- **Dependencies:** Qt `QString`.
- **Integration role:** Configuration contract between persistent settings, controller (`TabBox`), and model/handler logic.
- **Risks / notes:** API shape allows broad runtime reconfiguration; callers must ensure enum values loaded from config are valid/intended.

## `sources/desktop/kwin/src/tabbox/tabboxhandler.cpp`
- **Purpose:** Implements `TabBoxHandler` core/UI adapter, model ownership, QML switcher loading, highlight updates, and wheel event filtering.
- **Important symbols:** `TabBoxHandlerPrivate` (`show()`, `createSwitcherItem()`, `updateHighlightWindows()`, `window()`, `switcherItem()`), `TabBoxHandler::nextPrev()`, `setCurrentIndex()`, `createModel()`, `eventFilter()`.
- **Dependencies:** `ClientModel`, `SwitcherItem`, QML engine/context/component, `KPackage`, `QStandardPaths`, optional `KNotification`, global `tabBox` pointer.
- **Integration role:** Middle layer between `TabBox` controller and QML presentation; caches switcher objects per layout and injects model/properties.
- **Risks / notes:** Global singleton pointer (`TabBox::tabBox`) creates shared mutable dependency; dynamic QML loading can fail at runtime (fallback + notification path); wheel delta accumulation logic is platform-sensitive by design.

## `sources/desktop/kwin/src/tabbox/tabboxhandler.h`
- **Purpose:** Abstract handler contract separating tabbox UI/model logic from KWin core/window-management details.
- **Important symbols:** Pure virtual hooks (`activeClient`, `focus chain`, `stackingOrder`, `clientToAddToList`, `desktopClient`, `highlightWindows`, `activateAndClose`, `noModifierGrab`), model/navigation APIs, `configChanged` and `selectedIndexChanged`.
- **Dependencies:** `TabBoxConfig`, Qt `QObject`/`QModelIndex`.
- **Integration role:** Base interface implemented by `TabBoxHandlerImpl` in `tabbox.cpp`; used globally via `extern TabBoxHandler *tabBox`.
- **Risks / notes:** Tight coupling through global pointer and virtual callbacks; correctness of tab list is split across handler predicates and `ClientModel` construction, so regressions often span both layers.


# Research: sources/desktop/qtbase/src/widgets/widgets/qtoolbararealayout.cpp

Source group: `group-014866-bd3956cf69d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtabwidget.cpp`
- **Purpose:** Implements `QTabWidget` behavior by composing a `QTabBar` and `QStackedWidget`, handling page switching, layout, painting, and tab-related properties/signals.
- **Important symbols/config:** `QTabWidgetPrivate` (`tabs`, `stack`, `pos`, `shape`, corner widgets, `dirty`, `panelRect`); layout/paint paths via `setUpLayout()`, `initStyleOption()`, `updateTabBarPosition()`, `paintEvent()`; conditional APIs under `QT_CONFIG(tooltip)` / `QT_CONFIG(whatsthis)`.
- **Dependencies:** Strongly tied to `QTabBar`, `QStackedWidget`, style system (`QStyleOptionTabWidgetFrame`, style sub-elements/pixel metrics), and some private APIs (`QTabBarPrivate` base-option helper).
- **Integration role:** Core tab container in Qt Widgets; routes `QTabBar` index changes to stacked page visibility, mirrors tab operations to underlying pages, and emits public signals (`currentChanged`, close/click signals).
- **Risks:** `setTabBar()` is documented as undefined after tabs exist; layout is style-driven and can be fragile across custom styles; corner widgets are noted as unreliable for West/East positions; frequent `setUpLayout()` calls can be a hotspot.
- **Study notes:** Follow data flow `insertTab/removeTab -> tabbar + stack sync`; inspect `documentMode` branches and auto-hide logic (`tabs->autoHide() && count<=1`).

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtabwidget.h`
- **Purpose:** Public API declaration for `QTabWidget`.
- **Important symbols/config:** Properties (`tabPosition`, `tabShape`, `currentIndex`, `documentMode`, `tabsClosable`, etc.), enums `TabPosition`/`TabShape`, virtual hooks `tabInserted/tabRemoved/initStyleOption`.
- **Dependencies:** Inherits `QWidget`; forward-depends on `QTabBar`, `QStyleOptionTabWidgetFrame`; gated by `QT_REQUIRE_CONFIG(tabwidget)`.
- **Integration role:** Defines extension/customization surface for app and framework users, including signals/slots for tab navigation and UI behavior.
- **Risks:** `setTabBar()` is protected and easy to misuse timing-wise; many behaviors are style- and implementation-dependent.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtextbrowser.cpp`
- **Purpose:** Implements `QTextBrowser` as a read-mostly hypertext navigator on top of `QTextEdit`, with URL loading, anchor activation, and history stacks.
- **Important symbols/config:** `QTextBrowserPrivate` with `stack/forwardStack/home/currentURL/searchPaths`, flags (`openExternalLinks`, `openLinks`, `textOrSourceChanged`), `findFile()`, `resolveUrl()`, `activateAnchor()`, `setSource()`, `create/restoreHistoryEntry()`.
- **Dependencies:** Relies on `QTextEditPrivate` internals (`control`, `hbar`, `vbar`, viewport), `QDesktopServices`, `QWhatsThis`, `QStringDecoder`, document meta/base URL behavior.
- **Integration role:** Bridges document resources (`loadResource`) and interactive link navigation (`anchorClicked`, `highlighted`, back/forward/home/reload).
- **Risks:** URL/resource resolution may load local files from relative paths; enabling `openExternalLinks` can launch external handlers; history correctness depends on subtle `textOrSourceChanged` bookkeeping.
- **Study notes:** Key control path is `doSetSource()` (history bookkeeping) vs private `setSource()` (actual loading/parsing/rendering).

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtextbrowser.h`
- **Purpose:** Public API declaration for browser-style rich text widget.
- **Important symbols/config:** Properties (`source`, `sourceType`, `searchPaths`, `openExternalLinks`, `openLinks`), navigation slots (`backward/forward/home/reload`), virtual `doSetSource()` and `loadResource()`.
- **Dependencies:** Inherits `QTextEdit`; uses `QUrl` and `QTextDocument::ResourceType`; gated by `QT_REQUIRE_CONFIG(textbrowser)`.
- **Integration role:** Defines subclassing points for custom source handling and resource loading.
- **Risks:** `setSource()`/`doSetSource()` override contract is subtle (Qt5 vs Qt6 virtual change).

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtextedit.cpp`
- **Purpose:** Main implementation of rich/plain text editing/viewing widget, including document control, formatting APIs, event handling, layout/scrolling, IME, DnD, clipboard, and rendering.
- **Important symbols/config:** `QTextEditControl` proxy overrides MIME/resource behavior; `QTextEditPrivate` core state/methods (`adjustScrollbars`, `relayoutDocument`, `paint`, `sendControlEvent`, wrap/autoformat flags); many feature gates (`QT_CONFIG(...)`, `QT_NO_*`).
- **Dependencies:** Heavy coupling to `QWidgetTextControl`, `QTextDocument`/`QTextDocumentLayout`, `QAbstractScrollArea` scrollbars/viewport, accessibility, style/input subsystems.
- **Integration role:** Foundational text widget used directly and as base for `QTextBrowser`; central bridge between high-level API and low-level text control/document engine.
- **Risks:** Complex scrollbar/layout stabilization logic (loop guards and edge-case checks) is bug-prone; extensive event forwarding increases reentrancy/interaction complexity; resource loading override surface can be misused by subclasses.
- **Study notes:** Track architecture through `d->sendControlEvent()` and `QTextEditPrivate::control`; understand wrapping/relayout and paint/offset math first.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtextedit.h`
- **Purpose:** Public API declaration for `QTextEdit`.
- **Important symbols/config:** Rich property surface (content formats, wrapping, interaction, cursor, document, placeholder), enums `LineWrapMode` and `AutoFormattingFlag`, many virtual event handlers and extension points.
- **Dependencies:** Inherits `QAbstractScrollArea`; depends on `QTextDocument`, `QTextCursor`, `QTextOption`, `QTextFormat`; gated by `QT_REQUIRE_CONFIG(textedit)`.
- **Integration role:** Contract for editors/viewers and subclass customization (resource loading, MIME insertion, event overrides).
- **Risks:** Large API with many cross-effects (`readOnly`, `textInteractionFlags`, wrapping, undo stack), easy for consumers to create inconsistent UX if mixed incorrectly.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtextedit_p.h`
- **Purpose:** Private internal declaration of `QTextEditPrivate`.
- **Important symbols/config:** Private state for control object, wrapping/autoscroll/drag flags, placeholder and anchor state, cursor restoration, and connection array; helper methods for layout/painting/event forwarding.
- **Dependencies:** Extends `QAbstractScrollAreaPrivate`; pulls internal widget/text-control headers; marked non-API and unstable.
- **Integration role:** Internal backbone shared by `QTextEdit` and leveraged by `QTextBrowser` via overridden `resolveUrl()`.
- **Risks:** Private ABI/behavior not stable; changes here can silently impact derived internal classes.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtoolbar.cpp`
- **Purpose:** Implements `QToolBar` behavior including action/widget hosting, docking/floating, drag/move mechanics, style/polish updates, and painting.
- **Important symbols/config:** `QToolBarPrivate` drag state machine (`initDrag/startDrag/endDrag`), window-flag/state transitions, popup-collapse timing (`waitForPopup`), `actionEvent()` syncing with `QToolBarLayout`.
- **Dependencies:** Tight coupling to `QMainWindowLayout`, `QToolBarLayout`, `QWidgetAction`; platform-specific branches for macOS and drag backend.
- **Integration role:** Runtime toolbar widget that cooperates with main-window docking layout and action system.
- **Risks:** Drag/dock flow has many state transitions and platform branches; widget actions and ownership/reparenting are subtle; floating flag/window-type transitions can cause platform quirks.
- **Study notes:** Read alongside `qtoolbarlayout_p.*` and `qmainwindowlayout_p.*` for full docking/overflow behavior.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtoolbar.h`
- **Purpose:** Public API declaration for `QToolBar`.
- **Important symbols/config:** Properties (`movable`, `allowedAreas`, `orientation`, `iconSize`, `toolButtonStyle`, `floatable`), action/widget insertion APIs, visibility toggle action, style-option init hook.
- **Dependencies:** Inherits `QWidget`; integrates with `QAction`, `QMainWindow`, and style option types; gated by `QT_REQUIRE_CONFIG(toolbar)`.
- **Integration role:** Defines app-facing toolbar contract and signals for layout/state changes.
- **Risks:** Behavior differs depending on whether parented to `QMainWindow`; some widget insertion semantics (visibility via action) are non-obvious.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtoolbar_p.h`
- **Purpose:** Private declaration of `QToolBarPrivate`.
- **Important symbols/config:** Stores toolbar policy flags, icon/button style explicitness, layout pointer, drag state, popup timer, and private slots for syncing inherited style settings.
- **Dependencies:** Extends `QWidgetPrivate`; uses internal layout and event handling.
- **Integration role:** Internal state and glue between `QToolBar` public API and docking/layout internals.
- **Risks:** Non-API internals; drag state and timers are lifecycle-sensitive.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtoolbararealayout.cpp`
- **Purpose:** Implements multi-area toolbar layout engine for `QMainWindow` dock regions, including line/item sizing, moving, gap insertion, animation geometry, and state save/restore.
- **Important symbols/config:** `QToolBarAreaLayoutItem/Line/Info` and `QToolBarAreaLayout`; key methods `fitLayout`, `moveToolBar`, `gapIndex/insertGap`, `apply`, `saveState/restoreState`, `packRect/unpackRect`.
- **Dependencies:** Uses `QMainWindowLayout`, `QWidgetAnimator`, `QToolBarLayout`, style visual rect/pos for RTL, serialization via `QDataStream`.
- **Integration role:** Core algorithmic layer behind toolbar docking arrangement and persistence in main window state.
- **Risks:** State restore depends on toolbar `objectName`; serialized geometry packing is compact/legacy-sensitive; complex geometry math (RTL, dock side, preferred/min sizes) can regress easily.
- **Study notes:** Internal path convention is `[dock, line, item]`; understand gap mechanics for drag-preview behavior.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtoolbararealayout_p.h`
- **Purpose:** Private declarations for toolbar area layout classes and methods.
- **Important symbols/config:** Data structures for items/lines/areas, docking arrays, serialization and plug/unplug APIs, geometry helpers.
- **Dependencies:** Internal Qt Widgets private headers and `QWidgetAnimator`.
- **Integration role:** Defines private contract used by `QMainWindowLayout` and `QToolBar` docking implementation.
- **Risks:** Non-stable internals; small structural changes can affect serialization compatibility and docking behavior.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtoolbarextension.cpp`
- **Purpose:** Implements toolbar overflow extension button (`QToolBarExtension`) used when not all toolbar items fit.
- **Important symbols/config:** `setOrientation()` selects standard extension icon by orientation; custom `paintEvent()` clears `HasMenu` visual feature; fixed extent via `PM_ToolBarExtensionExtent`.
- **Dependencies:** `QToolButton`, style primitives/icons/options.
- **Integration role:** UI affordance for hidden toolbar actions (typically managed by toolbar layout overflow menu logic).
- **Risks:** Appearance depends on style metrics/icons; orientation/icon refresh currently keyed to explicit calls and layout-direction change handling.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qtoolbarextension_p.h`
- **Purpose:** Private declaration of `QToolBarExtension`.
- **Important symbols/config:** Minimal class with orientation state, overridden `paintEvent`, `sizeHint`, and `event`.
- **Dependencies:** Inherits `QToolButton`; gated by `QT_REQUIRE_CONFIG(toolbutton)`.
- **Integration role:** Private helper widget instantiated by toolbar internals for overflow control.
- **Risks:** Private header (non-API), so consumers should not depend on it directly.


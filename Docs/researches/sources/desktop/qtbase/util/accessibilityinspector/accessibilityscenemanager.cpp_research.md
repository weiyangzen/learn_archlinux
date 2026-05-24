# Research: sources/desktop/qtbase/util/accessibilityinspector/accessibilityscenemanager.cpp

Source group: `group-017463-a70799d66edf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/util/accessibilityinspector/accessibilityinspector.cpp`
- **Purpose:** Orchestrates the inspector runtime: creates UI windows/scenes, wires signals/slots, installs accessibility update hook, and persists geometry.
- **Important symbols/config:** `MouseInterceptingGraphicsScene`, global `sceneManager`, global `previousUpdateHandler`, global recursion guard `updateHandlerRecursion`, `accessibilityUpdateHandler(...)`, `inspectWindow(...)`, `saveWindowGeometry()`, `translateRole(...)`.
- **Dependencies:** `ScreenReader`, `OptionsWidget`, `AccessibilitySceneManager`, Qt Graphics View classes, `QAccessible::installUpdateHandler`, `QSettings`, `QTimer`.
- **Integration role:** Central composition root connecting event source (mouse + QAccessible updates) to scene/tree rendering and screen-reader selection/activation.
- **Risks:** Global singleton-like state (`sceneManager`, handler pointers) is non-reentrant and lifetime-fragile; update handler is installed but not explicitly restored on teardown; typoed setting key `"accessiblityGeometry"` and signal `mouseDobleClicked`; old-style `SIGNAL/SLOT` strings reduce compile-time safety.
- **Study notes:** This file defines runtime control flow; trace from `inspectWindow()` to understand complete signal graph and startup sequence.

## `sources/desktop/qtbase/util/accessibilityinspector/accessibilityinspector.h`
- **Purpose:** Declares inspector coordinator and mouse-intercepting scene subclass API.
- **Important symbols/config:** `AccessibilityInspector` members for options/view/tree/screenreader; `MouseInterceptingGraphicsScene` signals `mousePressed` and `mouseDobleClicked`.
- **Dependencies:** `QObject`, `QGraphicsScene`, `QAccessible`, forward declarations of major collaborators.
- **Integration role:** Defines ownership boundaries and interaction points used by `main.cpp` and manager/screenreader components.
- **Risks:** Raw pointer members with manual deletion contract; misspelled signal name propagates through API.
- **Study notes:** Useful as component map for navigating the utility.

## `sources/desktop/qtbase/util/accessibilityinspector/accessibilityinspector.pri`
- **Purpose:** Shared qmake include listing module and source/header composition.
- **Important symbols/config:** `QT += declarative`, `INCLUDEPATH += $$PWD`, optional commented `uitools` define/module, header/source lists.
- **Dependencies:** qmake project system; Qt Declarative module required at build time.
- **Integration role:** Reusable build fragment consumed by `accessibilityinspector.pro`.
- **Risks:** `QtUiTools` usage in `main.cpp` implies `uitools` module dependency; it is commented out here, so successful build depends on broader qtbase build context.
- **Study notes:** First place to check module/link errors and file inclusion drift.

## `sources/desktop/qtbase/util/accessibilityinspector/accessibilityinspector.pro`
- **Purpose:** Top-level qmake project entry for the utility binary.
- **Important symbols/config:** `include(accessibilityinspector.pri)`, `SOURCES += main.cpp`, `CONFIG += console`.
- **Dependencies:** qmake and whatever modules are imported via `.pri`.
- **Integration role:** Minimal wrapper that binds shared source list plus executable entry point.
- **Risks:** None major; dependency correctness mostly delegated to `.pri`.
- **Study notes:** Confirms app is console-enabled (debug prints visible).

## `sources/desktop/qtbase/util/accessibilityinspector/accessibilityscenemanager.cpp`
- **Purpose:** Implements accessibility model visualization for overlay scene and tree scene; handles incremental updates from accessibility events.
- **Important symbols/config:** `populateAccessibilityScene`, `populateAccessibilityTreeScene`, `handleUpdate`, `updateItemFlags`, `computeLevels`, `addGraphicsItems`, filtering options (`hideInvisible/offscreen/pane/nullObject/nullRect`), selection highlighting via yellow brush.
- **Dependencies:** `QAccessibleInterface` traversal, `QGraphics*` items/scenes, `OptionsWidget`, `translateRole`.
- **Integration role:** Core rendering/logic engine translating accessibility hierarchy + events into interactive visual artifacts.
- **Risks:** Recursive traversal can be expensive on large trees; possible null deref if `m_optionsWidget/m_view/m_scene` not set before calls; in `ScrollingEnd`, `updateItem(m_graphicsItems.value(object), interface)` reuses parent `interface` for child objects (likely wrong rect source); heavy `m_view->update()` calls can cause repaint churn.
- **Study notes:** Event-specific paths in `handleUpdate` are key for behavior debugging; compare full repopulate vs incremental update branches.

## `sources/desktop/qtbase/util/accessibilityinspector/accessibilityscenemanager.h`
- **Purpose:** Declares scene manager API, internal tree-layout data model, and state containers.
- **Important symbols/config:** Setter injection for window/views/scenes/options; slots for populate/update/select/scale; `TreeItem` struct capturing computed hierarchy node metadata and layout width.
- **Dependencies:** `<QtGui>`, `optionswidget.h`, Qt containers (`QHash`, `QSet`, `QList`).
- **Integration role:** Contract between inspector orchestrator and visualization logic.
- **Risks:** Raw state pointers assume strict initialization order; no explicit ownership semantics documented.
- **Study notes:** Good reference for mutable state and caching (`m_graphicsItems`, `m_animatedObjects`).

## `sources/desktop/qtbase/util/accessibilityinspector/main.cpp`
- **Purpose:** CLI entry point that loads a `.ui` or `.qml` target window and launches inspector against it.
- **Important symbols/config:** Usage contract `accessebilityInspector [ui|qml] [Option]`; conditional quick backend path via `QT_ACCESSIBILITY_INSPECTOR_SCENE_GRAPH`; `QDeclarativeView`/optional `QSGView`; geometry save on exit.
- **Dependencies:** Qt GUI app stack, `QtDeclarative`, `QtUiTools::QUiLoader`, `AccessibilityInspector`.
- **Integration role:** Bridges user-supplied artifact to inspector runtime.
- **Risks:** `window` may remain uninitialized on load failure/unknown extension path and still be used; no file-open/load error checks for `.ui`; spelling errors in usage text reduce polish.
- **Study notes:** Input-mode logic here determines which runtime object tree accessibility is inspecting.

## `sources/desktop/qtbase/util/accessibilityinspector/optionswidget.cpp`
- **Purpose:** Translation unit placeholder; implementation is inline in header.
- **Important symbols/config:** Only includes `optionswidget.h`.
- **Dependencies:** None beyond header.
- **Integration role:** Keeps build systems expecting a `.cpp` satisfied.
- **Risks:** Inline-heavy header can increase rebuild cost.
- **Study notes:** Real behavior lives entirely in `optionswidget.h`.

## `sources/desktop/qtbase/util/accessibilityinspector/optionswidget.h`
- **Purpose:** Defines controls for filtering/refreshing inspector visuals and toggling text-to-speech.
- **Important symbols/config:** Buttons/checkboxes for refresh and visibility filters, `m_enableTextToSpeach`, hidden-from-layout `m_scale` slider, signals `optionsChanged/refreshClicked/scaleChanged`.
- **Dependencies:** `QtGui`, `QtWidgets`.
- **Integration role:** UI control surface consumed by `AccessibilitySceneManager` and `ScreenReader`.
- **Risks:** Constructor does all wiring inline (less testable); typo `Speach` repeated in API; slider configured but not added to layout (effectively disabled UI).
- **Study notes:** Option getters directly drive filtering in `updateItemFlags`; toggles are immediate via signal fan-out.

## `sources/desktop/qtbase/util/accessibilityinspector/screenreader.cpp`
- **Purpose:** Implements touch-hit-testing over accessibility tree, selection signaling, optional speech output, and activation action.
- **Important symbols/config:** `touchPoint` + delayed `processTouchPoint`, guard-based descent using `childAt`, `activate()` calling `QAccessibleActionInterface::pressAction`, `speak()` shelling out to `/usr/bin/festival`.
- **Dependencies:** `QAccessible`, `QTimer`, `QProcess`, `OptionsWidget`.
- **Integration role:** Converts scene interactions into accessibility focus/activation operations and feedback.
- **Risks:** Constructor bug: local `bool activateCalled = false;` shadows member `m_activateCalled` (member may remain uninitialized until first touch); `activate()` assumes `actionInterface()` exists; speech path uses fixed temp filename and external binary without error handling.
- **Study notes:** Timing coupling (200ms singleShot) is central to single-tap vs double-tap behavior.

## `sources/desktop/qtbase/util/accessibilityinspector/screenreader.h`
- **Purpose:** Declares lightweight screen-reader helper for touch-based accessibility exploration.
- **Important symbols/config:** `setRootObject`, `touchPoint`, `activate`, `processTouchPoint`, `selected(QObject*)`, internal state pointers and touch point cache.
- **Dependencies:** `QObject`, `QAccessible`, `QAccessibleBridge`, forward-declared `OptionsWidget`.
- **Integration role:** Interface boundary between scene events and accessibility action/speech behavior.
- **Risks:** Raw interface pointers depend on target object lifetime; no explicit null-check contract in public API.
- **Study notes:** Header comments document intended platform assumption: Unix + Festival TTS backend.


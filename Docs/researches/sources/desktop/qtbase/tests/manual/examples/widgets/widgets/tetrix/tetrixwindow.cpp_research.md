# Research: sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/tetrixwindow.cpp

Source group: `group-017179-17a837cf19b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/CMakeLists.txt`
- **Purpose:** Defines the Qt 6 CMake build/install for the Tetrix widget example.
- **Important symbols/configuration:** `project(tetrix)`, `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(...)`, `WIN32_EXECUTABLE`, `MACOSX_BUNDLE`, `INSTALL_EXAMPLESDIR`/`INSTALL_EXAMPLEDIR`.
- **Dependencies:** Qt6 Core/Gui/Widgets modules and standard Qt CMake API (`qt_standard_project_setup`).
- **Integration role:** Entry point for modern Qt build systems; assembles all source files and installs example artifact into Qt examples tree.
- **Risks:** Install path is configurable and may diverge from expected packaging layout; platform bundle flags can change runtime behavior on macOS/Windows.
- **Study notes:** Compare with `tetrix.pro` for dual build-system maintenance (CMake vs qmake).

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/main.cpp`
- **Purpose:** Minimal application bootstrap.
- **Important symbols/configuration:** `QApplication app`, `TetrixWindow window`, `window.show()`, `app.exec()`.
- **Dependencies:** `QApplication` (Widgets event loop) and `TetrixWindow`.
- **Integration role:** Connects UI class graph to process lifecycle.
- **Risks:** None significant; standard Qt main.
- **Study notes:** Useful as canonical Qt Widgets startup pattern.

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/tetrix.pro`
- **Purpose:** Legacy qmake project definition for same example.
- **Important symbols/configuration:** `QT += widgets`, `HEADERS`, `SOURCES`, install target path `$$[QT_INSTALL_EXAMPLES]/widgets/widgets/tetrix`.
- **Dependencies:** qmake toolchain and Qt Widgets module.
- **Integration role:** Backward-compatible build path where CMake is not used.
- **Risks:** File list drift vs CMakeLists can cause inconsistent builds.
- **Study notes:** Good artifact to track transition from qmake to CMake in Qt examples.

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/tetrixboard.cpp`
- **Purpose:** Core game engine + rendering + input/timer handling for Tetris board.
- **Important symbols/configuration:** `start()`, `pause()`, `paintEvent()`, `keyPressEvent()`, `timerEvent()`, `removeFullLines()`, `newPiece()`, `tryMove()`, `drawSquare()`, state flags (`isStarted`, `isPaused`, `isWaitingAfterLine`), scoring/level counters.
- **Dependencies:** `QFrame`, `QPainter`, `QKeyEvent`, `QBasicTimer` behavior via `timerEvent`; `TetrixPiece` model; `QLabel` for next-piece preview.
- **Integration role:** Produces gameplay state and emits UI-facing signals (`scoreChanged`, `levelChanged`, `linesRemovedChanged`) consumed by `TetrixWindow`.
- **Risks:** Magic scoring constants (`+7`, `+10*numFullLines`) and speed formula in header can be hard to tune; no wall-kick logic for rotations; high levels can drive timer interval very low.
- **Study notes:** Board storage is flat array indexed by `shapeAt(x,y)`; line clear uses in-place row compaction; pause/game-over behavior is event-loop/timer driven.

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/tetrixboard.h`
- **Purpose:** Declares board widget API, signals, and game state internals.
- **Important symbols/configuration:** `BoardWidth=10`, `BoardHeight=22`, helper methods `timeoutTime()`, `squareWidth()/squareHeight()`, signal interface for score/level/lines.
- **Dependencies:** `QFrame`, `QBasicTimer`, `QPointer<QLabel>`, `TetrixPiece`.
- **Integration role:** Contract between board logic and surrounding UI; slots (`start`, `pause`) are wired to buttons.
- **Risks:** Inline helpers depend on current widget geometry; timer interval formula `1000/(1+level)` can approach 0 at extreme levels.
- **Study notes:** `QPointer` for `nextPieceLabel` is a safety choice against dangling UI pointers.

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/tetrixpiece.cpp`
- **Purpose:** Implements piece geometry, random selection, and rotation transforms.
- **Important symbols/configuration:** `coordsTable[8][4][2]` (canonical tetromino definitions), `setRandomShape()`, `rotatedLeft()/rotatedRight()`, min/max axis bounds.
- **Dependencies:** QtCore utilities (`QRandomGenerator`, `qMin`, `qMax`).
- **Integration role:** Stateless-ish value object used by board for collision, spawn placement, and preview drawing.
- **Risks:** Shape definitions are hard-coded and fragile to manual edits; random choice is uniform only across 7 non-empty shapes (no bag system).
- **Study notes:** Rotation is pure coordinate transform around implicit origin; square is rotation-invariant short-circuit.

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/tetrixpiece.h`
- **Purpose:** Defines tetromino enum and lightweight piece class interface.
- **Important symbols/configuration:** `enum TetrixShape` order must match `coordsTable`; accessor/mutator API for 4 block coordinates.
- **Dependencies:** None beyond C++ core.
- **Integration role:** Shared domain model between board logic and rendering.
- **Risks:** Enum-table coupling is implicit, so reorder/additions require synchronized updates in `.cpp`.
- **Study notes:** Constructor initializes `NoShape`, making invalid/empty state explicit.

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/tetrixwindow.cpp`
- **Purpose:** Builds the surrounding game UI (score/level/lines displays, buttons, next-piece panel) and wires signals/slots.
- **Important symbols/configuration:** `TetrixBoard *board`, `QLCDNumber` widgets, `QPushButton` controls, `QGridLayout`, signal connections to `QLCDNumber::display`.
- **Dependencies:** Qt Widgets (`QGridLayout`, `QLabel`, `QLCDNumber`, `QPushButton`), `qApp` for quit.
- **Integration role:** Composition root for gameplay widget and status/control widgets.
- **Risks:** Fixed initial window size (`resize(550, 370)`) may not scale ideally across DPI/layout contexts.
- **Study notes:** Buttons use `Qt::NoFocus` so keyboard focus stays on board for gameplay controls.

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/tetrix/tetrixwindow.h`
- **Purpose:** Declares top-level window class and owned UI members.
- **Important symbols/configuration:** `createLabel()` helper, pointers to board/LCD/buttons.
- **Dependencies:** `QWidget` plus forward declarations (`QLCDNumber`, `QLabel`, `QPushButton`, `TetrixBoard`).
- **Integration role:** Public constructor provides single entry to instantiate complete UI.
- **Risks:** Raw pointers rely on Qt parent-child ownership correctness (standard pattern, but worth remembering in refactors).
- **Study notes:** Header keeps compile-time coupling low via forward declarations.


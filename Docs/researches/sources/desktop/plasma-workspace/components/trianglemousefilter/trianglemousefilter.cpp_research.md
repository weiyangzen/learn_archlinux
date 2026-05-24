# Research: sources/desktop/plasma-workspace/components/trianglemousefilter/trianglemousefilter.cpp

Source group: `group-012507-7f7df39b5cfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/components/trianglemousefilter/CMakeLists.txt`
- **Purpose**: Builds and registers a QML module plugin `org.kde.plasma.workspace.trianglemousefilter` (v1.0), wires logging category, and defines a QML test.
- **Important symbols/config**:
  - `ecm_add_qml_module(trianglemousefilterplugin ...)` with `GENERATE_PLUGIN_SOURCE`.
  - Source inclusion: `trianglemousefilter.cpp`.
  - Logging category via `ecm_qt_declare_logging_category` (`kde.trianglemousefilter`, default `Info`).
  - Links: `Qt::Core`, `Qt::Quick`, `Qt::Qml`.
  - Test macro `qtquick_add_tests(...)` runs `qmltestrunner` with `-import ${CMAKE_BINARY_DIR}/bin`.
  - Test env sets `LD_PRELOAD=${LIBASAN_PATH}` from `gcc -print-file-name=libasan.so`.
- **Dependencies**: KDE ECM macros, Qt Quick/QML/Core, CTest, `qmltestrunner`, and GCC runtime lookup for ASan path.
- **Integration role**: Entry point for packaging this component as a reusable QML import plus CI test registration.
- **Risks**:
  - Test setup assumes `gcc` and Linux-style `LD_PRELOAD`; may be brittle on non-GCC/non-Linux setups.
  - Custom macro shadows expected behavior and could diverge from upstream Qt test helper patterns.
- **Study notes**: Verify where this module is imported in Plasma UI and whether test runner import path matches install/runtime layout.

### `sources/desktop/plasma-workspace/components/trianglemousefilter/trianglemousefilter.cpp`
- **Purpose**: Implements hover-event interception logic to keep submenu hover stable while cursor moves toward a target edge (triangle-based filtering).
- **Important symbols/config**:
  - `childMouseEventFilter(...)`: core decision path for `HoverEnter/HoverMove/HoverLeave`.
  - State: `m_interceptedHoverItem`, `m_interceptionPos`, `m_lastCursorPosition`, `m_lastTimestamp`.
  - Timeout reset (`m_resetTimer`) clears interception and can resend deferred hover events.
  - Metrics used before geometric check:
    - Direction metric based on `Qt::Edge`.
    - Velocity metric against `VELOCITY_THRESHOLD`.
  - Geometric filter: `filterContains(...)` builds a `QPolygonF` triangle using interception point + chosen edge (+ optional `m_secondaryPoint`).
  - Event replay: `resendHoverEvents(...)` manually sends synthetic `HoverEnter`/`HoverMove` to intercepted item via `qApp->sendEvent`.
- **Dependencies**: Qt event system (`QHoverEvent`, `QQuickItem` mapping), `QPolygonF`, `QTimer`, app event dispatch.
- **Integration role**: Runtime behavior engine backing the QML type; mediates child hover handling in menu/list hover UX.
- **Risks**:
  - Velocity expression uses `pow(x,2) + pow(y,2) / deltaTime` (only `y` term divided by time due to precedence), which may not reflect intended speed metric.
  - Synthetic event resend logic depends on valid/interpretable stored positions; subtle ordering bugs are possible.
  - No leave-event filtering (as seen in test expectations) can cause transient hover state mismatch.
- **Study notes**: Cross-check intended math/threshold semantics with design docs or commit history; test edge cases for zero timestamps, rapid jitter, and edgeLine overrides.

### `sources/desktop/plasma-workspace/components/trianglemousefilter/trianglemousefilter.h`
- **Purpose**: Declares the `TriangleMouseFilter` QQuickItem and QML-facing properties controlling hover filtering behavior.
- **Important symbols/config**:
  - `QML_ELEMENT` exposes type to QML module.
  - QML properties:
    - `active`
    - `filterTimeOut` (default 300 ms; negative disables timeout)
    - `edge` (`Qt::Edge`, default `RightEdge`)
    - `edgeLine` (`QList<int>` x1,y1,x2,y2 override)
    - `blockFirstEnter`
    - `secondaryPoint`
  - Internal constants: `VELOCITY_THRESHOLD = 0.1`, `JITTER_THRESHOLD = 5`.
  - Helper struct `InterceptedQuickItemData` stores intercepted item + optional intercepted enter position.
- **Dependencies**: Qt Quick/QML object model, `QTimer`, `QPointer`, `std::optional`.
- **Integration role**: Contract surface for QML consumers to tune filtering behavior per layout direction/geometry/use-case.
- **Risks**:
  - Signal/property typo consistency: `filterTimeOut` uses notifier `filterTimoutChanged` (misspelling); works if consistent but increases maintenance/API confusion.
  - `secondaryPoint` ignores `(0,0)` sentinel, which can collide with valid coordinate usage if `(0,0)` is meaningful.
- **Study notes**: Confirm public API stability expectations before renaming typoed notifier/property identifiers.

### `sources/desktop/plasma-workspace/components/trianglemousefilter/tst_triangleFilter.qml`
- **Purpose**: QML integration test validating triangle-filter behavior across a small stacked `MouseArea` layout.
- **Important symbols/config**:
  - Imports module `org.kde.plasma.workspace.trianglemousefilter`.
  - Test fixture: `TriangleMouseFilter` with `edge: Qt.RightEdge`, 300x300 area, 3 hover-enabled rows.
  - `test_triangle_filter()` simulates mouse path and checks `containsMouse` transitions, including delayed handoff after `wait(500)`.
- **Dependencies**: `QtTest` mouse simulation APIs and the built QML plugin import path configured by CMake test command.
- **Integration role**: Guards expected UX behavior: diagonal movement toward submenu should suppress premature hover switch, but timeout eventually releases.
- **Risks**:
  - Timing-based assertion (`wait(500)` vs default timeout 300) may be flaky under slow CI or event-loop variance.
  - Test validates one edge (`RightEdge`) and a narrow geometry, leaving other edge modes under-covered.
- **Study notes**: Add parameterized cases for all `Qt::Edge` values and for `blockFirstEnter`, custom `edgeLine`, and `secondaryPoint`.


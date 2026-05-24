# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/geometry-fullscreen.dat

Source group: `group-016769-d2ba81287984`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/.gitignore`
- **Purpose:** Ignores local build artifact `tst_qwidget` for this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qwidget`.
- **Dependencies:** Tied to test executable naming from CMake target.
- **Integration role:** Keeps repo clean during local/CI test builds by excluding generated binary.
- **Risks:** If executable name changes, ignore rule may become stale and artifacts may appear in git status.
- **Study notes:** Cross-check with `qt_internal_add_test(tst_qwidget ...)` in CMake to confirm naming alignment.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/BLACKLIST`
- **Purpose:** Platform/environment-specific suppression list for known failing/flaky `tst_qwidget` test cases.
- **Important symbols/config:** Sectioned by test function names (e.g., `[render_windowOpacity]`, `[activateWindow]`) with selectors like `android`, `wayland`, `macos arm`, `macos-26`; includes bug references (`QTBUG-87668`, `QTBUG-142157`, `QTBUG-124291`).
- **Dependencies:** Consumed by Qt test infrastructure that interprets blacklist syntax and environment tags.
- **Integration role:** Stabilizes CI by gating expected failures per platform backend/windowing system.
- **Risks:** Suppressions can hide regressions if not retired; tag granularity (`macos-26`, `macos ci`) can drift from actual CI labels.
- **Study notes:** Prioritize auditing large clusters (`android`, `wayland`) and bug-tagged entries to determine if suppressions can be removed.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/CMakeLists.txt`
- **Purpose:** Defines build/test target `tst_qwidget` and associated test data for QWidget kernel auto-tests.
- **Important symbols/config:**  
  - Conditional standalone setup (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`, `find_package(Qt6BuildInternals ...)`).  
  - `qt_internal_add_test(tst_qwidget ...)` with `tst_qwidget.cpp`.  
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::TestPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.  
  - `TESTDATA` + `BUILTIN_TESTDATA` for geometry `.dat` files and `hellotr_la.qm`.  
  - Platform extensions: AIX `-fpermissive`; WIN32 links `gdi32`, `user32`.
- **Dependencies:** Qt internal CMake APIs and private Qt modules; OS-specific system libs on Windows.
- **Integration role:** Central build orchestration for this test suite, including runtime fixture packaging.
- **Risks:** Reliance on private Qt libs increases coupling to internal ABI/API; platform-specific compile/link flags may mask portability issues.
- **Study notes:** `BUILTIN_TESTDATA` suggests data may be embedded, useful when tracing how binary fixtures are loaded during tests.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/geometry-fullscreen.dat`
- **Purpose:** Binary fixture likely representing serialized widget/window geometry state for fullscreen scenario.
- **Important symbols/config:** Non-text `.dat`; no human-readable fields in provided view.
- **Dependencies:** Expected to be read by tests in `tst_qwidget.cpp` (not provided here), likely through Qt geometry/state restore APIs.
- **Integration role:** Input dataset for geometry persistence/restore behavior coverage.
- **Risks:** Binary fixtures are opaque and brittle across serialization format/version changes.
- **Study notes:** Compare with `geometry.dat` and `geometry-maximized.dat` in tests to infer scenario-to-scenario deltas.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/geometry-maximized.dat`
- **Purpose:** Binary fixture likely for maximized window geometry/state restore testing.
- **Important symbols/config:** Opaque binary `.dat` content.
- **Dependencies:** Same geometry/state loading path as other geometry fixtures.
- **Integration role:** Provides alternate persisted-state input to validate maximize-specific behavior.
- **Risks:** Hard to review manually; failures may be difficult to diagnose without tooling to decode saved state.
- **Study notes:** Treat as paired dataset with fullscreen/normal geometry files when analyzing `saveRestoreGeometry`/`normalGeometry` tests.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/geometry.dat`
- **Purpose:** Baseline binary geometry fixture (likely normal windowed state).
- **Important symbols/config:** Binary payload; not self-describing in text form.
- **Dependencies:** Loaded by QWidget geometry persistence tests.
- **Integration role:** Canonical reference state used alongside maximized/fullscreen variants.
- **Risks:** If fixture generation assumptions change (screen size/DPI/window frame metrics), expected behavior may become platform-sensitive.
- **Study notes:** Investigate whether tests validate exact bytes or semantic fields after deserialize.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/hellotr_la.qm`
- **Purpose:** Qt translation catalog fixture used for i18n behavior tests in QWidget context.
- **Important symbols/config:** Binary `.qm` contains strings including `Hello world!`, plural form `Hello %n world(s)!`, context `QPushButton`, and German translations (`Hallo Welt!`, `Hallo %n Welten!`).
- **Dependencies:** Qt translation system (`QTranslator`/`QLocale`) and test code paths loading this `.qm`.
- **Integration role:** Enables deterministic checks of translated UI text and plural handling.
- **Risks:** Compiled translation files are opaque; source `.ts` is not present here, so maintenance/debug requires reverse trace or regeneration pipeline.
- **Study notes:** Presence of singular/plural entries suggests tests likely verify `%n` pluralization behavior, not just static string replacement.


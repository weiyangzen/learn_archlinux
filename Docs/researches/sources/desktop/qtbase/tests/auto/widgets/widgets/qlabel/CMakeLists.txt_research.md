# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qlabel/CMakeLists.txt

Source group: `group-016810-b9b87d949d8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qlabel/.gitignore`
**Purpose:** Ignore the built test executable `tst_qlabel` in this test directory.

**Important symbols/configuration:** Single ignore entry `tst_qlabel`.

**Dependencies:** Depends on local build workflows that place test binaries in-source (or copied into source tree).

**Integration role:** Keeps repository clean when running this specific Qt autotest locally.

**Risks:** If build output name changes, stale binaries may stop being ignored.

**Study notes:** Minimal file; mostly build-hygiene metadata.

---

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qlabel/BLACKLIST`
**Purpose:** Disable a known flaky/failing test case on selected platforms.

**Important symbols/configuration:**  
- Section `[linkHoverLeave]`  
- Blocked platforms: `darwin`, `android`  
- Comment references `QTQAINFRA-7765`.

**Dependencies:** Qt test blacklist mechanism and CI test runner honoring blacklist rules.

**Integration role:** Stabilizes CI by suppressing `linkHoverLeave` where event simulation behavior differs.

**Risks:** Can mask regressions if issue is fixed but blacklist remains.

**Study notes:** Revisit when infra bug is resolved; blacklist scope is narrow (single test function).

---

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qlabel/CMakeLists.txt`
**Purpose:** Build and register the `tst_qlabel` widget test plus bundle data assets.

**Important symbols/configuration:**  
- Standalone test bootstrap via `Qt6BuildInternals` when outside full Qt build.  
- `file(GLOB_RECURSE ...)` collects `testdata/*` and all `*.png`.  
- `qt_internal_add_test(tst_qlabel ...)` with sources and private/public Qt libs.

**Dependencies:** `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`; Qt internal test macros.

**Integration role:** Connects this test to Qt’s autotest infrastructure and ensures PNG fixtures are available at runtime via `QFINDTESTDATA`.

**Risks:** Recursive globbing may unintentionally include extra PNGs, changing testdata set silently.

**Study notes:** Private library linkage indicates tests validate behavior beyond strict public API.

---

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qlabel/green.png`
**Purpose:** Image fixture used by movie/pixmap behavior tests (notably repaint/resize path).

**Important symbols/configuration:** PNG, indexed-color (`PLTE`), IHDR indicates 50×50.

**Dependencies:** Loaded by `QMovie::setFileName(QFINDTESTDATA("green.png"))`.

**Integration role:** Second frame/source image in `task226479_movieResize` to verify repaint region updates when movie source changes.

**Risks:** Any size/palette/content change can alter paint-region expectations and make timing-sensitive tests flaky.

**Study notes:** Treated as deterministic visual input for widget painting assertions.

---

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qlabel/red.png`
**Purpose:** Base red image fixture for movie-loading tests.

**Important symbols/configuration:** PNG, indexed-color, IHDR indicates 100×100.

**Dependencies:** Used by `task226479_movieResize` via `QMovie`.

**Integration role:** Initial movie source before switching to `green.png`, helping detect full repaint behavior on source change.

**Risks:** Modifying dimensions/content may invalidate implicit assumptions in paint/update tests.

**Study notes:** Also acts as reference counterpart to `red@2x.png` naming pattern.

---

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qlabel/red@2x.png`
**Purpose:** High-DPI asset fixture for device pixel ratio (DPR) handling tests.

**Important symbols/configuration:** Filename suffix `@2x` is key; PNG payload appears same dimensions as `red.png` but DPR is inferred by loader naming convention.

**Dependencies:** Used by `taskQTBUG_48157_dprPixmap` and `taskQTBUG_48157_dprMovie`.

**Integration role:** Verifies `QPixmap`/`QMovie` report DPR `2.0` and that `QLabel::sizeHint()` uses device-independent size.

**Risks:** Renaming/removing `@2x` semantics breaks DPR assertions even if image bytes remain valid.

**Study notes:** Critical fixture for regression coverage of QTBUG-48157.

---

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qlabel/tst_qlabel.cpp`
**Purpose:** Comprehensive automated test suite for `QLabel` behavior across text handling, interaction, sizing, painting, DPI, and historical bug regressions.

**Important symbols/configuration:**  
- Test class `tst_QLabel` with many `private slots` test cases.  
- Helper `Widget` event-capturing subclass and local `MouseEventWidget` subclass.  
- Conditional compilation gates: `QT_CONFIG(shortcut)`, `!Q_OS_DARWIN`, `!QT_NO_CONTEXTMENU`.  
- Uses `QTEST_MAIN(tst_QLabel)` and data-driven tests (`*_data` + `QFETCH`).  
- Explicit bug-regression tests: `QTBUG-7902`, `QTBUG-48157`, `QTBUG-110055`, `QTBUG-143965`, `QTBUG-82954`.

**Dependencies:**  
- Qt Test framework (`QTest`, `QSignalSpy`, `QTRY_COMPARE`, `QEXPECT_FAIL`, `QSKIP`).  
- Qt Widgets/GUI/Core classes (`QLabel`, `QMovie`, `QLayout`, `QContextMenuEvent`, etc.).  
- Private APIs: `private/qlabel_p.h`, `QtWidgets/private/qapplication_p.h`.

**Integration role:** Guards QLabel contract/behavior in CI, including platform nuances (focus, event propagation, context menu acceptance, mnemonic rendering, resource provider callbacks, high-DPI size hints).

**Risks:**  
- UI-event simulation can be platform/QPA sensitive; already evidenced by blacklist and runtime `QSKIP`.  
- Timing-based checks (`qWait`, async event processing) can introduce flaky behavior.  
- Private API usage increases maintenance burden when internals change.

**Study notes:**  
- Good map of QLabel edge cases and expected semantics under different `TextInteractionFlags`.  
- `linkHoverLeave` setup reveals subtle Enter/Leave/mouse-tracking dependency chain.  
- DPR tests rely on asset naming conventions, not only pixel dimensions.


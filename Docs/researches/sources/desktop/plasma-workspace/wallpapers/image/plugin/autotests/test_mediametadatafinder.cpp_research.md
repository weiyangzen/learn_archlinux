# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/test_mediametadatafinder.cpp

Source group: `group-013176-aa42a4cd0165`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/CMakeLists.txt`
**Purpose:** Defines the wallpaper image plugin autotest targets and their link/runtime setup.  
**Important symbols/config:** `ecm_add_test(...)`, explicit `add_executable(testimagebackend ...)`, `add_test(... -import ${CMAKE_BINARY_DIR}/bin -input tst_imagebackend.qml)`, shared include dirs into plugin parent.  
**Dependencies:** Qt Test/Qml/QuickTest, `plasma_wallpaper_imageplugin_static`, `PW::KWorkspace`, ECM test macros.  
**Integration role:** Connects C++ unit tests plus QML QuickTest into CTest; validates both backend logic and frontend/QML behavior.  
**Risks:** Manual setup for `testimagebackend` differs from `ecm_add_test`; drift risk if import path/test command conventions change.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/commontestdata.h`
**Purpose:** Centralizes shared test constants and odd-path filename handling used across many tests.  
**Important symbols/config:** `ImageBackendTestData::*Count`, canonical filenames/package names, custom accent test package paths, macros `renameBizarreFile` / `restoreBizarreFile`.  
**Dependencies:** `QFile`, `QString`, QtTest assertions via `QVERIFY` inside macros.  
**Integration role:** Keeps fixture expectations consistent and enables cross-platform handling for backslash filename edge case.  
**Risks:** Macro-based setup/teardown is order-sensitive; failing restore could poison later tests. Hardcoded counts require sync with fixture tree.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/test_imagefinder.cpp`
**Purpose:** Verifies `ImageWallpaper::findAll` discovers valid images and excludes hidden/non-eligible entries.  
**Important symbols/config:** `initTestCase/cleanupTestCase` rename/restore bizarre file; compares against `defaultImageCount` and specific expected paths.  
**Dependencies:** `finder/imagefinder.h`, `QDir`, `QSignalSpy`, QtTest.  
**Integration role:** Guards file discovery behavior feeding image list/model layers.  
**Risks:** Comment says “total 2” but assertions expect 5; stale comment can mislead future maintenance.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/test_imagelistmodel.cpp`
**Purpose:** Exercises `ImageListModel` load/index/data/add/remove/local-delete behavior and role updates.  
**Important symbols/config:** Uses `QProperty<bool> m_usedInConfig`; validates `ImageRoles` (`DisplayRole`, `AuthorRole`, `SourceRole`, `RemovableRole`, `PendingDeletionRole`); `HAVE_KExiv2` conditional metadata behavior.  
**Dependencies:** `imagelistmodel.h`, `mediametadatafinder.h`, `KIO/PreviewJob`, `QStandardPaths` test mode.  
**Integration role:** Verifies user-facing image list semantics and mutation flows used by wallpaper config UI.  
**Risks:** Asynchronous waits (`wait(10s)`) may be timing-fragile; tests access internal members (`m_removableWallpapers`) coupling to implementation details.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/test_imageproxymodel.cpp`
**Purpose:** Validates merged proxy model over image+package sources, including reload, add/remove, and filesystem watch reactions.  
**Important symbols/config:** Checks `sourceModels`, `loading()`, `m_imageModel`, `m_packageModel`, `m_dirWatch`, `m_pendingAddition`; `m_modelNum=2`.  
**Dependencies:** `imageproxymodel.h`, `imagelistmodel.h`, `packagelistmodel.h`, `KIO::copy`, Qt model signals.  
**Integration role:** Covers aggregation layer likely backing slideshow/source pickers with live directory updates.  
**Risks:** Heavy reliance on internals and KDirWatch behavior can break with refactors; filesystem-event timing can cause flakiness.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/test_mediametadatafinder.cpp`
**Purpose:** Smoke-tests metadata extraction from an image file.  
**Important symbols/config:** `MediaMetadata::read(...)`; `HAVE_KExiv2` gated checks for title/author.  
**Dependencies:** `mediametadatafinder.h`, QtTest, optional KExiv2 build config.  
**Integration role:** Ensures metadata pipeline feeding display/author roles works when EXIF support is enabled.  
**Risks:** In non-KExiv2 builds, assertions are minimal; regressions in fallback/empty metadata paths may go unnoticed.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/test_packagefinder.cpp`
**Purpose:** Tests wallpaper package discovery and resolution-based preferred-image selection, plus selector extraction.  
**Important symbols/config:** Data-driven `testFindPreferredSizeInPackage_data`, `WallpaperPackage::findPreferredImageInPackage`, `WallpaperPackage::findAll`, `selectors()`.  
**Dependencies:** `finder/packagefinder.h`, `KPackage::PackageLoader`, QtTest data tables.  
**Integration role:** Validates package-based wallpapers (including dark/light assets) and resolution matching logic used at runtime.  
**Risks:** Expected resolution mapping is policy-heavy; algorithm changes require broad fixture/table updates. Ordering assumptions rely on folder sort behavior.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/test_packagelistmodel.cpp`
**Purpose:** Mirrors image-list tests for `PackageListModel`: load, data/index, add/remove, local package deletion.  
**Important symbols/config:** Validates package metadata display strings, `ImageRoles`, `m_usedInConfig` behavior, and removable tracking.  
**Dependencies:** `packagelistmodel.h`, `mediametadatafinder.h`, `KIO::copy`, `KIO::PreviewJob`, `QStandardPaths`.  
**Integration role:** Protects package wallpaper UX/state transitions in config UI.  
**Risks:** Internal-member assertions (`m_removableWallpapers`) increase brittleness; async waits and filesystem operations can be environment-sensitive.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/test_slidefiltermodel.cpp`
**Purpose:** Validates slideshow filtering/sorting logic across deterministic modes and randomized mode under add/remove churn.  
**Important symbols/config:** `SortingMode::{Alphabetical,...,Random}`, `m_sortingFoldersFirst`, Monte Carlo distribution check (`1000` invalidations, bounds `200..400`), bug regression for random order stability (`BUG473088`).  
**Dependencies:** `SlideModel`, `SlideFilterModel`, Qt model signals, filesystem copy/remove.  
**Integration role:** Ensures slideshow order behavior and random-order state consistency seen by end users.  
**Risks:** Probabilistic test can sporadically fail; explicit `QThread::sleep(1)` for mtime ordering slows suite and depends on FS timestamp granularity.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/test_slidemodel.cpp`
**Purpose:** Tests `SlideModel` directory set/add/remove and toggle-state behavior over aggregated wallpaper sources.  
**Important symbols/config:** `setSlidePaths`, `addDirs`, `removeDir`, `indexOf`, `ImageRoles::ToggleRole`; checks `m_models`, `m_loaded`, `sourceModels`.  
**Dependencies:** `slidemodel.h`, `imageproxymodel.h`, Qt signals/props, shared fixture constants.  
**Integration role:** Covers slideshow source management model that orchestrates per-directory proxy models.  
**Risks:** Strong coupling to internal containers/counters (`m_models`, `m_loaded`) can cause false negatives after benign refactors.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/tst_imagebackend.cpp`
**Purpose:** QuickTest C++ setup harness providing context properties and fixture lifecycle for QML backend tests.  
**Important symbols/config:** `TestSetup::qmlEngineAvailable`, context props `testDirs`, `testImage`, `testPackage`, bizarre filename vars; `QUICK_TEST_MAIN_WITH_SETUP`.  
**Dependencies:** `QQmlEngine`, `QQmlContext`, `QtQuickTest`, shared test data helpers.  
**Integration role:** Bridges filesystem fixtures into `tst_imagebackend.qml` and handles rename/restore setup around QML tests.  
**Risks:** Context property names are stringly-typed contract with QML; renaming breaks tests silently at runtime.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/tst_imagebackend.qml`
**Purpose:** End-to-end QML tests for `Wallpaper.ImageBackend` + `Wallpaper.MediaProxy` in single-image, package, bizarre-filename, and slideshow modes.  
**Important symbols/config:** `renderingMode`, `targetSize`, `modelImageChanged` spy, `nextSlide()`, package-path assertions, pixel checks via `grabImage`.  
**Dependencies:** `QtQuick`, `QtTest`, plugin import `org.kde.plasma.wallpapers.image`.  
**Integration role:** Validates runtime behavior from QML API perspective, including provider type and image switching semantics.  
**Risks:** Absolute-path substring assertions are brittle across path/layout changes; fixed waits (`wait(1000)`) can race under load.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/tst_imagefrontend.cpp`
**Purpose:** Tests frontend QML stack view behavior: load/render correctness, reload-on-size-change lifecycle, and accent color extraction/theme reaction.  
**Important symbols/config:** `MockWallpaperInterface` (`loading`, `accentColor`), `evaluate<T>()` helper via `QQmlExpression`, `initView`, `testLoadWallpaper_data`, `MediaProxy::getAccentColorFromMetaData`, theme switch via `plasmarc`.  
**Dependencies:** Qt Quick/QML APIs, `KConfig`, `KPackage`, `Plasma::Theme`, `mediaproxy.h`.  
**Integration role:** Covers UI-side correctness and memory/lifecycle behavior (old item destroyed on reload), plus metadata-driven theming integration.  
**Risks:** Tests mutate global theme config and depend on `themeChanged` timing; potentially flaky/side-effectful if isolation is weak.


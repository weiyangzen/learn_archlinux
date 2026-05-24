# Research: sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/desktopschemehelpertest.cpp

Source group: `group-011776-314a5b0fee43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/CMakeLists.txt`
- **Purpose**: Defines the folder plugin autotest build: a shared static test support lib (`foldertest`) plus test executables.
- **Important symbols/configuration**: `include_directories(..)`, `add_library(foldertest STATIC ...)`, `target_link_libraries(...)`, `ecm_add_tests(...)`.
- **Dependencies**: Qt (`Gui`, `Quick`, `Test`), Plasma (`Plasma`, `Activities`), KF6 (`KIOFileWidgets`, `XmlGui`, `I18n`, `Notifications`), and multiple production `.cpp` sources reused directly in tests.
- **Integration role**: Central wiring layer that ensures test files link against real folder plugin logic.
- **Risks**: Tests compile production sources directly, so private/internal API shifts can break many tests at once; broad link surface raises fragility and test startup cost.
- **Study notes**: `debug.cpp` comes from binary dir, indicating generated/test-time debug hooks are part of test builds.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/desktopschemehelpertest.cpp`
- **Purpose**: Verifies path conversion behavior between local file paths and `desktop:/` scheme.
- **Important symbols/configuration**: `DesktopSchemeHelper::getDesktopUrl`, `DesktopSchemeHelper::getFileUrl`, `QStandardPaths::DesktopLocation/HomeLocation`, static and instance-call parity checks.
- **Dependencies**: Qt Test, Qt URL/path APIs, `DesktopSchemeHelper`.
- **Integration role**: Guards URL normalization rules used by UI/path handling layers (including acceptance of `desktop:Productivity/` form).
- **Risks**: Environment-dependent assumptions (desktop path format, trailing slash behavior) may vary by platform/session config.
- **Study notes**: Explicitly tests edge forms: `desktop:/.`, `desktop://`, parent directory passthrough, and remote URL passthrough.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/desktopschemehelpertest.h`
- **Purpose**: Declares single QtTest case class for DesktopSchemeHelper.
- **Important symbols/configuration**: `DesktopSchemeHelperTest`, slot `returnsExpectedValues()`.
- **Dependencies**: `QObject`, Qt meta-object system (`Q_OBJECT`).
- **Integration role**: Minimal harness declaration consumed by `QTEST_MAIN`.
- **Risks**: None beyond standard Qt moc coupling.
- **Study notes**: Very focused test surface; all behavior coverage is concentrated in one method.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/foldermodeltest.cpp`
- **Purpose**: Broad behavior/regression suite for `FolderModel` (listing, sorting, filtering, navigation, rename, selection, default properties, actions, locking, multi-screen behavior).
- **Important symbols/configuration**: `FolderModel`, roles (`FileNameRole`, `UrlRole`), status/signals (`listingCompleted`, `lockedChanged`), methods like `setSortDesc`, `setSortDirsFirst`, `setShowHiddenFiles`, `cd/up`, `rename`, selection APIs, `setUsedByContainment`, `setScreen`; `ScreenMapper::instance`.
- **Dependencies**: Qt Test, `QSignalSpy`, `QTemporaryDir`, filesystem ops (`QDir`, `QFile`), `ScreenMapper`.
- **Integration role**: Validates end-to-end model behavior as consumed by desktop containment and icon view logic.
- **Risks**: Timing-sensitive async waits (`wait(500/1000)`), dependence on listing order conventions, and one expected-fail rename case may mask regressions.
- **Study notes**: Multi-screen tests are key for understanding containment mode: same path split by screen mapping and activity-aware screen assignment.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/foldermodeltest.h`
- **Purpose**: Declares full `FolderModelTest` suite and shared fixtures.
- **Important symbols/configuration**: lifecycle slots (`init/cleanup`), all `tst_*` cases, helper `createTestFolder`, fixture state (`m_currentActivity`, `m_folderModel`, `m_folderDir`).
- **Dependencies**: Forward declarations for `QTemporaryDir`, `FolderModel`.
- **Integration role**: Organizes test matrix and reusable setup state for model behavior testing.
- **Risks**: Large single test class can hide inter-test coupling; fixture reuse increases state-leak risk.
- **Study notes**: Typo in method name `tst_multiScreenDifferenPath` is harmless but useful grep anchor.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/positionertest.cpp`
- **Purpose**: Tests icon position management (`Positioner`) with persistence, remapping, screen split behavior, and model change reactions.
- **Important symbols/configuration**: `Positioner` APIs (`move`, `map`, `nearestItem`, `reset`, `savePositionsConfig`, `loadAndApplyPositionsConfig`), mapping accessors (`proxyToSourceMapping`, `sourceToProxyMapping`), `perStripe`, resolution handling, config read/write via applet `General/positions`.
- **Dependencies**: `FolderModel`, `ScreenMapper`, `Plasma::Applet`, Qt Test, JSON parsing.
- **Integration role**: Ensures drag/reorder layout and persistence remain coherent across screen/activity changes and filesystem updates.
- **Risks**: Tests touch internal fields (`m_positionsHeader`, `m_positions`, `m_perStripe`, `m_resolution`), making them brittle against refactors; ordering and async signal timing are sensitive.
- **Study notes**: Strong coverage of persistence invariants: config should change only when meaningful operations happen and only when screen is active.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/positionertest.h`
- **Purpose**: Declares `PositionerTest` cases plus utility helpers for config/position assertions.
- **Important symbols/configuration**: `Pos` struct, test slots for mapping/move/config/resolution cases, helpers `checkDefaultPositions`, `getCurrentConfig`, `getPositionHash`, `changeResolution`.
- **Dependencies**: `Plasma/Applet`, `QJsonDocument`, forward declarations for model/positioner/tempdir.
- **Integration role**: Provides structured harness for validating positioner-model-applet interactions.
- **Risks**: Utility methods encode serialized config assumptions that may change format.
- **Study notes**: Presence of applet fixture indicates `Positioner` is tightly coupled to containment config persistence, not just in-memory geometry.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/screenmappertest.cpp`
- **Purpose**: Validates `ScreenMapper` behavior for screen registration/removal, per-activity mappings, per-path isolation, and serialization/deserialization.
- **Important symbols/configuration**: `ScreenMapper::instance`, `addScreen/removeScreen`, `addMapping`, `screenForItem`, `firstAvailableScreen`, `setScreenMapping`, `disabledScreensMap`, `readDisabledScreensMap`; activity IDs from `KActivities::Consumer`.
- **Dependencies**: Qt Test/SignalSpy, PlasmaActivities.
- **Integration role**: Core contract tests for how folder items are assigned/restored across screens and activities.
- **Risks**: Singleton global state requires careful cleanup (`init` calls `cleanup()`); serialization format tests are order/shape sensitive.
- **Study notes**: Explicitly checks that actions in one activity/path do not leak into others, which is a major behavioral boundary.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/screenmappertest.h`
- **Purpose**: Declares `ScreenMapperTest` suite and helper for bulk screen setup.
- **Important symbols/configuration**: slots for CRUD and config I/O tests; helper `addScreens(path, activity)`.
- **Dependencies**: `QObject`, forward declaration of `ScreenMapper`.
- **Integration role**: Test harness shell for singleton mapping logic.
- **Risks**: Shared singleton pointer across tests can amplify hidden state coupling.
- **Study notes**: No `cleanupTestCase`; relies on per-test `init` cleanup path.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/viewpropertiesmenutest.cpp`
- **Purpose**: Smoke test for `ViewPropertiesMenu` default state.
- **Important symbols/configuration**: checks `menu()` exists and defaults for `showLayoutActions`, `showLockAction`, `showIconSizeActions`, `locked`, `sortDesc`, `sortDirsFirst`.
- **Dependencies**: Qt Test, `ViewPropertiesMenu`.
- **Integration role**: Guards UI defaults that affect context menu presentation and sorting/lock toggles.
- **Risks**: Very narrow coverage; behavior beyond defaults (actions, signal wiring) untested here.
- **Study notes**: Good quick regression sentinel for accidental constructor default changes.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/autotests/viewpropertiesmenutest.h`
- **Purpose**: Declares one-case test class for menu defaults.
- **Important symbols/configuration**: `ViewPropertiesMenuTest`, slot `shouldHaveDefaultValues`.
- **Dependencies**: `QObject`.
- **Integration role**: Minimal QtTest declaration for the smoke test.
- **Risks**: None significant.
- **Study notes**: Keeps default-value expectation explicit and centralized.


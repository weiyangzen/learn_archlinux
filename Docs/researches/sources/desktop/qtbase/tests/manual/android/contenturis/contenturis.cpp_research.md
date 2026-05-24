# Research: sources/desktop/qtbase/tests/manual/android/contenturis/contenturis.cpp

Source group: `group-017060-f26ed9c157c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/android/contenturis/CMakeLists.txt`

- **Purpose**
  - Declares a Qt manual test target named `contenturis` for Android content-URI behavior.

- **Important symbols/configuration**
  - `if (NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ...`: bootstrap path for standalone invocation.
  - `cmake_minimum_required(VERSION 3.16)`: minimum CMake version for standalone mode.
  - `find_package(Qt6BuildInternals COMPONENTS STANDALONE_TEST)`: pulls Qt internal test infrastructure.
  - `qt_internal_add_test(contenturis ...)`: registers test executable with:
    - `SOURCES`: `contenturis.cpp`
    - `LIBRARIES`: `Qt::CorePrivate`, `Qt::Widgets`

- **Dependencies**
  - Qt internal build macros (`Qt6BuildInternals`, `qt_internal_add_test`).
  - Private Qt API via `Qt::CorePrivate`.
  - Widget/UI stack via `Qt::Widgets` (dialogs/message boxes in test flow).

- **Integration role**
  - Build glue connecting the manual Android test source to Qt’s test system.
  - Supports both in-tree Qt build and standalone test build scenarios.

- **Risks**
  - Private dependency (`Qt::CorePrivate`) can be unstable across Qt internals.
  - Manual-test nature means CI automation is limited.

- **Study notes**
  - This file contains no runtime logic; behavior/risk is mostly from build-mode branching and private-module linkage.

---

## FILE: `sources/desktop/qtbase/tests/manual/android/contenturis/contenturis.cpp`

- **Purpose**
  - Manual QTest suite validating `QFile`, `QFileInfo`, `QDir`, `QDirIterator`, and `QFileDialog` behavior over Android `content://` URIs.
  - Exercises CRUD, rename/move, directory operations, listing, special filenames, static URI parsing expectations, and picker-based save/open flows.

- **Important symbols/configuration**
  - `class ContentUris : public QObject` + `Q_OBJECT` with many `private slots` as test cases.
  - `initTestCase()`:
    - Prompts user and captures directory URI via `QFileDialog::getExistingDirectory()`.
    - Stores selected URI in `m_url`.
  - Constants:
    - `content = "Written to file"`, `fileName = "text.txt"`.
  - Data-driven tests:
    - `specialFileNames_data/specialFileNames`
    - `validateStaticFileUris_data/validateStaticFileUris`
    - `validateStaticDirUris_data/validateStaticDirUris`
  - Entry point: `QTEST_MAIN(ContentUris)`.

- **Dependencies**
  - Qt Test (`QTest`, `QVERIFY`, `QCOMPARE`, `QFETCH`, data tables).
  - Qt Core IO/path APIs (`QFile`, `QFileInfo`, `QDir`, `QDirIterator`, `QDateTime`).
  - Qt Widgets UI prompts/pickers (`QMessageBox`, `QFileDialog`).
  - `Qt::StringLiterals` (`"_L1"`, `"_s"`).

- **Integration role**
  - Manual regression/behavior probe for Android Storage Access Framework and URI handling in Qt file/dir abstractions.
  - Verifies both dynamic picker-returned URIs and hardcoded provider-style URIs (external storage, downloads, media, contacts, hypothetical cloud).

- **Risks**
  - Strongly interactive: requires human permission grants and picker selections; not deterministic for headless CI.
  - Environment/provider variability across Android versions and OEM file providers may change expectations.
  - Some assertions acknowledge timing inconsistencies (`fileTime` validity check only).
  - Potential cleanup fragility if intermediate operations fail (residual files/dirs in selected tree).
  - Uses assumptions about URI canonicalization and filename extraction that may evolve with platform/provider behavior.

- **Study notes**
  - Two validation layers are mixed:
    - Real filesystem-like operations on user-selected content tree.
    - Pure parsing/normalization expectations for static URI strings.
  - `dirOperations()` and `listingFiles()` are key for nested tree semantics (`mkdir`, `mkpath`, iterator with `Subdirectories`).
  - Special filename coverage includes spaces, symbols, and multilingual names (Arabic/Japanese/Chinese), useful for encoding/Unicode sanity checks.



# Research: sources/desktop/qtbase/tests/auto/corelib/text/qcollator/tst_qcollator.cpp

Source group: `group-015974-16fb7f4aa5ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/text/qcollator/CMakeLists.txt`

**Purpose**
- Defines the `tst_qcollator` Qt auto-test target for `QCollator` behavior in `QtCore`.

**Important symbols / configuration**
- Conditional standalone setup:
  - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets minimum CMake `3.16`, creates project, and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- `qt_internal_add_test(tst_qcollator ...)`:
  - Source: `tst_qcollator.cpp`
  - Define: `QT_NO_CAST_TO_ASCII` (guards against implicit ASCII casts in test code)
  - Link: `Qt::CorePrivate` (test relies on private core internals/macros).

**Dependencies**
- Qt build internals CMake API (`qt_internal_add_test`).
- `Qt::CorePrivate` and Qt test infrastructure.

**Integration role**
- Build-system entry point that makes the collation test part of Qt’s automated test suite in both in-tree and standalone test modes.

**Risks**
- Uses internal/private Qt target (`CorePrivate`), so build assumptions may break if private target layout changes.
- Standalone-vs-in-tree condition can hide misconfiguration if env flags are unexpected.

**Study notes**
- If reproducing test behavior locally, confirm whether you are in standalone mode and that `Qt6BuildInternals` is discoverable.


## `sources/desktop/qtbase/tests/auto/corelib/text/qcollator/tst_qcollator.cpp`

**Purpose**
- Validates `QCollator` and `QCollatorSortKey` correctness across locales, case-sensitivity, numeric mode, punctuation handling, state persistence, and move/copy semantics.

**Important symbols / configuration**
- Test class: `tst_QCollator` with slots:
  - `basics()`: copy construction/assignment and sort-key copy behavior.
  - `moveSemantics()`: move construction/assignment for `QCollator` and sort keys.
  - `compare_data()` / `compare()`: data-driven locale-specific ordering assertions.
  - `state()`: verifies option persistence across operations and locale changes.
- Helper `dpointer_is_null(QCollator&)`:
  - Byte-inspects moved-from object storage to assert null/zero state; paired with `QCOMPARE(c, QCollator())`.
- Locale matrix in `compare_data()` includes `en_US`, `sv_SE`, `no_NO`/`nb_NO`, `de_DE`, `fr_FR`, and `"C"`, with expected outcomes for:
  - normal compare
  - case-insensitive compare
  - numeric mode
  - punctuation-ignored compare
  - empty-string edge cases
- Platform/backend guards:
  - WASM skips for known flaky tags.
  - Non-ICU + non-Windows + non-macOS: skip unsupported locales (POSIX backend limitation).
  - `SORTKEY_WORKS` only for ICU or Windows (and conditional behavior for C locale on macOS non-ICU).
- Uses `qScopeGuard` to restore `QLocale::setDefault(...)` after each compare test row.
- `QTEST_APPLESS_MAIN(tst_QCollator)` runs test without GUI app dependency.

**Dependencies**
- Qt modules/APIs: `QTest`, `QLocale`, `QCollator`, `QCollatorSortKey`, `QScopeGuard`, private `qglobal_p.h`, and `Qt::StringLiterals`.
- Platform/feature macros: `QT_CONFIG(icu)`, `Q_OS_WIN`, `Q_OS_MACOS`, `Q_OS_WASM`.

**Integration role**
- Acts as regression coverage for cross-platform collation semantics and backend differences (ICU vs POSIX/native).
- Protects behavioral contracts of `QCollator` used by higher-level sorting features in QtCore consumers.

**Risks**
- Intentional platform-specific branching means expectations are not uniform; future backend behavior changes can cause fragile failures.
- `dpointer_is_null` relies on object byte layout assumptions; effective in current implementation but tightly coupled to internals.
- Large data-table maintenance burden; duplicate/near-duplicate rows (e.g., norwegian5/6) can obscure intent if not documented.

**Study notes**
- Focus first on `compare()` control flow: data fetch → backend guard/skip → mode toggles → compare + sortKey assertions.
- Track how expected values are adjusted for `"C"` locale and non-ICU/macOS.
- For debugging failures, inspect `QTest::currentDataTag()` and backend macro path before judging expected ordering.


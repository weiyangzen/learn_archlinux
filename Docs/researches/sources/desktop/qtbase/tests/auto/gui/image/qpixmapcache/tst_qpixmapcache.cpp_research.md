# Research: sources/desktop/qtbase/tests/auto/gui/image/qpixmapcache/tst_qpixmapcache.cpp

Source group: `group-016175-b06411c6f2f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmapcache/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qpixmapcache` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qpixmapcache`.
- **Dependencies**: None (Git metadata behavior only).
- **Integration role**: Keeps local/build artifacts out of version control for this specific autotest target.
- **Risks**: If build output name changes, ignore rule may become stale and artifacts may appear as untracked files.
- **Study notes**: Confirms expected binary name matches the CMake test target.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmapcache/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qpixmapcache` Qt autotest.
- **Important symbols/configuration**:
  - Standalone guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required`, `project`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test registration via `qt_internal_add_test(tst_qpixmapcache ...)`.
  - Source: `tst_qpixmapcache.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`.
- **Dependencies**:
  - Public GUI API (`Qt::Gui`), private internals (`Qt::GuiPrivate`), and Qt build internals for standalone mode.
- **Integration role**: Hooks this test into Qt’s auto-test infrastructure and ensures private symbols are link-available.
- **Risks**: Use of `Qt::GuiPrivate` tightly couples test to internal ABI/layout and can require updates on internal refactors.
- **Study notes**: `Qt::GuiPrivate` is essential because the test uses private headers and internal exported helper functions.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmapcache/tst_qpixmapcache.cpp`
- **Purpose**: Comprehensive behavioral/regression test suite for `QPixmapCache` (limits, eviction, key validity, leak checks, and crash resistance).
- **Important symbols/configuration**:
  - Test class: `tst_QPixmapCache`.
  - Internal helpers imported from Qt namespace:
    - `qt_qpixmapcache_flush_detached_pixmaps()`
    - `qt_qpixmapcache_qpixmapcache_total_used()`
    - `q_QPixmapCache_keyHashSize()`
  - Private-key access helpers:
    - `getPrivate(QPixmapCache::Key&)`
    - `getPrivateRef(QPixmapCache::Key&)`
    - both reinterpret internal `KeyData*` layout.
  - Lifecycle:
    - `init()` restores original cache limit and clears cache before each test.
  - Deprecated path guarded by `QT_DEPRECATED_SINCE(6, 6)` for `replace()`.
- **Dependencies**:
  - `QTest`, `QPixmapCache`, private header `private/qpixmapcache_p.h`, Qt string literals (`u"..."_s`), std functional.
- **Integration role**:
  - Validates both key styles (`QString` key API and `QPixmapCache::Key` API).
  - Guards against regressions in memory/key lifetime behavior (`noLeak`, string key leak cases, strict limit enforcement).
  - Exercises edge cases (`failedInsertReturnsInvalidKey`, `noCrashOnLargeInsert`).
- **Risks**:
  - Strong coupling to private implementation details (`reinterpret_cast` into key internals, direct `KeyData` assumptions like `key == 1`).
  - Behavior assumptions around detach/eviction timing can be sensitive to backend/platform changes.
  - Deprecated API coverage may age out and need pruning when removal happens.
- **Study notes**:
  - `stringLeak_impl()` is central for validating QString key reference release across `clear`, eviction, and cache-limit reduction.
  - `strictCacheLimit()` asserts internal usage accounting (`total_used <= limit`) rather than just key presence.
  - Multiple tests intentionally detach pixmaps to simulate unused-cache-entry flushing paths.


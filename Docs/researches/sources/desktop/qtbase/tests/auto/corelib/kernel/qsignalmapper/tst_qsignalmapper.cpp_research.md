# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qsignalmapper/tst_qsignalmapper.cpp

Source group: `group-015296-293c9dea4aa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qsignalmapper/.gitignore`

**Purpose**
- Ignores the test executable `tst_qsignalmapper` in this test directory.

**Important symbols/configuration**
- Single ignore entry: `tst_qsignalmapper`.

**Dependencies**
- Depends on local build behavior producing a binary with that exact name.

**Integration role**
- Keeps generated test artifacts out of version control during local or in-tree builds.

**Risks**
- If build output name changes, ignore rule may become stale and stop filtering artifacts.

**Study notes**
- Typical Qt test dir hygiene file; no runtime behavior impact.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qsignalmapper/CMakeLists.txt`

**Purpose**
- Defines how `tst_qsignalmapper` is configured and built as a Qt auto test.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then initializes minimal project and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target declaration:
  - `qt_internal_add_test(tst_qsignalmapper SOURCES tst_qsignalmapper.cpp)`.

**Dependencies**
- CMake >= 3.16 (for standalone path).
- Qt build internals (`Qt6BuildInternals`) and Qt test infrastructure macros.

**Integration role**
- Makes this test runnable both inside Qt’s own build and as a standalone test configuration.

**Risks**
- Relies on internal Qt CMake APIs (`qt_internal_add_test`), so not intended as external/public CMake pattern.

**Study notes**
- Minimal, single-source test target; all behavior verification lives in `tst_qsignalmapper.cpp`.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qsignalmapper/tst_qsignalmapper.cpp`

**Purpose**
- Verifies `QSignalMapper` mapping behavior for `int` and `QString` mappings, including remapping/overwrite behavior.

**Important symbols/configuration**
- Test class: `tst_QSignalMapper` with slot `mapped()`.
- Helper object: `QtTestObject`:
  - signal: `mysignal(int)`
  - slots: `myIntSlot(int)`, `myStringSlot(const QString&)`
  - state capture fields: `int id; QString str;`
- Core API under test:
  - `QSignalMapper::setMapping(...)`
  - `QSignalMapper::mappedInt`
  - `QSignalMapper::mappedString`
- Connections:
  - Sources connect `mysignal(int)` to `mapper.map()`.
  - Mapper outputs connect to target slots.
- Assertions:
  - `src1` mapping overwritten from `7` to `1`; string stays empty.
  - `src2` emits both int (`2`) and string (`"two"`).
  - `src3` only string (`"three"`), so prior int (`2`) remains unchanged.

**Dependencies**
- Qt Test (`QTest`, `QCOMPARE`, `QVERIFY`, `QTEST_MAIN`).
- Qt Core signal/slot system + MOC (`#include "tst_qsignalmapper.moc"`).
- `QSignalMapper` header (`<qsignalmapper.h>`).

**Integration role**
- Regression/contract test in Qt Core kernel test suite, validating legacy signal-mapping behavior expected by existing users.

**Risks**
- Uses old-style `SIGNAL`/`SLOT` macros for mapper input connection; less compile-time safety than function-pointer syntax.
- `QSignalMapper` is a legacy convenience type in modern Qt patterns; long-term usage trends may reduce priority, but this test preserves compatibility expectations.
- Test assumes synchronous direct delivery in same thread; cross-thread semantics are not covered.

**Study notes**
- Good reference for how multiple mapping types can coexist per sender.
- Explicitly demonstrates “last mapping wins” for same sender+type (`src1` int remap).


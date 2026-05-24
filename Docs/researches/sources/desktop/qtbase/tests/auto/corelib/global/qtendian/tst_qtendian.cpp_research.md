# Research: sources/desktop/qtbase/tests/auto/corelib/global/qtendian/tst_qtendian.cpp

Source group: `group-015091-e9436d461349`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qtendian/CMakeLists.txt`

- **Purpose**
  - Defines the `tst_qtendian` auto-test target for QtBase corelib endian functionality.

- **Important symbols/configuration**
  - Conditional standalone bootstrap:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test registration:
    - `qt_internal_add_test(tst_qtendian ...)`
    - `SOURCES tst_qtendian.cpp`
    - `LIBRARIES Qt::CorePrivate` (explicit dependency on private Qt Core APIs).

- **Dependencies**
  - Build-system macros from Qt internals (`qt_internal_add_test`).
  - `Qt6BuildInternals` package for standalone test mode.
  - `Qt::CorePrivate` link target.

- **Integration role**
  - Bridges this test source into Qt’s test infrastructure in both in-tree Qt builds and standalone test builds.

- **Risks**
  - Uses private Qt target (`Qt::CorePrivate`), so internal API changes can break build/test.
  - Dual-mode build path can drift if standalone and in-tree assumptions diverge.

- **Study notes**
  - This file is minimal but critical for test discoverability and correct linkage to private endian helpers used by the test code.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qtendian/tst_qtendian.cpp`

- **Purpose**
  - Comprehensive unit tests for endian conversion APIs and endian-aware integer/bitfield helper types in Qt Core (`qendian.h` + private `qendian_p.h`).

- **Important symbols/configuration**
  - Test class: `tst_QtEndian` with slots covering:
    - Scalar conversions: `fromBigEndian`, `fromLittleEndian`, `toBigEndian`, `toLittleEndian`.
    - Region/bulk conversions: `from*Region`, `to*Region` + shared `_data` tables.
    - Endian integer wrappers: `endianIntegers`.
    - Private bitfield unions/accessors: `endianBitfieldUnions`.
  - Compile-time feature gating:
    - `QT_SUPPORTS_INT128` with `ONLY_INT128(...)` to include/exclude 128-bit cases.
  - Canonical fixtures:
    - `TestData`, `RawTestData`, and constants `inNativeEndian`, `inBigEndian`, `inLittleEndian`.
  - Macro-driven coverage:
    - `EXPAND_ENDIAN_TEST`, `ENDIAN_TEST_INT`, `ENDIAN_TEST` reduce duplication and enforce type coverage.
  - Generic region tester:
    - `transformRegion_template(...)` validates lengths, boundary writes, and in-place transforms.
  - Bitfield validation:
    - `testBitfieldUnion<Union, Member>()` exercises set/get, overflow masking, signed extraction, zero-init, raw storage, and accessor type compatibility checks.

- **Dependencies**
  - Public Qt test/core headers: `QTest`, `qendian.h`, `qsysinfo.h`.
  - Private header: `QtCore/private/qendian_p.h` (for bitfield/internal endian storage/accessor types).
  - C++ stdlib features: `std::is_same_v`, `std::declval`, `std::numeric_limits`, `memcpy`, `memset`, `offsetof`.

- **Integration role**
  - Acts as regression coverage for both public endian conversion functions and private internal endian bitfield abstractions used within Qt internals.
  - Ensures behavior consistency across host byte order (`Q_BYTE_ORDER`) and both explicit big/little conversion paths.

- **Risks**
  - Heavy macro use can obscure failing paths during maintenance.
  - Relies on type punning/reinterpret casts for endian wrapper checks; correctness assumes Qt’s aliasing/layout contracts.
  - Private API dependency (`qendian_p.h`) makes tests sensitive to internal refactors.
  - Region tests cover sizes `1/2/4/8`; broader vectorized/unaligned edge cases are not explicitly enumerated here.

- **Study notes**
  - The file tests both value-returning and pointer/region overloads of `qFrom*Endian`/`qTo*Endian`.
  - It explicitly checks `qbswap` return type preservation via `static_assert`.
  - `endianIntegers()` validates wrapper typedef semantics (`qint16_be`, `quint32_le`, etc.) against runtime byte order branches.
  - `endianBitfieldUnions()` is a key private-API stress test: endian + signedness matrix routed through templated union/member types.


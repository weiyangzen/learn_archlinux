# Research: sources/desktop/qtbase/tests/auto/other/toolsupport/tst_toolsupport.cpp

Source group: `group-016449-75af542ced84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/other/toolsupport/CMakeLists.txt`

- **Purpose:** Declares and wires the `tst_toolsupport` auto test in QtBase’s test suite.
- **Important symbols/configuration:**
  - Conditional standalone setup: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Local bootstrap for standalone runs: `cmake_minimum_required(3.16)`, `project(...)`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target creation: `qt_internal_add_test(tst_toolsupport ...)`.
  - Source: `tst_toolsupport.cpp`.
  - Link dependency: `Qt::CorePrivate` (explicitly tests private Core internals).
- **Dependencies:** CMake + Qt’s internal build macros (`Qt6BuildInternals`, `qt_internal_add_test`), private Qt Core target.
- **Integration role:** Build-system entry point that ensures this ABI/layout-guard test is built both inside Qt and as standalone internal test.
- **Risks:** Tied to private APIs/macros; changes in internal build tooling or private target naming can break test build even if test logic is unchanged.
- **Study notes:** This file is minimal by design; most behavior and risk lives in the C++ test content.

## `sources/desktop/qtbase/tests/auto/other/toolsupport/tst_toolsupport.cpp`

- **Purpose:** ABI/layout guard test validating selected private Qt type sizes and member offsets across architectures/compilers.
- **Important symbols/configuration:**
  - Strong maintenance warning: when expected layout changes intentionally, update this test and bump `TypeInformationVersion` in `src/corelib/global/qhooks.cpp`, and notify downstreams (e.g., Qt Creator).
  - Private-access hack for testing internals: `#define protected public` and `#define private public`.
  - Private headers under test: `qdatetime_p.h`, `qfile_p.h`, `qfileinfo_p.h`, `qobject_p.h`.
  - Compiler gate: `RUN_MEMBER_OFFSET_TEST` enabled only for GNU/MSVC.
  - Offset helper: `pmm_to_offsetof(T K::*)` copies pointer-to-member representation into integer (`quint32` on MSVC, `size_t` otherwise).
  - Test slots: `offsets_data()` defines rows; `offsets()` compares `actual` vs `expected32/expected64` chosen by pointer size.
  - Platform/feature gates:
    - `Q_OS_LINUX` and `Q_PROCESSOR_X86_32` for `QFilePrivate::fileName` expected offsets.
    - `QT_CONFIG(timezone)` for `QDateTimePrivate::m_timeZone`.
- **Dependencies:** Qt Test framework (`QTest`), Qt private Core/File/DateTime internals, compiler/OS feature macros.
- **Integration role:** Acts as a compatibility tripwire for tooling that depends on private memory layout/type info; prevents silent breakage in downstream tooling ecosystems.
- **Risks:**
  - Fragile by intent: any private struct/class layout change can fail test.
  - Architecture/compiler ABI differences require per-target expected constants; missing updates produce false failures.
  - Pointer-to-member reinterpretation is compiler-representation-sensitive; test is constrained to supported compilers for this reason.
- **Study notes:**
  - Key checked entities: `QObjectData`, `QObjectPrivate::ExtraData`, offsets for `QObjectPrivate::extraData`, `QFileInfoPrivate::fileEntry`, `QFileSystemEntry::m_filePath`, Linux-specific `QFilePrivate::fileName`, and several `QDateTimePrivate` members.
  - The explicit 32-bit/64-bit constants are the canonical contract surface for this test.


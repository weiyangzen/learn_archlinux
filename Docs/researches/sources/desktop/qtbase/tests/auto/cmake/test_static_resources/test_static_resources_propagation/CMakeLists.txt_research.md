# Research: sources/desktop/qtbase/tests/auto/cmake/test_static_resources/test_static_resources_propagation/CMakeLists.txt

Source group: `group-015013-5bb38848a4b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_static_resources/test_static_resources_propagation/CMakeLists.txt`

**Purpose**
- Defines a matrix of CMake/Qt target-construction scenarios to verify that static Qt resources linked through an intermediate static library are still initialized and reachable at runtime.

**Important symbols/configuration**
- `dummy` static lib is generated and linked to `MockStaticResources1`; it is the propagation carrier.
- Test executables vary by creation/finalization path:
  - `qt_add_executable(...)` implicit finalization (CMake `>= 3.19`).
  - `qt_add_executable(... MANUAL_FINALIZATION)` + `qt_finalize_target(...)`.
  - Plain `add_executable(...)` + `qt_finalize_target(...)`.
  - Plain `add_executable(...)` without finalization in some branches.
- Common per-target properties: `AUTOMOC TRUE`, `UNITY_BUILD OFF`.
- Platform sensitivity:
  - Reads `${QT_CMAKE_EXPORT_NAMESPACE}::Platform` property `_qt_link_order_matters`.
  - If link order does **not** matter, adds `test_static_resources_propagation_non_ld`.
- Policy sensitivity:
  - `CMP0099` is tested in both `OLD` and `NEW` modes with separate targets.
  - Includes a generator-expression link case: `$<1:dummy>`.

**Dependencies**
- CMake policy/version behavior (`CMAKE_VERSION`, `CMP0099`).
- Qt CMake APIs: `qt_add_executable`, `qt_finalize_target`.
- Qt link deps: `Qt::Core`, `Qt::Test`.
- Upstream/static resource provider: `MockStaticResources1`.
- CTest integration via `add_test(...)`.

**Integration role**
- Part of QtBase CMake auto-tests; each executable runs the same runtime assertion (`main.cpp`) but exercises different build-system propagation paths.
- Protects against regressions in resource object/linker option propagation and finalizer behavior (notably around `QTBUG-95601` context).

**Risks / gaps**
- Version/platform gating means some paths are skipped, reducing coverage on certain environments.
- Historical TODO/FIXME indicates unfinished cleanup and removed test mode (`qt6_enable_object_libraries_finalizer_mode`).
- Heavy reliance on one runtime assertion; may miss partial propagation bugs not captured by simple existence check.

**Study notes**
- Trace where `MockStaticResources1` is defined to understand exact resource packaging.
- Compare failure modes between:
  - finalizer-driven propagation
  - `target_link_options` propagation (`CMP0099 NEW`)
  - link-order-insensitive branch (`non_ld`).

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_static_resources/test_static_resources_propagation/main.cpp`

**Purpose**
- Minimal QtTest binary that validates static resource initialization by checking for one known resource path.

**Important symbols/configuration**
- Test class: `TestStaticResourcePropagation`.
- Slot: `resourceFilesExist()`.
- Assertion:
  - `QFile::exists(":/teststaticmodule1/testfile1.txt")`
  - `QVERIFY(result)`.
- Entry point macro: `QTEST_MAIN(TestStaticResourcePropagation)`.
- `#include "main.moc"` for MOC-generated metaobject code.

**Dependencies**
- `QtTest/QTest` for test harness/macros.
- `QtCore/qfile.h`, `QtCore/qobject.h`.
- `<QtPlugin>` included (likely for static plugin/resource-related build context, though not directly used here).

**Integration role**
- Shared runtime check used by all CMake-defined executables in this test group.
- Serves as the execution-time proof that build/link configuration propagated resource initialization correctly.

**Risks / gaps**
- Single-path existence check only; does not validate file contents, multiple resources, or module-wide resource integrity.
- Tight coupling to hardcoded resource prefix/path; valid structural changes in resource layout would fail test.

**Study notes**
- Resource URI implies expected qrc prefix/module naming (`teststaticmodule1`); confirm this against `MockStaticResources1` resource definitions.
- If failures appear only in specific executable variants, root cause is likely in CMake finalization/policy/link behavior, not this test logic.


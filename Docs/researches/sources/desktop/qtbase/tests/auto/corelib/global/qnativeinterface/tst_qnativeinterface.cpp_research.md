# Research: sources/desktop/qtbase/tests/auto/corelib/global/qnativeinterface/tst_qnativeinterface.cpp

Source group: `group-015087-c324f75041f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/global/qnativeinterface/CMakeLists.txt`

**Purpose**
Defines the `tst_qnativeinterface` auto-test target for Qt Core’s native interface mechanism.

**Important symbols / configuration**
- Conditional standalone setup:
  - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it bootstraps a minimal project with:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qnativeinterface LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test registration:
  - `qt_internal_add_test(tst_qnativeinterface ...)`
  - Source: `tst_qnativeinterface.cpp`
  - Link dependency: `Qt::CorePrivate`

**Dependencies**
- Qt build internals CMake API (`qt_internal_add_test`)
- `Qt6BuildInternals` package when standalone
- Private Qt Core API via `Qt::CorePrivate`

**Integration role**
- Hooks this test into Qt’s internal auto-test infrastructure.
- Ensures this test can run both in-tree and standalone test modes.

**Risks / caveats**
- Relies on private Qt internals (`Qt::CorePrivate`), so compatibility is intentionally tied to Qt internals, not public ABI stability.
- Standalone logic depends on specific build flags; misconfigured CI presets could skip/alter setup path.

**Study notes**
- Useful as a pattern for other Qt internal tests that need private APIs.
- Dual-mode setup is minimal and standard for qtbase tests.


### `sources/desktop/qtbase/tests/auto/corelib/global/qnativeinterface/tst_qnativeinterface.cpp`

**Purpose**
Validates Qt native interface declaration/lookup machinery:
- compile-time type metadata detection,
- runtime interface resolution by name/revision,
- accessor macro behavior (`nativeInterface<T>()`).

**Important symbols / configuration**
- Core test class: `tst_QNativeInterface` with slots:
  - `typeInfo()`
  - `resolve()`
  - `accessor()`
- Native interface declarations:
  - `QT_DECLARE_NATIVE_INTERFACE_ACCESSOR(PublicClass)`
  - `QT_DECLARE_NATIVE_INTERFACE(Interface, 10, PublicClass)`
  - `QT_DECLARE_NATIVE_INTERFACE(OtherInterface, 10, PublicClass)`
  - `QT_DEFINE_NATIVE_INTERFACE(...)` for both interfaces
- Runtime resolution helper:
  - `PublicClass::resolveInterface(const char *name, int revision)`
  - Uses `QT_NATIVE_INTERFACE_RETURN_IF(...)` dispatch macros.
- Type-trait coverage via `QNativeInterface::Private::TypeInfo<T>`.

**Dependencies**
- Qt Test framework (`QTest`, `QCOMPARE`, `QVERIFY`, `QTest::ignoreMessage`)
- Public + private native interface headers:
  - `QtCore/qnativeinterface.h`
  - `QtCore/private/qnativeinterface_p.h`
- C++ polymorphism and `std::unique_ptr` for backing implementation.

**Integration role**
- Guards correctness of a foundational extensibility mechanism used by Qt types exposing platform/native capabilities.
- Confirms revision/name matching behavior and warning semantics on mismatch.
- Verifies generated accessor API returns correctly typed interface pointers.

**Risks / caveats**
- Explicitly tests warning text for revision mismatch; message wording changes could break test expectations.
- Uses private header (`qnativeinterface_p.h`), so internal refactors may require synchronized test updates.
- `OtherInterface` intentionally declared but unresolved in implementation; verifies null path but can be misread as incomplete wiring unless viewed as negative test coverage.

**Study notes**
- `TypeInfo` checks demonstrate expected SFINAE-style detection:
  - true for properly declared interface,
  - false for non-interface and malformed near-interface (`AlmostInterface`).
- The revision semantics are strict equality (request 5 vs available 10 returns null + warning), not “minimum supported revision” in this test scenario.
- Good reference for how to author a custom class with `resolveInterface` + native accessor macro.


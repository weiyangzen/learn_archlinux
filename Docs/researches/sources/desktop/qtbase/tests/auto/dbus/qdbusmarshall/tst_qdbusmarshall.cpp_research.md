# Research: sources/desktop/qtbase/tests/auto/dbus/qdbusmarshall/tst_qdbusmarshall.cpp

Source group: `group-016103-9cb96b1a5cb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/dbus/qdbusmarshall/.gitignore`

**Purpose**
- Ignores test-generated binaries: `tst_qdbusmarshall` and helper executable `qpong/qpong`.

**Integration role**
- Keeps build artifacts from polluting source control for this DBus marshalling test suite.

**Risks / notes**
- If build output names change, ignore list may drift and start showing untracked binaries.

---

## `sources/desktop/qtbase/tests/auto/dbus/qdbusmarshall/CMakeLists.txt`

**Purpose**
- Entry point for the `tst_qdbusmarshall` auto-test in Qt’s DBus test tree.
- Supports both standalone test builds and in-tree Qt builds.

**Important symbols / configuration**
- `QT_FEATURE_private_tests`: hard gate; if off, this test subtree is skipped.
- Adds subdirs:
  - `qdbusmarshall` (main test target)
  - `qpong` (DBus echo/helper process)
- `add_dependencies(tst_qdbusmarshall qpong)`: ensures helper is built before test runs.

**Dependencies**
- `Qt6BuildInternals` with `STANDALONE_TEST` when not building inside full Qt tree.

**Integration role**
- Wires the helper daemon-like test executable into the test lifecycle.

**Risks / notes**
- Test execution depends on helper process availability/path (`qpong/qpong`), so build-system or path regressions can break runtime tests.

---

## `sources/desktop/qtbase/tests/auto/dbus/qdbusmarshall/common.h`

**Purpose**
- Shared marshalling/demarshalling test utilities:
  - registers DBus metatypes (`commonInit`)
  - defines custom structs and DBus operators (`<<`, `>>`)
  - centralizes deep comparison logic across QVariant/DBusArgument/container/custom types.

**Important symbols / configuration**
- Type aliases: `IntStringMap`, `StringStringMap`, `ObjectPathStringMap`, etc.
- Custom structs: `MyStruct`, `MyVariantMapStruct`, `MyFileDescriptorStruct`.
- `commonInit()`: exhaustive `qDBusRegisterMetaType` setup for lists/maps/tuples/custom structs.
- `compare(...)` overload set:
  - special handling for NaN doubles
  - null-vs-empty normalization for `QString`/`QByteArray`
  - recursive container comparison
  - `compareToArgument` signature+type-driven demarshalling checks.
- `#ifdef USE_PRIVATE_CODE` block adds DBus introspection helpers and `QTest::toString` formatters.

**Dependencies**
- QtCore + QtDBus public APIs; optional private headers:
  - `private/qcore_unix_p.h`
  - `private/qdbusintrospection_p.h` (when `USE_PRIVATE_CODE`)
- Unix-specific FD identity check via `fstat` (`QDBusUnixFileDescriptor` comparison semantics).

**Integration role**
- Core test correctness layer used by `tst_qdbusmarshall.cpp`; without this, many complex type assertions would be ad hoc or impossible.

**Risks**
- Very large manual type-dispatch chains are maintenance-heavy; easy to miss new types.
- Contains at least one suspicious comparison bug:
  - `QList<qulonglong>` case compares `v2` to `v2` instead of `v1` to `v2`, potentially masking regressions.
- Behavior depends on type registration order/completeness in `commonInit()`.

**Study notes**
- Good reference for Qt DBus custom type support patterns (`Q_DECLARE_METATYPE` + stream operators + `qDBusRegisterMetaType`).
- Shows pragmatic normalization rules for network-roundtrip comparisons (null/empty, NaN, nested variants).

---

## `sources/desktop/qtbase/tests/auto/dbus/qdbusmarshall/tst_qdbusmarshall.cpp`

**Purpose**
- End-to-end DBus marshalling test suite validating roundtrip behavior across primitives, arrays, nested arrays, maps, structs, variants, errors, and demarshalling edge cases.

**Important symbols / configuration**
- Service constants:  
  - `serviceName = "org.qtproject.autotests.qpong"`  
  - `objectPath = "/org/qtproject/qpong"`  
- `initTestCase()`:
  - calls `commonInit()`
  - detects `UnixFileDescriptorPassing` capability
  - launches helper process `qpong`.
- `cleanupTestCase()` sends `"quit"` to helper service.
- Data-driven test families:
  - `sendBasic`, `sendVariant`, `sendArrays`, `sendArrayOfArrays`, `sendMaps`, `sendStructs`, `sendComplex`
  - `sendArgument` (classification/signature extraction behavior)
  - `sendSignalErrors`, `sendCallErrors` (validation/error-path assertions)
  - `receiveUnknownType` (raw libdbus interop for unix-fd unsupported-type handling)
  - demarshalling robustness: `demarshallPrimitives`, `demarshallStrings`, invalid stringlist/bytearray tests.
- Raw DBus helpers:
  - `ScopedDBusConnection/Message/PendingCall`
  - `canSendUnixFd()` runtime detection with linked/dynamic libdbus branches
  - `SetResetValue` RAII to temporarily mask connection capabilities.

**Dependencies**
- Public QtCore/QtTest/QtDBus plus Qt DBus private headers (`qdbusutil_p.h`, `qdbusconnection_p.h`, `qdbus_symbols_p.h`).
- External DBus runtime and a session bus.
- Local helper executable `qpong`.

**Integration role**
- Regression and compatibility safety net for Qt DBus serialization layer, including corner/error behavior and low-level unix-fd semantics.

**Risks**
- Environment-sensitive:
  - requires session bus and spawnable `qpong`
  - unix-fd tests gated by bus/library capabilities.
- Assertions rely on exact warning/error message strings, making tests brittle to wording changes.
- Uses private Qt DBus internals; internal refactors can break tests without API change.

**Study notes**
- Strong example of layered testing:
  - high-level Qt API roundtrip assertions
  - low-level raw libdbus injection for edge behavior not reachable via public API alone.
- Useful catalog of expected DBus signatures and textual argument formatting for many Qt types.


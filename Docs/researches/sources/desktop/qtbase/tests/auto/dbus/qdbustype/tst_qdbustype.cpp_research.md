# Research: sources/desktop/qtbase/tests/auto/dbus/qdbustype/tst_qdbustype.cpp

Source group: `group-016114-690635e7b173`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/dbus/qdbustype/CMakeLists.txt`

**Purpose**
Defines the `tst_qdbustype` Qt auto-test target and adapts linkage/source strategy depending on how DBus support is built.

**Important symbols/configuration**
- `qt_internal_add_test(tst_qdbustype ...)` creates the test with `tst_qdbustype.cpp`.
- Base private deps: `Qt::CorePrivate`, `Qt::DBusPrivate`.
- Standalone test bootstrap block:
  - Guards on `NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`.
  - Sets `cmake_minimum_required(3.16)`, project name, and finds `Qt6BuildInternals` with `STANDALONE_TEST`.
- Conditional extension:
  - `QT_FEATURE_dbus_linked`: defines `QT_LINKED_LIBDBUS`, links `dbus-1`.
  - `NOT QT_FEATURE_dbus_linked`: compiles `qdbus_symbols.cpp` into test (dynamic symbol path).

**Dependencies**
- Qt internal CMake APIs (`qt_internal_add_test`, `qt_internal_extend_target`).
- Private Qt modules and optionally system `libdbus-1`.

**Integration role**
Bridges one test source to two DBus integration modes (direct linked vs symbol-resolved), ensuring same test logic runs across both build configurations.

**Risks**
- Uses private Qt APIs/modules, so sensitive to internal refactors.
- Non-linked mode depends on relative path to `qdbus_symbols.cpp`; path drift can break build.

**Study notes**
- This file is mainly a build-matrix switch for DBus backend wiring; functional behavior is in the `.cpp` test.

---

## FILE: `sources/desktop/qtbase/tests/auto/dbus/qdbustype/tst_qdbustype.cpp`

**Purpose**
Validates that `QDBusUtil` type/signature validators match libdbus behavior for fixed/basic types and DBus signature grammar (single signature, arrays, full signatures).

**Important symbols/configuration**
- `DEFINEFUNC(...)` declarations for DBus symbol wrappers:
  - `q_dbus_signature_validate`
  - `q_dbus_signature_validate_single`
  - `q_dbus_type_is_basic`
  - `q_dbus_type_is_fixed`
- Test class `tst_QDBusType` with slots:
  - `isValidFixedType(_data)`
  - `isValidBasicType(_data)`
  - `isValidSingleSignature(_data)`
  - `isValidArray(_data)`
  - `isValidSignature(_data)`
- Data builders:
  - `addColumns`, `addFixedTypes`, `addBasicTypes`, `addVariant`, `addSingleSignatures`, `addInvalidSingleLetterTypes`, `addNakedDictEntry`.
- Conditional Unix FD case:
  - Uses `DBUS_TYPE_UNIX_FD_AS_STRING` and runtime symbol probe (`qdbus_resolve_conditionally("dbus_connection_can_send_type")`) when not directly linked.

**Dependencies**
- Qt test framework: `QTest`, `QFETCH`, `QCOMPARE`, `QVERIFY`.
- QtCore: `QCoreApplication`, `QString`.
- QtDBus private headers: `qdbusutil_p.h`, `qdbus_symbols_p.h`.
- DBus type macros and libdbus validation semantics (direct or symbol-resolved).

**Integration role**
Acts as a compatibility/contract test between Qt’s internal DBus signature parser (`QDBusUtil`) and libdbus rules, including edge grammar (dict/struct nesting, invalid delimiters, array element requirements).

**Risks**
- Private-header usage ties test to internal APIs.
- Behavior can vary by runtime/system libdbus capabilities (notably Unix FD support).
- Explicit libdbus limitation: strings containing NUL are skipped for `dbus_signature_validate`, so parity check is partial for that case.

**Study notes**
- Test strategy is differential: compare Qt result to libdbus where valid to do so.
- Coverage includes both positive and negative grammar forms, especially malformed dict/struct signatures and array composition.
- `isValidSignature` intentionally accepts empty string (`true`) while single-signature/array tests treat empty as invalid in those contexts.


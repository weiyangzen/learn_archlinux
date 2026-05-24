# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/quuid/test/CMakeLists.txt

Source group: `group-015358-0fc4cc959ddf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/quuid/test/CMakeLists.txt`

**Purpose**
- Defines the `tst_quuid` Qt autotest target for UUID/plugin-related behavior, using `../tst_quuid.cpp` as the main test source.

**Important symbols / configuration**
- `qt_internal_add_test(tst_quuid ...)`
  - Creates the test target.
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/../"` places test output one level above the current binary dir.
  - Links `Qt::TestPrivate` (internal/private test utilities).
- `qt_internal_extend_target(tst_quuid CONDITION APPLE ...)`
  - On Apple only, adds `../tst_quuid_darwin.mm`.
  - Links `Qt::CorePrivate` and `${FWFoundation}`.
- `if(QT_FEATURE_process AND NOT ANDROID AND NOT OHOS) ...`
  - Adds dependency: `tst_quuid -> testProcessUniqueness` only when process support exists and platform is not Android/OHOS.

**Dependencies**
- Direct: `Qt::TestPrivate`.
- Apple-only: `Qt::CorePrivate`, Foundation framework variable `${FWFoundation}`.
- Build-order dependency (conditional): `testProcessUniqueness` target (must be defined elsewhere).

**Integration role**
- Participates in QtBase’s CoreLib plugin test suite.
- Encodes platform-specific test coverage (Darwin path) and sequencing with another helper/related test target (`testProcessUniqueness`).

**Risks / maintenance concerns**
- Uses private Qt libs (`*Private`), which are more volatile than public APIs.
- Conditional dependency assumes `testProcessUniqueness` exists when condition is true; missing target would break configure/generate.
- Platform gating (`NOT ANDROID`, `NOT OHOS`) may leave behavior unvalidated on those platforms.

**Study notes**
- Follow up in:
  - `../tst_quuid.cpp` for core assertions.
  - `../tst_quuid_darwin.mm` for Apple-specific logic.
  - Build files defining `testProcessUniqueness` and `QT_FEATURE_process` to understand execution ordering rationale.


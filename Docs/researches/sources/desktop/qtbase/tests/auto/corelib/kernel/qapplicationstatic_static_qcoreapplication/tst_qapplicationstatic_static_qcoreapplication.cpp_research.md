# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qapplicationstatic_static_qcoreapplication/tst_qapplicationstatic_static_qcoreapplication.cpp

Source group: `group-015268-3444be49b30f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qapplicationstatic_static_qcoreapplication/CMakeLists.txt`

**Purpose**
- Defines build logic for auto test `tst_qapplicationstatic_static_qcoreapplication`, including standalone-test bootstrap and a platform/library-type guard.

**Important symbols / configuration**
- `QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`: decides whether to initialize a standalone CMake project and load `Qt6BuildInternals`.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt’s internal standalone test machinery.
- `get_target_property(target_type Qt6::Core TYPE)`: inspects whether `Qt6::Core` is static.
- Guard: `if (NOT WIN32 OR NOT target_type STREQUAL STATIC_LIBRARY)` controls whether the test target is added.
- `qt_internal_add_test(...)` registers the test with source `tst_qapplicationstatic_static_qcoreapplication.cpp`.

**Dependencies**
- CMake >= 3.16 (only in standalone mode).
- Qt internal build APIs (`Qt6BuildInternals`, `qt_internal_add_test`).
- `Qt6::Core` target metadata.

**Integration role**
- Hooks this regression test into QtBase’s auto-test suite while avoiding a known unsupported/problematic matrix (`WIN32` + static `Qt6::Core`).

**Risks / caveats**
- Build behavior depends on internal Qt build macros and target properties; changes in those internals can silently alter test coverage.
- Platform/type gating means this regression is not exercised in all configurations.

**Study notes**
- This file is mainly about test inclusion policy, not test semantics.
- The `Qt6::Core` type check is the key clue to configuration-specific instability/history.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qapplicationstatic_static_qcoreapplication/tst_qapplicationstatic_static_qcoreapplication.cpp`

**Purpose**
- Regression test for static lifetime/destruction ordering involving `Q_APPLICATION_STATIC` and `QCoreApplication` (referenced in comment as QTBUG-140413).

**Important symbols / behavior**
- `Q_APPLICATION_STATIC(QObject, tstObject)`: defines application-scoped static object accessor.
- Static init ordering in same TU is deliberate:
  - `static QCoreApplication app(argc, argv);`
  - then `Q_APPLICATION_STATIC(...)`
- `initialize()` calls `tstObject()` to force construction; test focus is teardown at process exit.
- `QTEST_APPLESS_MAIN(...)`: uses Qt Test main macro (despite local static `QCoreApplication` being manually created).

**Dependencies**
- `QTest` framework (`<QTest>`, test macros).
- `QtCore/qapplicationstatic.h` for `Q_APPLICATION_STATIC`.
- `QObject`/`QCoreApplication` runtime signal/teardown behavior.

**Integration role**
- Acts as a lifecycle regression test in `corelib/kernel` validating no crash/double-free during static deinitialization order.

**Risks / caveats**
- Highly order-sensitive: relies on translation-unit static initialization/destruction sequence.
- Scenario is synthetic (comment notes “realistic” case would use separate TU), so it validates a specific ordering hazard rather than all deployment patterns.
- Exit-time failures can be flaky across toolchains/platforms if ABI/runtime teardown differs.

**Study notes**
- Core bug pattern: `Q_APPLICATION_STATIC` object deleted once in its dtor, then attempted deletion again via `QCoreApplication::destroyed` signal path.
- Good file to study Qt’s application-static lifetime contract and destruction-safety fixes.


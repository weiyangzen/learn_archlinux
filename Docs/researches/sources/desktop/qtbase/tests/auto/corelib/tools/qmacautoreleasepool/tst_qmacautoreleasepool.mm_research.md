# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qmacautoreleasepool/tst_qmacautoreleasepool.mm

Source group: `group-016059-daeca2807937`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qmacautoreleasepool/CMakeLists.txt`

**Purpose**
- Defines the `tst_qmacautoreleasepool` Qt autotest target and its minimal standalone-build bootstrap path.

**Important symbols / configuration**
- Conditional bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test registration:
  - `qt_internal_add_test(tst_qmacautoreleasepool ...)`
  - Source: `tst_qmacautoreleasepool.mm` (Objective-C++).
- Link libraries:
  - `Qt::CorePrivate` (uses private Qt Core internals).
  - `${FWFoundation}` (Apple Foundation framework binding variable).

**Dependencies**
- Qt build internals macros (`qt_internal_add_test`).
- Private Qt Core API availability.
- Apple Foundation framework; implies macOS-specific test context.

**Integration role**
- Hooks this test into QtBase’s CoreLib tools test suite and ensures it can run both inside Qt’s build and in standalone test mode.

**Risks**
- Uses private API (`Qt::CorePrivate`), so sensitive to internal refactors.
- `${FWFoundation}` must be provided correctly by surrounding build system; misconfiguration breaks linking.
- Platform specificity (Objective-C++/Foundation) limits portability.

**Study notes**
- Good example of Qt’s dual-mode test CMake pattern (in-tree vs standalone).
- Confirms test intentionally compiles as `.mm` and links Foundation explicitly.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qmacautoreleasepool/tst_qmacautoreleasepool.mm`

**Purpose**
- Verifies `QMacAutoReleasePool` behavior in macOS autorelease scenarios: no surrounding Cocoa pool, root-level Qt pool, and nested-with-existing-NSAutoreleasePool.

**Important symbols / configuration**
- Test class: `tst_QMacAutoreleasePool : QObject` with slots:
  - `noPool()`
  - `rootLevelPool()`
  - `stackAllocatedPool()`
- Global tracker:
  - `static id lastDeallocedObject = nil;`
- Helper Objective-C class:
  - `DeallocTracker` overrides `-dealloc` to record `self` into `lastDeallocedObject`, then `[super dealloc]`.
- Core API under test:
  - `QMacAutoReleasePool` from `<QtCore/private/qcore_mac_p.h>`.
- Test entry:
  - `QTEST_APPLESS_MAIN(...)` (no GUI app required).

**Dependencies**
- Qt Test (`QTest`, `QCOMPARE`).
- Qt private mac header (`qcore_mac_p.h`).
- Foundation (`NSObject`, `NSAutoreleasePool`).
- Manual retain/release semantics (non-ARC style code with `autorelease`, `dealloc`, `drain`).

**Integration role**
- Regression/safety coverage for Qt’s mac autorelease pool wrapper in CoreLib tools area, ensuring deterministic draining behavior relative to surrounding pools.

**Risks**
- Private header dependency may break with Qt internal changes.
- Legacy memory-management style can be fragile if build flags/toolchain ARC assumptions change.
- `noPool()` intentionally leaks/autorelease-without-pool behavior; validates non-crash only, not cleanup.

**Study notes**
- `rootLevelPool()` expects `QMacAutoReleasePool` scope exit to deallocate autoreleased object when no external Cocoa pool is present.
- `stackAllocatedPool()` checks Qt pool drains before outer `NSAutoreleasePool`.
- Comparison strategy (`lastDeallocedObject == allocedObject`) directly validates deallocation order/effect.


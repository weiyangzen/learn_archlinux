# Research: sources/desktop/qtbase/tests/auto/corelib/io/qstorageinfo/tst_qstorageinfo.cpp

Source group: `group-015235-d1567501e9ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/io/qstorageinfo/CMakeLists.txt`

- **Purpose**: Defines the `tst_qstorageinfo` auto test target for Qt Core I/O storage info behavior.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps a minimal test project.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)` enables standalone test infra.
  - `qt_internal_add_test(tst_qstorageinfo ...)` registers the test with source `tst_qstorageinfo.cpp`.
  - Links private APIs: `Qt::CorePrivate`, `Qt::TestPrivate`.
- **Dependencies**: Qt build internals + private Qt modules; this is not a pure public-API-only test setup.
- **Integration role**: Hooks this unit into Qt’s internal auto-test pipeline and supports both in-tree and standalone execution modes.
- **Risks**:
  - Reliance on private libraries can break with internal refactors.
  - Build behavior depends on Qt build mode flags; misconfiguration can hide test coverage.
- **Study notes**:
  - This file is lightweight glue; most behavior and platform variance live in `tst_qstorageinfo.cpp`.

---

### `sources/desktop/qtbase/tests/auto/corelib/io/qstorageinfo/tst_qstorageinfo.cpp`

- **Purpose**: Validates `QStorageInfo` correctness across default state, equality semantics, root/current volume resolution, mounted volume enumeration, free-space refresh behavior, and Linux mountinfo parsing (internal builds).
- **Important symbols/config**:
  - Test class: `tst_QStorageInfo` with QtTest slots.
  - Core API checks: `QStorageInfo::root()`, constructor-by-path, `mountedVolumes()`, `refresh()`, `bytesFree()/bytesTotal()/bytesAvailable()`.
  - Equality compile/runtime checks: `QTestPrivate::testEqualityOperatorsCompile<QStorageInfo>()`, `QT_TEST_EQUALITY_OPS`.
  - `dump()` reuses manual utility: `printVolumes(...)` via included `printvolumes.cpp`.
  - Platform gates:
    - Windows vs POSIX flush/sync paths in `freeSpaceUpdate()`.
    - Linux internal parsing tests enabled only under `Q_OS_LINUX && QT_BUILD_INTERNAL`.
  - Linux parser tests exercise `doParseMountInfo(...)`, `MountInfo`, `FilterMountInfo::Filtered` with many mount-line edge cases (escaping, UTF-8, bind mounts, btrfs subvolumes, long overlay lines, non-slash source device).
- **Dependencies**:
  - Public Qt: `QTest`, `QStorageInfo`, `QStandardPaths`, `QTemporaryFile`, etc.
  - Private/internal: `qcomparisontesthelper_p.h`, `qemulationdetector_p.h`, and Linux `qstorageinfo_linux_p.h` (internal-only).
  - OS APIs: `FlushFileBuffers`/`_get_osfhandle` (Win), `fsync/sync` (POSIX).
- **Integration role**:
  - Acts as regression coverage for cross-platform storage reporting and Linux mountinfo parser robustness.
  - Confirms behavior under real filesystem dynamics, not only static fixtures.
- **Risks**:
  - Environment sensitivity: mounted volumes, filesystem type, free space, emulation quirks (`QEMU` skip), and OS-specific sync semantics can cause flakiness.
  - Time-of-check/time-of-use drift in free space is expected; test mitigates but cannot fully eliminate nondeterminism.
  - Internal parser tests are compiled only in specific build modes, so coverage may be absent in external/public builds.
- **Study notes**:
  - `freeSpaceUpdate()` is a key behavioral test: verifies cached `QStorageInfo` snapshots stay stable until `refresh()`.
  - Linux parser data set is comprehensive and useful as a de facto spec of accepted `/proc/*/mountinfo` variations.
  - The direct include of `printvolumes.cpp` indicates test reuse of manual tooling rather than a shared library boundary.


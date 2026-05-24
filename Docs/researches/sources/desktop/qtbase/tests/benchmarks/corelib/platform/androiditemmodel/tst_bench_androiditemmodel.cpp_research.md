# Research: sources/desktop/qtbase/tests/benchmarks/corelib/platform/androiditemmodel/tst_bench_androiditemmodel.cpp

Source group: `group-016905-6ca7355a4832`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/platform/androiditemmodel/CMakeLists.txt`

**Purpose**
- Defines benchmark test target `tst_androiditemmodel` for Qt’s Android item model proxy performance checks.

**Important symbols/configuration**
- Conditional standalone setup:
  - If not building inside full Qt tree, sets `cmake_minimum_required(3.16)`, project name, and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- `qt_internal_add_test(tst_androiditemmodel ...)`:
  - Source: `tst_bench_androiditemmodel.cpp`
  - Links: `Qt::Gui`, `Qt::CorePrivate`
- Android packaging property:
  - `QT_ANDROID_PACKAGE_SOURCE_DIR = ${CMAKE_CURRENT_SOURCE_DIR}/testdata`

**Dependencies**
- Qt internal test infrastructure (`qt_internal_add_test`)
- Private Qt Core APIs (`Qt::CorePrivate`)
- Android-specific package source directory (likely Java-side test assets/classes under `testdata`).

**Integration role**
- Build-system bridge that ensures the benchmark executable is correctly built and, for Android, bundled with package-side resources needed by JNI-backed model tests.

**Risks**
- Dependence on private/internal Qt modules can break with internal API changes.
- Missing or malformed `testdata` packaging content would cause runtime JNI/model proxy setup failure on Android.

**Study notes**
- This file shows the benchmark is not purely C++: it expects Android package content and private Qt internals, signaling cross-language integration testing rather than generic model microbenchmarks.

---

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/platform/androiditemmodel/tst_bench_androiditemmodel.cpp`

**Purpose**
- Benchmarks overhead of Android-proxied `QAbstractItemModel` calls versus a trivial native C++ model baseline.

**Important symbols/configuration**
- JNI type declaration:
  - `Q_DECLARE_JNI_CLASS(BenchQtAbstractItemModel, "org/qtproject/qt/android/benchmark/BenchQtAbstractItemModel")`
- Baseline model:
  - `BenchNativeAbstractItemModel : QAbstractItemModel`
  - Fixed shape (`m_rows=1`, `m_cols=1`), minimal `data()` and `index()` implementations.
- Test fixture:
  - `tst_BenchAndroidItemModel`
  - Members:
    - `m_jModel` (Java model handle)
    - `qProxy` (created by `QAndroidItemModelProxy::createNativeProxy`)
    - `nativeModel` (baseline)
- Bench cases (`QBENCHMARK`):
  - `data`, `rowCount`, `columnCount`, `index` for both proxied and native models.
- Test bootstrap:
  - `init()` constructs Java object, validates JNI object, creates proxy, creates native model.
  - `QTEST_MAIN(...)` drives QtTest benchmark execution.

**Dependencies**
- QtTest (`QTest`, `QBENCHMARK`, `QCOMPARE`, `QVERIFY`)
- Qt private Android model bridge headers:
  - `qandroiditemmodelproxy_p.h`
  - `qandroidmodelindexproxy_p.h`
  - `qandroidtypes_p.h`
- JNI support (`QJniObject`, `qjnitypes`)
- Qt model/view core (`QAbstractItemModel`, `QModelIndex`).

**Integration role**
- Runtime benchmark consumer of the Android package-side Java model class.
- Validates and measures C++↔JNI↔Java proxy path costs against local in-process model calls.

**Risks**
- Uses private headers (`*_p.h`), so internal Qt refactors can break compilation/behavior.
- Benchmark is micro and synthetic (1x1 model, empty data), so results may not represent real-world model complexity.
- Correctness depends on Java class availability/signature matching in Android package resources.

**Study notes**
- The test isolates call-path overhead rather than data-processing cost.
- `init()` ensures proxy exists before benchmarking, reducing setup noise in timed sections.
- Comparison structure (proxied vs native for identical API calls) is useful for quantifying JNI bridge tax per operation.


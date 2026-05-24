# Research: sources/desktop/qtbase/tests/benchmarks/dbus/qdbustype/CMakeLists.txt

Source group: `group-016951-eac59c8987fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/dbus/qdbustype/CMakeLists.txt`

### Purpose
Defines and configures the `tst_bench_qdbustype` DBus benchmark target in QtBase test infrastructure.

### Important symbols/configuration
- `qt_internal_add_benchmark(tst_bench_qdbustype ...)`
  - Benchmark sources: `main.cpp`
  - Base libs: `Qt::CorePrivate`, `Qt::DBusPrivate`, `Qt::Test`
- Conditional extension when `QT_FEATURE_dbus_linked` is enabled:
  - `DEFINES`: `QT_LINKED_LIBDBUS`
  - `LIBRARIES`: `dbus-1`
- Conditional extension when `QT_FEATURE_dbus_linked` is disabled:
  - Adds source `../../../../src/dbus/qdbus_symbols.cpp` (symbol-resolution fallback path)

### Dependencies
- Qt internal CMake API (`qt_internal_add_benchmark`, `qt_internal_extend_target`)
- Qt private modules and test module
- Optional system libdbus (`dbus-1`) depending on feature flag

### Integration role
Build-level switch that lets the same benchmark run in two modes:
- linked native libdbus path
- non-linked symbol-loader path

This mirrors runtime comparison logic used by the benchmark code.

### Risks
- Relative source path to `qdbus_symbols.cpp` is fragile to tree/layout changes.
- Behavior/perf comparability depends on accurate `QT_FEATURE_dbus_linked` configuration.

### Study notes
- This file is key for understanding why benchmark rows include both “native-*” and non-native variants in `main.cpp`.
- Private Qt libs indicate internal API usage, not public-stable test code.

---

## FILE: `sources/desktop/qtbase/tests/benchmarks/dbus/qdbustype/main.cpp`

### Purpose
Implements a microbenchmark comparing DBus signature validation via:
1. native libdbus function call
2. Qt’s internal `QDBusUtil::isValidSignature`

### Important symbols/configuration
- `DEFINEFUNC(dbus_bool_t, dbus_signature_validate, ...)`
  - Declares wrapper/indirection (`q_dbus_signature_validate`) for native symbol use.
- `benchmarkAddRow(...)`
  - Adds a native row only if `qdbus_loadLibDBus()` succeeds.
  - Always adds Qt-path row.
- Test data setup (`benchmarkSignature_data`)
  - Two columns: `QString data`, `bool useNative`
  - Covers invalid, simple, nested, dictionary, struct, and multi-signature cases.
- Benchmark body (`benchmarkSignature`)
  - Uses `QBENCHMARK` around chosen validator.
  - Performs one pre-call warm-up before timed loop.
- `QTEST_MAIN(tst_QDBusType)` integrates with Qt Test runner.

### Dependencies
- Qt Test (`QTest`, `QBENCHMARK`, data-driven rows)
- Qt Core (`QCoreApplication`)
- Qt DBus private headers:
  - `qdbusutil_p.h`
  - `qdbus_symbols_p.h`
- Native DBus API symbol `dbus_signature_validate` when available

### Integration role
Acts as a focused performance regression probe for DBus signature parsing paths, helping compare Qt-internal validation against native libdbus validation under the same input corpus.

### Risks
- Uses private headers/APIs (`*_p.h`), so internal refactors can break it.
- `data.toLatin1()` conversion occurs in benchmarked call path; conversion overhead may influence measured timing.
- Native rows are conditional at runtime (`qdbus_loadLibDBus()`), so benchmark datasets may differ across environments.

### Study notes
- Invalid and complex signatures are intentionally mixed to test both fast-path and error-path behavior.
- Result value is intentionally unused (`Q_UNUSED(result)`), only forcing execution.
- Benchmark is comparative, not correctness-focused; no explicit `QVERIFY` assertions are present.


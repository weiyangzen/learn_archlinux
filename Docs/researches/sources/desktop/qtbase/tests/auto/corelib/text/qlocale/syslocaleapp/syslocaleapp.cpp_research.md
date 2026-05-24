# Research: sources/desktop/qtbase/tests/auto/corelib/text/qlocale/syslocaleapp/syslocaleapp.cpp

Source group: `group-015978-d25bac49539b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qlocale/syslocaleapp/CMakeLists.txt`

### Purpose
Defines a tiny test helper executable, `syslocaleapp`, used by Qt’s `QLocale` test suite.

### Important symbols / configuration
- `qt_internal_add_executable(syslocaleapp ...)`
  - Internal Qt build macro for creating a test binary.
- `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"`
  - Forces binary output into the current build dir (useful for test harness lookup).
- `SOURCES syslocaleapp.cpp`
  - Single-source helper app.

### Dependencies
- Qt’s internal CMake API (`qt_internal_add_executable`).
- Source file `syslocaleapp.cpp`.

### Integration role
- Build-system glue for a subprocess-style test utility.
- Likely invoked by another auto test to inspect locale behavior from a clean process boundary.

### Risks / caveats
- Uses Qt internal CMake macro; portability outside Qt’s own build system is low.
- Output directory assumptions matter for test runner scripts; changes can break discovery.

### Study notes
- This file is intentionally minimal; behavior is entirely in `syslocaleapp.cpp`.
- Key thing to track is how parent tests locate and execute this binary.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qlocale/syslocaleapp/syslocaleapp.cpp`

### Purpose
Runtime probe app to verify that changing Qt’s default locale does **not** corrupt/replace the system locale returned by `QLocale::system()`.

### Important symbols / configuration
- `QCoreApplication app(argc, argv);`
  - Initializes Qt core runtime.
- `QLocale::setDefault(QLocale::Persian);`
  - Intentionally mutates Qt default locale.
- `QLocale l = QLocale::system();`
  - Reads system locale after mutation.
- `#if QT_CONFIG(jalalicalendar)`
  - Compile-time feature gate.
  - If enabled:
    - `QCalendar(QCalendar::System::Jalali)`
    - `cal.standaloneMonthName(l, 2)`
    - Emits locale plus localized month name (tests CLDR lookup path/indexing).
  - Else: emits only `l.name()`.

### Dependencies
- Qt Core/Text APIs: `QLocale`, `QCalendar`, `QCoreApplication`, `QTextStream`.
- Build-time feature config: `jalalicalendar`.

### Integration role
- Acts as deterministic stdout producer for higher-level locale tests.
- Validates interaction among:
  - Qt default locale override,
  - system locale retrieval,
  - optional non-Roman calendar localization via CLDR-backed data.

### Risks / caveats
- Output is locale/environment dependent by design; test harness must compare expected values carefully.
- Conditional output format differs with `QT_CONFIG(jalalicalendar)` (one token vs two fields).
- Month index `2` semantics depend on API contract (likely month number), so off-by-one misunderstandings are a test-maintenance risk.

### Study notes
- Core invariant under test: `setDefault()` should not alter `system()`.
- Jalali branch specifically stresses data-source/path correctness beyond Roman-calendar/system-data defaults.


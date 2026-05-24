# Research: sources/desktop/plasma-workspace/runners/calculator/autotests/calculatorrunnertest.cpp

Source group: `group-013119-25da2f590101`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/runners/calculator/autotests/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/runners/calculator/autotests/CMakeLists.txt)

- **Purpose:** Defines and wires the calculator runner autotest binary into KDE/ECM test infrastructure.
- **Important symbols/config:**
  - `ecm_add_test(calculatorrunnertest.cpp ...)` builds test `calculatorrunnertest`.
  - `LINK_LIBRARIES` includes `Qt::Test`, `Qt::Gui`, `KF6::Runner`, `KF6::KIOCore`, `PkgConfig::QALCULATE`.
  - `krunner_configure_test(calculatorrunnertest calculator)` configures runner-test environment for the `calculator` plugin.
- **Dependencies:** Qt test framework, KRunner test/runtime libs, KIO core, and external libqalculate via pkg-config target.
- **Integration role:** Bridge between source-level tests and KRunner plugin runtime setup; ensures test binary is linked with both framework and calculator backend.
- **Risks:** Build fragility if `PkgConfig::QALCULATE` is missing/misdetected; test behavior may vary with libqalculate version.
- **Study notes:** `krunner_configure_test` is key to realistic plugin loading; without it, query tests may pass compile but fail runtime discovery.

### [sources/desktop/plasma-workspace/runners/calculator/autotests/calculatorrunnertest.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/runners/calculator/autotests/calculatorrunnertest.cpp)

- **Purpose:** Regression/behavior tests for calculator runner query parsing and result generation.
- **Important symbols/config:**
  - `CalculatorRunnerTest : KRunner::AbstractRunnerTest` uses KRunner test harness (`initProperties()`, `launchQuery(...)`, `manager->matches()`).
  - Data-driven test pair: `testQuery_data()` + `testQuery()` validates expression → expected text.
  - Special-case tests:
    - `testApproximation()` expects subtext `"Approximation"` for very large exponent.
    - `test42()` validates easter-egg-style terms (`life`, `universe`) map to `42`.
    - `testFunctions()` checks function syntax acceptance/rejection (`sqrt(4)`, prefix handling, numeric function names).
  - Version-gated test:
    - `#if QALCULATE_MAJOR_VERSION > 2 || QALCULATE_MINOR_VERSION > 6`
    - Enables `testErrorDetection()` for newer libqalculate APIs/behavior.
- **Dependencies:** `KRunner/AbstractRunnerTest`, Qt Test, `libqalculate/includes.h`, plus runtime calculator runner plugin via test config.
- **Integration role:** Acts as contract tests between user query text and runner output formatting/match generation; guards known bugfixes (bug IDs in comments).
- **Risks:**
  - Version guard logic is broad (`major > 2 || minor > 6`) and not explicitly `major == 2 && minor > 6`; could be logically surprising on unusual version schemes.
  - Assertions often assume exactly one match; upstream ranking/filter changes may cause brittle failures.
  - Locale/format differences in libqalculate output could affect string-equality expectations.
- **Study notes:** Good map of parser acceptance boundaries: prefixless math, function patterns, hex conversions, superscript handling, and invalid-assignment rejection (`SDL_VIDEODRIVER=`).


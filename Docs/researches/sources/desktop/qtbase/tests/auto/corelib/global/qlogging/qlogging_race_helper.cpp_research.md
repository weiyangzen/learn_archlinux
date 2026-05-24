# Research: sources/desktop/qtbase/tests/auto/corelib/global/qlogging/qlogging_race_helper.cpp

Source group: `group-015086-867e7e7aa375`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work item `group-015086-867e7e7aa375`

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlogging/BLACKLIST`
- **Purpose**: Suppresses known-failing test rows for qlogging backtrace formatting on specific target.
- **Important config**:
  - Blacklists `qMessagePattern:backtrace`
  - Blacklists `qMessagePattern:backtrace depth,separator`
  - Scope: `b2qt 32bit`, linked to `QTBUG-121389`.
- **Dependencies**: Qt test blacklist mechanism (testlib runner reads this file).
- **Integration role**: Stabilizes CI by excluding flaky/unsupported backtrace cases on that platform.
- **Risks**: Can hide regressions if issue is fixed but blacklist remains; platform-specific behavior may drift.
- **Study notes**: Cross-check with `tst_qlogging.cpp` rows of same names and bug lifecycle before removing.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlogging/CMakeLists.txt`
- **Purpose**: Build wiring for qlogging test suite and helper executables.
- **Important symbols/config**:
  - Builds helpers: `qlogging_helper`, `qlogging_race_helper`.
  - Builds tests: `tst_qlogging`, `tst_qmessagelogger`.
  - Adds dependency so tests can launch helpers: `add_dependencies(tst_qlogging qlogging_helper qlogging_race_helper)`.
  - GNU/non-MinGW: adds `-rdynamic` for usable backtraces.
  - `qlogging_helper` visibility set to default for symbol exposure in stack traces.
  - `QT_MESSAGELOGCONTEXT` define enabled where needed.
- **Dependencies**: `Qt::Core`, Qt internal CMake APIs (`qt_internal_add_test`, `qt_internal_add_executable`), shared `disablecoredumps.cpp`.
- **Integration role**: Ensures runtime helper binaries exist beside tests; enables backtrace-sensitive assertions.
- **Risks**: Toolchain/platform differences can break backtrace expectations; missing `-rdynamic` or symbol visibility weakens stack-frame tests.
- **Study notes**: This file is the contract between test data in `tst_qlogging.cpp` and helper process behavior.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlogging/qlogging_helper.cpp`
- **Purpose**: Controlled log producer process used by `tst_qlogging` for pattern/format/backtrace assertions.
- **Important symbols/config**:
  - Global static `T t;` emits constructor/destructor logs (tests static lifetime logging).
  - `MyClass::mySlot1()` -> `myFunction()` emits `from_a_function 34`; used by backtrace tests.
  - `NEVER_INLINE` attributes improve deterministic stack frames.
  - `Thread` with fixed object name `"1234567890ABCDE"` tests `%{threadname}`.
  - `qSetMessagePattern("[%{type}] %{message}")` then reset to default with empty pattern.
- **Dependencies**: `QCoreApplication`, `QLoggingCategory`, `QMetaObject::invokeMethod`, `QThread`, moc (`Q_OBJECT`).
- **Integration role**: External process fixture for environment-driven logging behavior (`QT_MESSAGE_PATTERN`, fatal warning env vars).
- **Risks**: Output ordering and destructor timing may vary across platforms; backtrace frame exactness is compiler/ABI-sensitive.
- **Study notes**: Line numbers and message text are intentionally stable because tests match substrings literally.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlogging/qlogging_race_helper.cpp`
- **Purpose**: Reproducer for fatal-warning abort race (main thread vs auxiliary thread warning).
- **Important symbols/config**:
  - UNIX path installs `SIGABRT` handler that writes to a pipe then blocks forever (`poll(nullptr,0,-1)`), allowing deterministic synchronization.
  - Requires `QT_FATAL_WARNINGS=1`; exits with failure otherwise.
  - Starts aux thread that logs warning, waits for abort signal, then logs warning from main.
- **Dependencies**:
  - Qt: `QCoreApplication`, `QThread`.
  - UNIX syscalls/signals: `pipe`, `sigaction`, `write`, `read`, `poll`.
- **Integration role**: Helper executable consumed by `tst_qlogging::fatalWarningsRaceCondition()`.
- **Risks**: Non-UNIX unsupported (hard fail via `qFatal`); signal-handler logic is low-level and sensitive to platform semantics.
- **Study notes**: Design intentionally hangs after first abort interception to avoid process termination races while test validates crash status.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlogging/tst_qlogging.cpp`
- **Purpose**: Main behavioral test suite for Qt message handling, formatting, patterns, fatal policies, and function-name cleanup.
- **Important symbols/config**:
  - Test class `tst_qmessagehandler`.
  - Global capture state via `customMessageHandler` (`s_type`, `s_file`, `s_line`, `s_function`, `s_message`).
  - `initTestCase()` baseline env strips `QT_MESSAGE_PATTERN`, forces stderr logging.
  - `qMessagePattern_data()` includes valid/invalid placeholders, conditionals, time formats, thread info, backtrace formats.
  - Backtrace rows heavily gated (`__GLIBC__`, non-static Qt, x86, non-ASan, etc.).
  - `fatalWarnings_data()/fatalWarnings()` validate `QT_FATAL_WARNINGS` and `QT_FATAL_CRITICALS` crash behavior.
  - `fatalWarningsRaceCondition()` launches `qlogging_race_helper`.
  - Internal-only (`QT_BUILD_INTERNAL`) tests huge matrix for `qCleanupFuncinfo()` demangling/canonicalization.
- **Dependencies**:
  - QtCore + QtTest + (optionally) `QProcess` (`QT_CONFIG(process)`).
  - OS-specific signal expectations (`SIGABRT` on UNIX, Windows fast-fail codes).
  - External helpers: `qlogging_helper`, `qlogging_race_helper`.
- **Integration role**: Primary conformance/regression guard for Qt logging subsystem across formatting, context metadata, and fatal escalation.
- **Risks**:
  - Highly environment-sensitive (platform, compiler, sanitizer, build mode, process support).
  - String-fragile assertions (exact message substrings and symbolic backtrace content).
  - Time-based tests near midnight handled but still timing-sensitive.
- **Study notes**:
  - Internal demangling tests double as ABI/pretty-printer compatibility suite.
  - Blacklist entries map to `backtrace` rows defined here.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlogging/tst_qmessagelogger.cpp`
- **Purpose**: Unit tests focused on `QMessageLogger` API correctness (typed logging, category-aware logging, disabled paths).
- **Important symbols/config**:
  - `Q_LOGGING_CATEGORY` declarations with default levels (`debug/info/warning/critical`).
  - `LoggerMessageInfo` + `customMessageHandler` capture emitted message context.
  - Data-driven rows cover message types and optional debug-stream path (`QT_NO_DEBUG_STREAM` guarded).
  - Tests:
    - `logMessage()`: plain `QMessageLogger` with printf or stream APIs.
    - `logMessageWithLoggingCategory()` and disabled variant.
    - `logMessageWithCategoryFunction()` using static category functions.
    - `logMessageWithNoDebug()` ensures suppression.
- **Dependencies**: `qlogging.h`, `qloggingcategory.h`, QtTest; relies on `QT_MESSAGELOG_*` macros for context.
- **Integration role**: Verifies front-door logging API emits correct type/message/context and honors category enablement.
- **Risks**: Compile-time flags alter coverage (`QT_NO_DEBUG_STREAM`); global message handler state means tests must reset cleanly (they do in `cleanup()`).
- **Study notes**: Good reference for expected `QMessageLogger` semantics when adding new log APIs or changing category filtering behavior.


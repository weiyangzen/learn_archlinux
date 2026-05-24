# Research: sources/desktop/qtbase/src/testlib/qteamcitylogger_p.h

Source group: `group-014699-f7e0243f5e9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/testlib/qtaptestlogger.cpp`
- **Purpose**: Implements `QTapTestLogger` (TAP v13 output) for QtTest, including TAP plan, per-test lines, diagnostics, and YAMLish blocks.
- **Important symbols/config**:
  - `QTapTestLogger::{startLogging,stopLogging,addIncident,addMessage}`
  - `m_gatherMessages`, `m_messages`, `m_comments`, `m_firstExpectedFail` control deferred emission and expected-fail handling.
  - `YAML_INDENT` fixed to two spaces for consumer compatibility.
  - `#if QT_CONFIG(regularexpression)` enables parsing of `QVERIFY/QCOMPARE/QCOMPARE_OP` failure text into structured fields (`wanted/found`, `expected/actual`, `type`, `message`).
- **Dependencies**:
  - Private QtTest internals: `qtestlog_p.h`, `qtestresult_p.h`, `QTestPrivate::generateTestIdentifier`, `appendCharBuffer`.
  - Optional `QRegularExpression` for diagnostics parsing.
- **Integration role**:
  - Registered as one logger backend selected via `-tap` in argument parsing (`qtestcase.cpp`).
  - Consumes incident/message callbacks from test execution and serializes to TAP-compatible stream.
- **Risks**:
  - Parsing failure descriptions is explicitly fragile (string-format dependent); format changes in assertion text can degrade structured diagnostics.
  - TAP consumer differences around `TODO/SKIP` semantics and YAML key support may cause inconsistent CI interpretation.
  - Message buffering logic depends on correct `enterTestFunction/enterTestData` sequencing.
- **Study notes**:
  - Expected-fail (`XFail`/blacklisted variants) is represented as TODO-like metadata and may be delayed until a concrete incident line.
  - Data-function messages are emitted via synthetic “Data prepared” test lines (`flushMessages()`).

## FILE: `sources/desktop/qtbase/src/testlib/qtaptestlogger_p.h`
- **Purpose**: Private class declaration for TAP logger backend.
- **Important symbols/config**:
  - Inherits `QAbstractTestLogger`, overrides lifecycle and event hooks.
  - Internal helpers: `outputTestLine`, `outputBuffer`, `beginYamlish/endYamlish`, `flushComments/flushMessages`.
  - State buffers and flag: `m_firstExpectedFail`, `m_comments`, `m_messages`, `m_gatherMessages`.
- **Dependencies**:
  - `QtTest/private/qabstracttestlogger_p.h`.
- **Integration role**:
  - Defines logger contract used by `QTestLog` dispatcher.
- **Risks**:
  - Private API warning: interface may change between Qt versions; unsuitable for external stable integration.
- **Study notes**:
  - Empty overrides for unsupported features (`leaveTestFunction`, `addBenchmarkResult`) indicate TAP backend scope.

## FILE: `sources/desktop/qtbase/src/testlib/qteamcitylogger.cpp`
- **Purpose**: Implements TeamCity service-message logger backend for QtTest.
- **Important symbols/config**:
  - `QTeamCityLogger::{startLogging,stopLogging,addIncident,addMessage}`.
  - Escaping logic in `tcEscapedString()` for TeamCity protocol (`|`, `[]`, `'`, newlines).
  - `pendingMessages` accumulates diagnostics and stdout payload per test.
  - Silent mode behavior via `QTestLog::verboseLevel() < 0` suppresses non-fatal output.
- **Dependencies**:
  - QtTest internals (`qtestresult_p`, `qtestlog_p`), locale helper `ascii_isspace` from `qlocale_p.h`.
- **Integration role**:
  - Used when `-teamcity` output mode is chosen; maps Qt incidents/messages to `##teamcity[...]` commands.
- **Risks**:
  - Correctness depends on strict escaping; malformed escaping can break TeamCity parser.
  - Test start/finish tracking via function-name changes can be sensitive to identifier generation differences.
  - XFail handling is asymmetrical (stored as pending message rather than direct failure/ignored event).
- **Study notes**:
  - `flowID` set from current test object name and reused for all messages in suite flow.
  - Skip emits `testIgnored`; fail/xpass emit `testFailed`.

## FILE: `sources/desktop/qtbase/src/testlib/qteamcitylogger_p.h`
- **Purpose**: Private declaration of TeamCity logger backend.
- **Important symbols/config**:
  - Buffers: `currTestFuncName`, `pendingMessages`, `flowID`.
  - Helpers: `tcEscapedString`, `escapedTestFuncName`, `addPendingMessage`.
- **Dependencies**:
  - `qabstracttestlogger_p.h`, `QString`.
- **Integration role**:
  - Defines callback surface consumed by QtTest logging framework.
- **Risks**:
  - Private header (no compatibility guarantees).
- **Study notes**:
  - No benchmark-specific output by design (`addBenchmarkResult` empty).

## FILE: `sources/desktop/qtbase/src/testlib/qtest.h`
- **Purpose**: High-level QtTest public header aggregating core test APIs/macros and convenience wrappers.
- **Important symbols/config**:
  - `QTEST_MAIN_WRAPPER`, `QTEST_MAIN`, `QTEST_GUILESS_MAIN`, `QTEST_APPLESS_MAIN`.
  - `QTEST_SET_MAIN_SOURCE_PATH` and batch registration mode (`QTEST_BATCH_TESTS`).
  - Template compare helpers for lists, flags, mixed integer widths.
  - Optional low-DPI behavior via `TESTCASE_LOWDPI`.
- **Dependencies**:
  - Pulls core QtTest headers (`qtestcase.h`, `qtestdata.h`, `qbenchmark.h`, etc.).
  - Conditionally includes GUI/widgets/network helpers.
- **Integration role**:
  - Primary include used by tests; wires main-function scaffolding to `QTest::qExec`.
- **Risks**:
  - Macro-driven main generation can hide initialization order issues if custom setup is needed.
  - Batch/non-batch behavior differences affect registration and execution model.
- **Study notes**:
  - Contains cross-type `qCompare` specializations to reduce friction in common type-mismatch assertions.

## FILE: `sources/desktop/qtbase/src/testlib/qtest_gui.h`
- **Purpose**: GUI-focused QtTest extensions: type stringifiers and compare helpers for GUI classes.
- **Important symbols/config**:
  - `toString` specializations for `QColor`, `QRegion`, vectors, `QKeySequence`.
  - `qCompare` overloads for `QIcon`, `QImage`, `QPixmap` with detailed mismatch reporting.
  - Forces `QT_GUI_LIB` for feature enabling.
- **Dependencies**:
  - GUI types (`QImage`, `QPixmap`, `QIcon`, vectors, etc.) and event simulation headers.
- **Integration role**:
  - Included transitively by widget tests / GUI test mains to improve diagnostics.
- **Risks**:
  - `QIcon` compare relies on pointer reinterpretation (`sizeof(QIcon)==sizeof(void*)` assertion), tied to implementation assumptions.
  - `QImage/QPixmap` equality checks can be sensitive to DPR/format differences.
- **Study notes**:
  - Good example of layered compare logic: null state -> DPR -> size -> format -> pixel equality.

## FILE: `sources/desktop/qtbase/src/testlib/qtest_network.h`
- **Purpose**: Network-type diagnostic stringification for QtTest comparisons/log output.
- **Important symbols/config**:
  - `QTest::toString<QHostAddress>` with protocol-specific names.
  - Free `toString` for `QNetworkReply::NetworkError`, `QNetworkCookie`, `QList<QNetworkCookie>`.
  - Forces `QT_NETWORK_LIB`.
- **Dependencies**:
  - QtNetwork metaobject/enums (`QMetaEnum` lookup from `QNetworkReply`).
- **Integration role**:
  - Enables readable QCOMPARE output for network classes.
- **Risks**:
  - Enum name lookup returns empty string if metadata lookup fails.
- **Study notes**:
  - Handles unknown host-address parse failures explicitly for clearer failure text.

## FILE: `sources/desktop/qtbase/src/testlib/qtest_widgets.h`
- **Purpose**: Widget-specific test helpers, mainly `QSizePolicy` string conversion.
- **Important symbols/config**:
  - `QTest::Internal::toString` overloads for `QSizePolicy::Policy`, `ControlTypes`, full `QSizePolicy`.
  - Global `toString` wrappers returning heap-duplicated C strings.
  - Forces `QT_WIDGETS_LIB`.
- **Dependencies**:
  - `QMetaEnum` reflection on `QSizePolicy` enum metadata.
- **Integration role**:
  - Improves assertion diagnostics in widget layout/policy tests.
- **Risks**:
  - Depends on enum metadata availability; API enum changes can affect text output.
- **Study notes**:
  - Encodes multiple policy dimensions (stretch, control type, HFW/WFH, retain size).

## FILE: `sources/desktop/qtbase/src/testlib/qtestaccessible.cpp`
- **Purpose**: Defines static storage accessors for accessibility test helper state.
- **Important symbols/config**:
  - `QTestAccessibility::eventList()` and `instance()` with `Q_CONSTINIT` statics.
  - Compiled only under `QT_CONFIG(accessibility)`.
- **Dependencies**:
  - `qtestaccessible.h`.
- **Integration role**:
  - Backing storage for event capture/verification utilities used in accessibility tests.
- **Risks**:
  - Global static state means cross-test contamination risk if cleanup is missed.
- **Study notes**:
  - Minimal implementation; behavior is largely in header inline code.

## FILE: `sources/desktop/qtbase/src/testlib/qtestaccessible.h`
- **Purpose**: Accessibility-event capture/verification utility for tests.
- **Important symbols/config**:
  - `QVERIFY_EVENT(event)` macro delegates to `QTestAccessibility::verifyEvent`.
  - `QTestAccessibility` static lifecycle (`initialize`, `cleanup`), event queue APIs, custom update handler.
  - `QTestAccessibility_cmpEvent` compares event payloads for many event subclasses.
  - `copyEvent()` deep-copies specific accessible event types.
- **Dependencies**:
  - `QAccessible` update/root handlers; `QGuiApplication`; QtTest wait helpers.
- **Integration role**:
  - Hooks global accessibility update stream and allows deterministic assertions on emitted events.
- **Risks**:
  - Manual heap allocation and raw pointer list (`QList<QAccessibleEvent*>`) require strict cleanup discipline.
  - Global handler replacement can interfere with other components if used concurrently.
  - Lambda captures and object-destroy tracking mutate copied event internals (`m_object`) and rely on Qt internals.
- **Study notes**:
  - `verifyEvent` waits up to ~250ms (5×50ms) for asynchronous event arrival before timing out.
  - Includes deprecated alias/operator compatibility for older internal use.

## FILE: `sources/desktop/qtbase/src/testlib/qtestassert.h`
- **Purpose**: Lightweight assertion macros for internal testlib invariants.
- **Important symbols/config**:
  - `QTEST_ASSERT`, `QTEST_ASSERT_X` wrap `qt_assert/qt_assert_x`.
- **Dependencies**:
  - `QtCore/qglobal.h`.
- **Integration role**:
  - Used throughout testlib internals for hard precondition checks.
- **Risks**:
  - Assertion semantics depend on build configuration and may abort process.
- **Study notes**:
  - Separate from QCOMPARE/QVERIFY runtime test reporting; this is internal sanity checking.

## FILE: `sources/desktop/qtbase/src/testlib/qtestblacklist.cpp`
- **Purpose**: Parses and applies `BLACKLIST` rules to skip/mark tests by environment conditions.
- **Important symbols/config**:
  - `keywords()` builds baseline condition set from OS/compiler/arch/build flags.
  - `activeConditions()` augments with distro/version and `QTEST_ENVIRONMENT`.
  - `parseBlackList()`, `checkBlackLists()`, `blacklistKeywords()` in `QTestPrivate`.
  - Global state: `ignoreAll`, `ignoredTests`.
- **Dependencies**:
  - `QSysInfo`, `QOperatingSystemVersion`, environment vars, `QTest::qFindTestData("BLACKLIST")`.
- **Integration role**:
  - Called during `QTest::qInit()`; consulted per test/data row in `qtestcase.cpp`.
- **Risks**:
  - Global static parsed state is process-wide; dynamic environment changes after parse won’t apply.
  - Parsing is simple line-based; malformed bracket syntax or ambiguous tags can silently mis-scope rules.
  - Condition tokenization by spaces limits expressiveness.
- **Study notes**:
  - Supports negation (`!key`), versioned keys (e.g. `msvc-2022`, `rhel-7.6`), and global/function/local/global+local tag matching.

## FILE: `sources/desktop/qtbase/src/testlib/qtestblacklist_p.h`
- **Purpose**: Private declarations for blacklist parsing/query APIs.
- **Important symbols/config**:
  - Exported internal functions:
    - `parseBlackList()`
    - `checkBlackLists(slot, data, global)`
    - `blacklistKeywords()`
- **Dependencies**:
  - `qttestglobal.h`, private `qglobal_p.h`.
- **Integration role**:
  - Shared internal contract (notably also for QQuickTest per comment).
- **Risks**:
  - Private API stability not guaranteed.
- **Study notes**:
  - `Q_TESTLIB_EXPORT` indicates cross-module internal linkage needs.

## FILE: `sources/desktop/qtbase/src/testlib/qtestcase.cpp`
- **Purpose**: Core runtime of QtTest execution: argument parsing, logger setup, test method discovery/invocation, data-driven execution, benchmarking loops, skip/xfail/blacklist handling, watchdog timeout, compare/stringify helpers, and lifecycle (`qInit/qRun/qCleanup/qExec`).
- **Important symbols/config**:
  - Execution pipeline: `qExec -> qInit -> qRun -> qCleanup`.
  - Class `TestMethods` handles slot discovery (`isValidSlot`) and invocation flow (`initTestCase`, per-test, cleanup).
  - `qtest_qParseArgs()` supports loggers (`txt/csv/xml/lightxml/junitxml/teamcity/tap`), verbosity, repeat, blacklist skipping, benchmark backends.
  - `WatchDog` thread enforces per-function timeout (`QTEST_FUNCTION_TIMEOUT`, default 5 min) with stack trace on timeout.
  - Blacklist integration via `QTestPrivate::parseBlackList()` + `checkBlackLists()`.
  - Data lookup APIs: `qData/qGlobalData/qElementData`, row/column creation, `QFINDTESTDATA` resolution logic.
  - Throw-on-fail/skip runtime toggles (`setThrowOnFail`, `setThrowOnSkip`) using atomic ref-counts.
- **Dependencies**:
  - Heavy QtCore + QtTest private internals (`QTestLog`, `QTestResult`, `QTestTable`, benchmark/crash handler/signal dumper).
  - Platform-specific blocks (Windows, Unix, macOS, Android, WASM, optional valgrind/perf/xctest).
- **Integration role**:
  - Central orchestrator for all QtTest-based tests and logger backends.
- **Risks**:
  - Large cross-platform, macro-heavy control flow increases maintenance complexity.
  - Many globals/statics (`currentTestObject`, delays, repetitions, flags) make reentrancy intentionally unsupported.
  - Exception behavior depends on compile flags and macros (`QTEST_THROW_ON_FAIL/SKIP`), can surprise mixed codebases.
  - CLI parser has many mode interactions (multiple loggers, stdout exclusivity, repeat limitations).
- **Study notes**:
  - `qFindTestData` has explicit multi-location search order (binary dir, install tests path, source-relative, resources, cwd, main source path, supplied source dir).
  - Benchmark execution uses warmup/accumulation/median selection with optional minimum-total threshold.
  - Unknown function/data-tag handling reports possible matches and records failures without immediate process abort.

## FILE: `sources/desktop/qtbase/src/testlib/qtestcase.h`
- **Purpose**: Public QtTest assertion and harness API/macros; template compare/report machinery.
- **Important symbols/config**:
  - Core macros: `QVERIFY`, `QCOMPARE`, `QCOMPARE_OP_*`, `QTRY_*`, `QSKIP`, `QEXPECT_FAIL`, `QFETCH`, `QTEST`, `QCOMPARE_3WAY`.
  - Exception-aware behavior via `QTEST_FAIL_ACTION` / `QTEST_SKIP_ACTION`, `QVERIFY_THROWS_*`.
  - Exported runtime APIs: `qExec`, `qInit/qRun/qCleanup`, throw-on-fail toggles, message filtering, test-data APIs, compare helpers.
  - Generic compare/template infrastructure in `QTest::Internal` (`Compare<>`, formatter helpers).
- **Dependencies**:
  - QtCore meta/object/type utilities; chrono; optional concepts/three-way comparison.
- **Integration role**:
  - Main user-facing interface used by test authors; bridges macros to `qtestcase.cpp` runtime/reporting.
- **Risks**:
  - Macro semantics can differ by exception support and compile-time toggles.
  - `QTRY_*` loops can mask timing issues if overused; timeout diagnostics help but behavior is polling-based.
  - Template overload resolution for compares/pointers/char* can be subtle in ambiguous types.
- **Study notes**:
  - `QTRY_*` uses dynamic step sizing and a second timeout pass for debug hinting when near-threshold.
  - Header provides both low-level primitives and high-level ergonomic macros; understanding failure action flow is key.


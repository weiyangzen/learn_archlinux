# Research: sources/desktop/qtbase/src/testlib/qtestcrashhandler_unix.cpp

Source group: `group-014700-3856668a9226`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/testlib/qtestcase.qdoc`
- **Purpose:** Canonical Qt Test documentation for assertion/comparison macros, event simulation APIs, data-driven testing, skipping/xfail, benchmark macros, and `toString()` customization.
- **Important symbols/config:** Documents behavior and constraints of `QVERIFY*`, `QCOMPARE*` (including 6.4 typed variants and 6.9 `QCOMPARE_3WAY`), `QTRY_*` retry macros, exception macros, `QTEST_*_MAIN`, `QFINDTESTDATA`, `QEXPECT_FAIL`, and `QTest::TestFailMode`.
- **Dependencies/integration role:** User-facing contract for implementations spread across `qtestresult`, `qtestlog`, input simulation headers (`qtestkeyboard.h`, `qtestmouse.h`, `qtesttouch.h`, `qtestwheel.h`), and data table types.
- **Risks/study notes:** High drift risk vs implementation (especially versioned behavior); critical semantics to retain are actual/expected ordering, retry timeout/event processing, and `toString()` heap ownership (`new[]`/`delete[]`).

### `sources/desktop/qtbase/src/testlib/qtestcase_p.h`
- **Purpose:** Private extension header for testcase registry hooks.
- **Important symbols/config:** Under `QT_CONFIG(batch_test_support)`, exports `qGetTestCaseNames()` and `qGetTestCaseEntryFunction()`.
- **Dependencies/integration role:** Bridges public testcase execution with internal batch registry (`qtestregistry_*`).
- **Risks/study notes:** Private ABI only; compile-time feature gating means callers must handle absent symbols when batch support is off.

### `sources/desktop/qtbase/src/testlib/qtestcoreelement_p.h`
- **Purpose:** Templated core for log/XML-ish elements with attributes.
- **Important symbols/config:** `QTestCoreElement<ElementType>`, `addAttribute()`, attribute lookup by `QTest::AttributeIndex`, `elementName()` mapping `LogElementType` to string tags.
- **Dependencies/integration role:** Base for `QTestElement`; used by JUnit/XML streamers and logger backends.
- **Risks/study notes:** Raw-pointer ownership and linear attribute lookup; enum-to-array indexing must stay synchronized with `LogElementType` definitions.

### `sources/desktop/qtbase/src/testlib/qtestcrashhandler_p.h`
- **Purpose:** Cross-platform crash-handler interface for Qt Test.
- **Important symbols/config:** `DebuggerProgram`, `prepareStackTrace()`, `generateStackTrace()`, `maybeDisableCoreDump()`, platform-specific `FatalSignalHandler`/`WindowsFaultHandler`.
- **Dependencies/integration role:** Public-private contract implemented by Unix/Windows crash-handler source files; consumed during test runtime initialization.
- **Risks/study notes:** Heavy platform branching (`Q_OS_*`, wasm/thread config); behavior differences are intentional and must be considered in CI triage.

### `sources/desktop/qtbase/src/testlib/qtestcrashhandler_unix.cpp`
- **Purpose:** Unix crash handling: signal interception, contextual crash output, optional debugger-based stack traces.
- **Important symbols/config:** Fatal signal list, async-signal-safe formatting/writes, alternate signal stack (`sigaltstack`), env controls (`QTEST_DISABLE_STACK_DUMP`, `QTEST_DISABLE_CORE_DUMP`, `QTEST_PAUSE_ON_CRASH`), debugger selection (`gdb`/`lldb`).
- **Dependencies/integration role:** Uses `QTestLog` timing/current test name and platform APIs (`sigaction`, `ucontext`, `fork/execvp`) to improve post-crash diagnostics.
- **Risks/study notes:** Async-signal-safety constraints are critical; architecture-specific PC extraction is partial; core behavior differs by OS/processor and may silently degrade (no stack trace).

### `sources/desktop/qtbase/src/testlib/qtestcrashhandler_win.cpp`
- **Purpose:** Windows crash handling via unhandled exception filter and symbol resolution.
- **Important symbols/config:** `WindowsFaultHandler`, `windowsFaultHandler`, `DebugSymbolResolver` (dynamic `dbghelp.dll` use), `alreadyDebugging()` via `IsDebuggerPresent()`.
- **Dependencies/integration role:** Produces crash diagnostics and stack frame symbolization for Qt Test on Windows.
- **Risks/study notes:** `prepareStackTrace()` and debugger-launch path are explicitly unfinished (`### Implement...`), so parity with Unix stack dumping is incomplete.

### `sources/desktop/qtbase/src/testlib/qtestdata.cpp`
- **Purpose:** Runtime storage for one data row in data-driven tests.
- **Important symbols/config:** `QTestDataPrivate` (`tag`, `parent`, `void** data`, `dataCount`), type-checked `append()`, `QMetaType::create/destroy`.
- **Dependencies/integration role:** Works with `QTestTable`; consumed by test execution/result reporting.
- **Risks/study notes:** Strong assert-driven failure model on type mismatch; raw storage and manual metatype lifecycle; includes 64-bit `qsizetype`→`int` compatibility shim.

### `sources/desktop/qtbase/src/testlib/qtestdata.h`
- **Purpose:** Public-ish data-row API for test table population.
- **Important symbols/config:** `QTestData`, `append`, accessors, stream operators (`operator<<`) including C-string to `QString` conversion and optional `char8_t`.
- **Dependencies/integration role:** Called from `_data` functions; pairs with `QTestTable`.
- **Risks/study notes:** Ownership is internal; template insertion depends on `qMetaTypeId<T>()` availability.

### `sources/desktop/qtbase/src/testlib/qtestelement.cpp`
- **Purpose:** Concrete tree node for structured test-log output.
- **Important symbols/config:** Child list management (`addChild`, `childElements`), parent pointer bookkeeping.
- **Dependencies/integration role:** Extends `QTestCoreElement`; used by JUnit/XML streamers.
- **Risks/study notes:** Manual recursive ownership via raw pointers; only elements with defined type are accepted as children.

### `sources/desktop/qtbase/src/testlib/qtestelement_p.h`
- **Purpose:** Private declaration for `QTestElement`.
- **Important symbols/config:** Inherits `QTestCoreElement<QTestElement>`, stores `listOfChildren` and `parent`.
- **Dependencies/integration role:** Shared internal model for structured log formatting.
- **Risks/study notes:** Private header stability not guaranteed.

### `sources/desktop/qtbase/src/testlib/qtestelementattribute.cpp`
- **Purpose:** Attribute key/value storage for log elements.
- **Important symbols/config:** `setPair()`, `name()` mapping from `AttributeIndex` to literal names, `value()`, `index()`.
- **Dependencies/integration role:** Used by `QTestCoreElement` and streamers when serializing attributes.
- **Risks/study notes:** Raw C-string duplication/freeing; attribute-name array must track enum order exactly.

### `sources/desktop/qtbase/src/testlib/qtestelementattribute_p.h`
- **Purpose:** Private enums and attribute class declarations for logging structure.
- **Important symbols/config:** `QTest::AttributeIndex`, `QTest::LogElementType`, `QTestElementAttribute`.
- **Dependencies/integration role:** Foundational enum contract for element/attribute serialization code.
- **Risks/study notes:** Enum values are index-sensitive across multiple arrays; changing order is high-risk.

### `sources/desktop/qtbase/src/testlib/qtestevent.h`
- **Purpose:** Event object model and replay list (`QTestEventList`) for GUI test scripting.
- **Important symbols/config:** Event subclasses (`QTestKeyEvent`, `QTestKeyClicksEvent`, `QTestMouseEvent`, `QTestDelayEvent`), `clone()`, `simulate()`, add* convenience APIs.
- **Dependencies/integration role:** Wraps `QTest::keyEvent`, `mouseEvent`, `qWait`; integrates with widget tests.
- **Risks/study notes:** Raw-pointer list ownership with deep-copy cloning; behavior heavily gated by `QT_GUI_LIB`/`QT_WIDGETS_LIB`.

### `sources/desktop/qtbase/src/testlib/qtestevent.qdoc`
- **Purpose:** Documentation for `QTestEventList` APIs and replay behavior.
- **Important symbols/config:** Covers key/mouse/delay adders and `simulate(QWidget*)`.
- **Dependencies/integration role:** User contract for `qtestevent.h` inline implementation.
- **Risks/study notes:** Must stay aligned with compile-time feature gating and overload semantics.

### `sources/desktop/qtbase/src/testlib/qtesteventloop.h`
- **Purpose:** Singleton helper to run bounded local event loops in tests.
- **Important symbols/config:** `enterLoop(...)`, `changeInterval(...)`, `exitLoop()`, timeout flag, `QBasicTimer`.
- **Dependencies/integration role:** Used by test waiting patterns and failure paths (`QTestResult::addFailure` exits loop on main thread).
- **Risks/study notes:** Thread-affinity handling via queued invoke is important; singleton lifetime tied to `QCoreApplication`.

### `sources/desktop/qtbase/src/testlib/qtesthelpers_p.h`
- **Purpose:** Misc private test utilities (file-name capability, window positioning, widget display behavior, SSL/macOS compatibility checks).
- **Important symbols/config:** `canHandleUnicodeFileNames()`, `centerOnScreen()`, `setFrameless()`, `androidCompatibleShow()`, `ensurePositionTopLeft()`, `isSecureTransportBlockingTest()`.
- **Dependencies/integration role:** Support helpers for platform-sensitive test setup.
- **Risks/study notes:** Platform branch complexity is high; behavior may vary by QPA/backend/OS SDK, especially Wayland/Android/macOS SSL paths.

### `sources/desktop/qtbase/src/testlib/qtestjunitstreamer.cpp`
- **Purpose:** Serializes `QTestElement` trees into JUnit-style XML output.
- **Important symbols/config:** `formatStart/End`, `formatAttributes`, `formatAfterAttributes`, recursion via `outputElements`, CDATA handling for text nodes.
- **Dependencies/integration role:** Feeds `QJUnitTestLogger` output sink; relies on XML quoting from `QXmlTestLogger`.
- **Risks/study notes:** Fixed indent buffer (`char indent[20]`) can truncate deep nesting indentation (formatting-only risk); correctness depends on element/attribute enum-name mappings.

### `sources/desktop/qtbase/src/testlib/qtestjunitstreamer_p.h`
- **Purpose:** Private interface for JUnit streaming helper.
- **Important symbols/config:** Formatter/output method declarations and logger pointer.
- **Dependencies/integration role:** Used by JUnit logger backend.
- **Risks/study notes:** Private API, no stability guarantees.

### `sources/desktop/qtbase/src/testlib/qtestkeyboard.h`
- **Purpose:** Inline keyboard event synthesis for `QWindow` and `QWidget`.
- **Important symbols/config:** `QTest::KeyAction`, `sendKeyEvent`, modifier press/release sequencing, optional shortcut override events, delay handling.
- **Dependencies/integration role:** Backing implementation for many documented keyboard macros/functions in `qtestcase.qdoc`.
- **Risks/study notes:** Focus target fallback chain is complex; tests can become timing/focus sensitive; modifier ordering correctness is crucial for shortcut behavior.

### `sources/desktop/qtbase/src/testlib/qtestlog.cpp`
- **Purpose:** Central logging runtime: incident counters, logger registry, message interception, warning handling, and lifecycle.
- **Important symbols/config:** `LoggerRegistry` (atomic shared logger set), message handler install/uninstall, ignore/fail-on-warning lists, counters (`passes/fails/skips/blacklists`), log-mode factory.
- **Dependencies/integration role:** Core hub called by `QTestResult` and logger backends (`plain`, `xml`, `junit`, `teamcity`, `tap`, etc.).
- **Risks/study notes:** Global mutable state + concurrency require care; warning cap logic and ignored-message bookkeeping can mask issues if misused.

### `sources/desktop/qtbase/src/testlib/qtestlog_p.h`
- **Purpose:** Private static API contract for logging operations.
- **Important symbols/config:** `QTestLog::LogMode`, incident/message APIs, logger management, counters, timing helpers.
- **Dependencies/integration role:** Used broadly across test execution internals.
- **Risks/study notes:** Private surface; additions/removals ripple across many internal components.

### `sources/desktop/qtbase/src/testlib/qtestmouse.cpp`
- **Purpose:** Defines exported mutable timestamp seed for simulated mouse events.
- **Important symbols/config:** `QTest::lastMouseTimestamp`.
- **Dependencies/integration role:** Consumed by `qtestmouse.h` to synthesize monotonic event timestamps.
- **Risks/study notes:** Global mutable variable can cause inter-test coupling if not reset predictably.

### `sources/desktop/qtbase/src/testlib/qtestmouse.h`
- **Purpose:** Mouse event synthesis for window/widget tests.
- **Important symbols/config:** `MouseAction`, `mouseEvent(...)` overloads, `mouseDoubleClickInterval` constant (500ms), external `qtestMouseButtons` state, `qt_handleMouseEvent`.
- **Dependencies/integration role:** Implements documented mouse helpers and underpins `QTestEventList` mouse replay.
- **Risks/study notes:** Timestamp/delay logic directly affects double-click generation; fallback QWidget path behavior differs from QPA path.

### `sources/desktop/qtbase/src/testlib/qtestregistry.cpp`
- **Purpose:** Batch test registry implementation.
- **Important symbols/config:** Singleton `TestRegistry`, `registerTest`, lookup by name, list names.
- **Dependencies/integration role:** Used when `batch_test_support` is enabled to dispatch named test entrypoints.
- **Risks/study notes:** No explicit synchronization; expected use is startup-time registration and read-mostly lookup.

### `sources/desktop/qtbase/src/testlib/qtestregistry_p.h`
- **Purpose:** Private declaration for batch test registry.
- **Important symbols/config:** `TestEntryFunction = std::function<int(int,char**)>`, `QHash<QString, TestEntryFunction>`.
- **Dependencies/integration role:** Consumed by `qtestcase_p.h` accessors and batch infrastructure.
- **Risks/study notes:** Feature-gated by `QT_REQUIRE_CONFIG(batch_test_support)`.

### `sources/desktop/qtbase/src/testlib/qtestresult.cpp`
- **Purpose:** Core assertion/result engine: test context state, failure/skip/xfail semantics, compare/report formatting.
- **Important symbols/config:** Global current-test pointers/tags, `expectFail` tracking, `verify`, overloaded `compare`, generic `reportResult`/`report3WayResult`, `QTEST_FATAL_FAIL` env handling.
- **Dependencies/integration role:** Main bridge between assertion macros and `QTestLog`; also interacts with `QTestEventLoop` on failure.
- **Risks/study notes:** Many global states mean ordering-sensitive behavior; message formatting truncation is possible; xfail state must be cleared consistently to avoid false outcomes.

### `sources/desktop/qtbase/src/testlib/qtestresult_p.h`
- **Purpose:** Private declaration for `QTestResult` static API.
- **Important symbols/config:** Full lifecycle/state APIs and compare/report interfaces used by macros.
- **Dependencies/integration role:** Compile-time backbone for assertion macro implementations.
- **Risks/study notes:** Signature compatibility is important; even typoed parameter names in declarations can confuse readers/tools.

### `sources/desktop/qtbase/src/testlib/qtestspontaneevent.h`
- **Purpose:** Tiny adapter to mark synthetic events as spontaneous.
- **Important symbols/config:** `QSpontaneKeyEvent::setSpontaneous(QEvent*)`.
- **Dependencies/integration role:** Used by keyboard/mouse synthetic event paths.
- **Risks/study notes:** Minimal logic; naming is historical and slightly awkward (`Spontane`).

### `sources/desktop/qtbase/src/testlib/qtestsystem.h`
- **Purpose:** Aggregator include for core/gui/widgets test support headers.
- **Important symbols/config:** Includes `qtestsupport_core.h` and optional GUI/widgets counterparts.
- **Dependencies/integration role:** Convenience include used by input simulation headers.
- **Risks/study notes:** Pure include glue; feature macros determine availability.

### `sources/desktop/qtbase/src/testlib/qtesttable.cpp`
- **Purpose:** Data-table implementation for data-driven tests (columns + tagged rows).
- **Important symbols/config:** `QTestTablePrivate` element/data containers, duplicate-tag tracker, global/current table statics.
- **Dependencies/integration role:** Owns `QTestData` rows; used by `_data` setup and row iteration during execution.
- **Risks/study notes:** Duplicate columns/tags only warn; global table lifetime and static pointers can cause hidden coupling across tests.

### `sources/desktop/qtbase/src/testlib/qtesttable_p.h`
- **Purpose:** Private declaration for `QTestTable`.
- **Important symbols/config:** Column/row API, lookup, global/current table accessors.
- **Dependencies/integration role:** Used by `QTestData` and test runner internals.
- **Risks/study notes:** Private API subject to change.

### `sources/desktop/qtbase/src/testlib/qtesttostring.h`
- **Purpose:** `QTest::toString` framework for failure diagnostics across many Qt/std types.
- **Important symbols/config:** Template fallback strategy, enum/flags handling, explicit specializations, CBOR/tuple/pair/chrono formatters, helper exports (`toPrettyCString`, etc.).
- **Dependencies/integration role:** Used heavily by `QCOMPARE` and `QTestResult` formatting logic.
- **Risks/study notes:** Returned buffers require `delete[]`; missing formatter or debug-stream support can trigger compile-time/static-assert failures for built-ins.

### `sources/desktop/qtbase/src/testlib/qtesttouch.h`
- **Purpose:** Thin wrappers creating touch event sequences.
- **Important symbols/config:** `touchEvent(QWidget*...)` and `touchEvent(QWindow*...)` returning sequence objects.
- **Dependencies/integration role:** Entry point into `QTouchEventSequence` machinery documented in `qtestcase.qdoc`.
- **Risks/study notes:** Mostly pass-through; behavior correctness depends on lower-level sequence implementation.

### `sources/desktop/qtbase/src/testlib/qtestutil_macos.mm`
- **Purpose:** macOS-specific test utilities for UI/session stability and crash-dialog behavior.
- **Important symbols/config:** `disableWindowRestore()`, `macCrashReporterWillShowDialog()`, RAII `AppNapDisabler`.
- **Dependencies/integration role:** Supports crash-handler decisions and stable test runtime behavior on macOS.
- **Risks/study notes:** Objective-C runtime and preference semantics may change across macOS releases; manual retain/release must stay balanced.

### `sources/desktop/qtbase/src/testlib/qtestutil_macos_p.h`
- **Purpose:** Private declarations for macOS utility helpers/classes.
- **Important symbols/config:** Function declarations plus `AppNapDisabler` class with `id m_activity`.
- **Dependencies/integration role:** Included by macOS-specific internals (e.g., crash handler).
- **Risks/study notes:** Private, platform-bound API surface.

### `sources/desktop/qtbase/src/testlib/qtestwheel.h`
- **Purpose:** Wheel-event synthesis helper for `QWindow`.
- **Important symbols/config:** `qt_handleWheelEvent`, `QTest::wheelEvent(...)` with `angleDelta`, `pixelDelta`, modifiers, and phase.
- **Dependencies/integration role:** Complements mouse/keyboard/touch simulation APIs.
- **Risks/study notes:** Emits warnings for out-of-window positions or zero deltas; no explicit timestamp control unlike mouse path.

### `sources/desktop/qtbase/src/testlib/qttestglobal.h`
- **Purpose:** Global Qt Test definitions and export/config glue.
- **Important symbols/config:** `QTEST_VERSION*`, HP-UX export workaround, `QTest::TestFailMode`, `QTest::ComparisonOperation`.
- **Dependencies/integration role:** Base include for most Qt Test headers; defines enums consumed by result/logging/macro layers.
- **Risks/study notes:** Core enum additions must be mirrored in switch statements across `qtestresult`/docs to avoid mismatch.


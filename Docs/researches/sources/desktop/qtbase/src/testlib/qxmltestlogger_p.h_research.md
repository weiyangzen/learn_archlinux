# Research: sources/desktop/qtbase/src/testlib/qxmltestlogger_p.h

Source group: `group-014701-55c7346c7183`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/testlib/qxctestlogger.mm`
- **Purpose:** ObjC++ bridge that maps QtTest execution/events into XCTest’s runtime/reporting model, mainly for Xcode-integrated runs.
- **Important symbols/config:** `QtTestLibWrapper +load`, `QtTestLibTests::performTest`, `QtTestLibTest` name overrides, `ThreadBarriers` semaphore enum, `QXcodeTestLogger::{startLogging,enterTestFunction,addIncident,addMessage}`, `parseCommandLineArgument()`, static `s_currentTestLogger`.
- **Dependencies:** Private XCTest classes/categories (`XCTestProbe`, `XCTestDriver`), GCD (`dispatch_*`), QtTest internals (`QTestResult`, `QTestLog`, `QAbstractTestLogger`), manual ObjC memory management (`retain/release`, `NSAutoreleasePool`).
- **Integration role:** Coordinates two threads (main app + XCTest runner) via barriers; wraps Qt test object/function/data-tag into XCTest suite/case/run hierarchy; reports pass/fail/skip messages in XCTest-compatible style.
- **Risks:** Uses private/deprecated XCTest APIs and file notes probable bit-rot; complex barrier/`atexit_b` sequencing can deadlock/hang on lifecycle changes; early return in `+load` leaks autorelease pool; `parseCommandLineArgument()` does `argument + (strlen(argument) - 7)` without length guard (potential UB on short strings); behavior gated by runtime args and `isTesting`, so hard to exercise in normal builds.
- **Study notes:** Trace barrier state transitions first (startup, startLogging, main exit); verify scope filtering (`testScope`, inverse scope, forced tests); audit argument parsing defensively.

## `sources/desktop/qtbase/src/testlib/qxctestlogger_p.h`
- **Purpose:** Private declaration for `QXcodeTestLogger` backend.
- **Important symbols/config:** Inherits `QAbstractTestLogger`; overrides lifecycle/event hooks; static probes `canLogTestProgress()`, `parseCommandLineArgument()`, `isActive()`; maintains `NSMutableArray<XCTestRun *> *m_testRuns`.
- **Dependencies:** QtTest private logger base, ObjC forward declarations (`XCTest`, `XCTestRun`, `NSMutableArray`), libdispatch include.
- **Integration role:** Public surface consumed by QtTest logging pipeline; implementation in `.mm`.
- **Risks:** Private header explicitly unstable; ObjC/C++ boundary means ABI and ownership assumptions are fragile.
- **Study notes:** Read together with `.mm`; this file is minimal but defines contract QtTest core relies on.

## `sources/desktop/qtbase/src/testlib/qxmltestlogger.cpp`
- **Purpose:** XML logger implementation for QtTest with two modes: full standalone document (`Complete`) and embeddable fragment (`Light`).
- **Important symbols/config:** `xmlMessageType2String`, `xmlIncidentType2String`, `startLogging/stopLogging`, `enter/leaveTestFunction`, `addIncident`, `addMessage`, `addBenchmarkResult`; escaping pipeline `xmlQuote`, `xmlCdata`, `allocateStringFn` (buffer growth up to 2 MiB).
- **Dependencies:** QtCore (`qglobal`, `QLibraryInfo`), QtTest internals (`QTestLog`, `QTestResult`, benchmark internals), `QTestCharBuffer`, `qt_asprintf`.
- **Integration role:** Serializes test environment, function durations, incidents/messages, benchmark metrics into Qt-specific XML consumed by tooling/CI parsers.
- **Risks:** If escaping/allocation fails, entries are silently omitted (data loss rather than hard failure); 2 MiB cap rejects very large fields; XML correctness depends on careful split handling of `]]>` and attribute entity escaping; output schema is custom and tightly coupled to downstream expectations.
- **Study notes:** Validate emitted XML against real parsers for edge cases (`]]>`, huge messages, null/empty file/tag fields); compare `Complete` vs `Light` consumers.

## `sources/desktop/qtbase/src/testlib/qxmltestlogger_p.h`
- **Purpose:** Private interface for XML logger.
- **Important symbols/config:** `QXmlTestLogger::XmlMode { Complete, Light }`; overrides for logging callbacks; public static escaping helpers returning `bool`, private fixed-buffer variants returning `int`.
- **Dependencies:** `QAbstractTestLogger` and QtTest private buffer/types via includes.
- **Integration role:** Defines the logger API used by testlib internals/factory selection.
- **Risks:** Private API warning applies; changing enum/escape semantics can break log compatibility.
- **Study notes:** Keep paired with `.cpp` to understand return-value conventions (success vs empty vs invalid).

## `sources/desktop/qtbase/src/testlib/removed_api.cpp`
- **Purpose:** Compatibility shim file for APIs removed since Qt 6.8 when `QT_TESTLIB_BUILD_REMOVED_API` and feature macro gates are active.
- **Important symbols/config:** `Q_TESTLIB_EXPORT char *QTest::toString(const void *p)` forwarding via `const volatile void *` overload.
- **Dependencies:** `qtest.h`, macro gate `QT_TESTLIB_REMOVED_SINCE(6, 8)`.
- **Integration role:** Preserves source/binary compatibility for legacy callers during transition windows.
- **Risks:** Relies on presence of `toString(const volatile void *)`; if overload set changes, forwarding could break/ambiguate; placeholder comments indicate additional removed APIs may still need implementation.
- **Study notes:** Check `qtest.h` overload set and removed-API policy docs to confirm intended compatibility horizon.

## `sources/desktop/qtbase/src/testlib/selfcover.cmake`
- **Purpose:** Build-time self-coverage configuration for Qt TestLib using Coco-style compiler wrappers/options.
- **Important symbols/config:** `FEATURE_testlib_selfcover`; `__qt_testlib_patch_compiler_name()` prefixes compiler tool names with `cs`; `qt_internal_apply_testlib_coverage_options(target)` adds include/exclude and `--cs-mcc`/`--cs-mcdc`.
- **Dependencies:** CMake toolchain variables (`CMAKE_C_COMPILER`, `CMAKE_CXX_COMPILER`, `*_AR`, `*_RANLIB`), project source dir variable, target compile/link option APIs.
- **Integration role:** Restricts instrumentation to `src/testlib` and enables stronger condition/decision coverage metrics for validating testlib itself.
- **Risks:** Assumes `cs*` wrapper binaries exist and are compatible; global compiler-name patching can affect all subsequent configuration; wildcard path filtering may misbehave with unusual source layouts.
- **Study notes:** Confirm where this file is included in the top-level build flow and whether toolchain mutation occurs early enough (and only when intended).


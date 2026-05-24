# Research: sources/desktop/qtbase/src/testlib/doc/src/qttest-best-practices.qdoc

Source group: `group-014710-a27c85134aad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/testlib/doc/src/dontdocument.qdoc`
- **Purpose:** Excludes internal/non-API Qt Test symbols from generated public docs.
- **Important symbols/config:** `\dontdocument (...)` list includes `QTestEventLoop`, `QTestData`, `QMetaTypeId`, several event helper classes.
- **Dependencies:** QDoc parsing; symbol names must match actual code symbols.
- **Integration role:** Documentation hygiene gate to keep internal testlib implementation details out of public API docs.
- **Risks:** Symbol renames/additions can leak internals into docs if this list is not updated.
- **Study notes:** Track alongside testlib internal class churn.

## `sources/desktop/qtbase/src/testlib/doc/src/qt-webpages.qdoc`
- **Purpose:** Defines external reference pages used by Qt Test docs.
- **Important symbols/config:** `\externalpage` entries for Coco, gcov, gMock.
- **Dependencies:** External URLs and titles; QDoc cross-link resolution.
- **Integration role:** Central external-link registry for references in other `.qdoc` pages.
- **Risks:** Link rot / moved URLs.
- **Study notes:** Validate links periodically in doc CI/link-check.

## `sources/desktop/qtbase/src/testlib/doc/src/qt6-changes.qdoc`
- **Purpose:** Migration note page for Qt Test changes in Qt 6.
- **Important symbols/config:** `\page testlib-changes-qt6.html`; documents move from `QTouchEventSequence(QWidget*)` APIs to `QTouchEventWidgetSequence`; `QTest::touchEvent(QWidget*)` return-type change.
- **Dependencies:** Accurate mapping to real API changes.
- **Integration role:** Upgrade guidance surfaced from module index/toc.
- **Risks:** Drift if later API revisions aren’t reflected.
- **Study notes:** Key for source-compat migration audits, especially widget touch tests.

## `sources/desktop/qtbase/src/testlib/doc/src/qttest-best-practices.qdoc`
- **Purpose:** Comprehensive guidance for writing reliable, maintainable Qt autotests.
- **Important symbols/config:** Covers `QCOMPARE`, `QVERIFY`, `QTRY_*`, `QSKIP`, `QEXPECT_FAIL`, `QSignalSpy`, `QTest::ignoreMessage`, `QTest::failOnWarning`, environment/tooling patterns (`QT_FATAL_WARNINGS`, Xephyr/offscreen examples).
- **Dependencies:** Cross-links to tutorial chapters, external tools (Coco/gcov/gMock), build-system snippets (CMake/qmake).
- **Integration role:** Policy/standards document for contributors and reviewers; referenced from index/toc.
- **Risks:** Long normative doc can become stale vs. evolving CI/platform behavior.
- **Study notes:** High-value for test flakiness prevention (timeouts, side effects, platform gating, warning discipline).

## `sources/desktop/qtbase/src/testlib/doc/src/qttest-index.qdoc`
- **Purpose:** Main landing page for Qt Test module documentation.
- **Important symbols/config:** `\page qttest-index.html`; includes module-use snippets for CMake/qmake; links guides/reference; explicit note: no binary compatibility guarantee.
- **Dependencies:** Included `module-use.qdocinc` sections and linked topic pages.
- **Integration role:** Top-level navigational hub for users entering Qt Test docs.
- **Risks:** Broken includes/links if downstream pages or anchors move.
- **Study notes:** Good starting point to understand module scope and compatibility expectations.

## `sources/desktop/qtbase/src/testlib/doc/src/qttest-toc.qdoc`
- **Purpose:** Table-of-contents page listing Qt Test topic pages.
- **Important symbols/config:** `\page qttest-toc.html`; nested list of tutorial chapters and key topic links.
- **Dependencies:** Linked page titles/anchors must remain stable.
- **Integration role:** Navigation structure for full module topic set.
- **Risks:** TOC can desync from actual content set.
- **Study notes:** Useful map for coverage checks of doc completeness.

## `sources/desktop/qtbase/src/testlib/doc/src/qttest.qdoc`
- **Purpose:** Declares the QtTest module/class reference metadata.
- **Important symbols/config:** `\module QtTest`, `\qtcmakepackage Test`, `\qtvariable testlib`, `\ingroup modules`, keyword/brief.
- **Dependencies:** QDoc module system and package-variable naming conventions.
- **Integration role:** Binds module identity to generated class reference pages and build-system metadata docs.
- **Risks:** Wrong package/variable tags would mislead integration instructions.
- **Study notes:** Canonical module descriptor; minimal but structurally important.

## `sources/desktop/qtbase/src/testlib/doc/src/qttestlib-manual.qdoc`
- **Purpose:** Core manual: framework overview, test creation/build/run, CLI options, env vars, benchmarking, global data, and tutorial index.
- **Important symbols/config:** Key APIs/macros (`QTEST_MAIN`, `QBENCHMARK`, `QFETCH_GLOBAL`, `QTest::qExec`, logging/test/benchmark CLI flags, env vars like `QTEST_FUNCTION_TIMEOUT`, `QTEST_FATAL_FAIL`).
- **Dependencies:** Many snippets/includes (`code/...`, `building-examples.qdocinc`) and external CTest link.
- **Integration role:** Primary operational reference for using Qt Test across workflows and platforms.
- **Risks:** Large surface area prone to drift (new flags/backends/platform caveats).
- **Study notes:** Treat as authoritative behavior contract for runner options and benchmark semantics.

## `sources/desktop/qtbase/src/testlib/doc/src/qttestlib-tutorial1.qdoc`
- **Purpose:** Tutorial chapter 1: first unit test setup and execution.
- **Important symbols/config:** `QObject` test class, private slots, `QVERIFY` vs `QCOMPARE`, `QTEST_MAIN`, moc include pattern.
- **Dependencies:** Snippet files under `tutorial1/` and shared code snippets.
- **Integration role:** Entry-level onboarding chapter in tutorial flow.
- **Risks:** Beginner-facing examples must stay aligned with current recommended boilerplate.
- **Study notes:** Focus on minimal executable test anatomy.

## `sources/desktop/qtbase/src/testlib/doc/src/qttestlib-tutorial2.qdoc`
- **Purpose:** Tutorial chapter 2: data-driven testing.
- **Important symbols/config:** `_data` function convention, `QTest::addColumn`, `QTest::newRow`/`addRow`, `QFETCH`, row/column naming uniqueness warning (Qt 6.5+).
- **Dependencies:** `tutorial2` snippets and cross-links to warning handling.
- **Integration role:** Teaches scalable test expansion pattern used widely in Qt autotests.
- **Risks:** Misuse of row naming/types leads to warnings or aborts.
- **Study notes:** Core pattern for reducing repetition and isolating failing data tags.

## `sources/desktop/qtbase/src/testlib/doc/src/qttestlib-tutorial3.qdoc`
- **Purpose:** Tutorial chapter 3: GUI event simulation.
- **Important symbols/config:** `QTest::keyClicks`, keyboard/mouse event helpers, requirement to show widget for shortcut testing.
- **Dependencies:** GUI classes + `QTest` APIs; `tutorial3` snippets.
- **Integration role:** Introduces non-native internal Qt event simulation approach.
- **Risks:** GUI timing/focus assumptions can cause flaky tests if setup is incomplete.
- **Study notes:** Pairs with best-practices timing guidance.

## `sources/desktop/qtbase/src/testlib/doc/src/qttestlib-tutorial4.qdoc`
- **Purpose:** Tutorial chapter 4: recording/replaying GUI event sequences.
- **Important symbols/config:** `QTestEventList`, `addKeyClick`, table-driven event list data, `simulate()`.
- **Dependencies:** `tutorial4` snippets; builds on chapter 2 data-driven model.
- **Integration role:** Demonstrates reusable scripted interaction sequences.
- **Risks:** Event-sequence assumptions may be widget/platform sensitive.
- **Study notes:** Useful for deterministic reproduction of input scenarios.

## `sources/desktop/qtbase/src/testlib/doc/src/qttestlib-tutorial5.qdoc`
- **Purpose:** Tutorial chapter 5: benchmarking with Qt Test.
- **Important symbols/config:** `QBENCHMARK`, one active benchmark block per test function, backend selection via CLI.
- **Dependencies:** `tutorial5` snippets and benchmark backend section in manual.
- **Integration role:** Bridges functional tests to performance-regression testing.
- **Risks:** Measuring setup/branching overhead by mistake can invalidate results.
- **Study notes:** Keep control-flow decisions outside `QBENCHMARK` scope.

## `sources/desktop/qtbase/src/testlib/doc/src/qttestlib-tutorial6.qdoc`
- **Purpose:** Tutorial chapter 6: selective skipping with `QSKIP`.
- **Important symbols/config:** `QSKIP()` behavior in test function, `_data`, `initTestCase`/`initTestCase_data`; contrast with `QEXPECT_FAIL`.
- **Dependencies:** Snippets and link to best-practices exclusion guidance.
- **Integration role:** Teaches non-failure exclusion semantics for unsupported/inapplicable cases.
- **Risks:** Overuse can hide regressions; unconditional skips in data-driven tests produce repeated skip noise.
- **Study notes:** Prefer targeted skips and document rationale clearly.


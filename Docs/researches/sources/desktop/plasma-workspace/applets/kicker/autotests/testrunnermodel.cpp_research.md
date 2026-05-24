# Research: sources/desktop/plasma-workspace/applets/kicker/autotests/testrunnermodel.cpp

Source group: `group-012448-48ac05b0250a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/kicker/autotests/CMakeLists.txt`

**Purpose**
Builds and registers the `testrunnermodel` autotest for Kicker’s runner model stack, including key production sources directly into the test binary.

**Important symbols/configuration**
- `ecm_add_test(...)`: defines test target `testrunnermodel`.
- Compiled sources include test file plus core model/runtime files:
  `runnermodel.cpp`, `runnermatchesmodel.cpp`, `abstractmodel.cpp`, `actionlist.cpp`, `containmentinterface.cpp`, `processrunner.cpp`.
- `LINK_LIBRARIES`: Qt test/quick + multiple KF6 and Plasma/Activities libs.
- `if (${HAVE_APPSTREAMQT})`: conditionally links `AppStreamQt`.
- `set_tests_properties(... REPEAT UNTIL_PASS:2)`: retries once on failure (flakiness mitigation).

**Dependencies**
- Build-time: ECM/CMake, Qt6, KF6 modules, Plasma libs, optional AppStreamQt.
- Runtime behavior of tests depends on KRunner/KSycoca environment prepared in test code.

**Integration role**
This target validates Kicker’s runner-query model behavior in CI and locally, with coverage spanning model internals and service-runner interactions.

**Risks**
- Broad link surface can increase brittleness when upstream KF6/Plasma APIs shift.
- `UNTIL_PASS:2` can mask intermittent failures instead of eliminating root causes.

**Study notes**
- Good entrypoint for mapping which runtime components `RunnerModel` needs.
- Conditional `AppStreamQt` link suggests optional result enrichment path worth tracing in source.

---

## FILE: `sources/desktop/plasma-workspace/applets/kicker/autotests/testrunnermodel.cpp`

**Purpose**
End-to-end-ish unit test for `RunnerModel` query lifecycle and merged-results behavior, using real runner infrastructure with controlled test data.

**Important symbols/configuration**
- Test class: `TestRunnerModel` with slots:
  `initTestCase`, `cleanupTestCase`, `testQuery`, `testMergeResults`.
- Fixture keyword: `s_keyword = "audacity"`.
- `initTestCase()`:
  - Enables `QStandardPaths` test mode.
  - Copies `audacity.desktop` fixture into test `ApplicationsLocation`.
  - Triggers/awaits `KSycoca` cache update via `databaseChanged` signal.
  - Disables DBus runners in `krunnerrc` (`Plugins` group) by scanning runner metadata `X-Plasma-API`.
- `testQuery()` checks:
  - Non-empty results for service runner query.
  - `countChanged` emission count stability.
  - `count == rowCount`.
  - Each top-level row resolves to `RunnerMatchesModel`.
  - Query change to nonsense keeps category count but empties per-category matches.
- `testMergeResults()` checks:
  - `setMergeResults(true)` collapses categories to one group.
  - Empty query clears merged row model.
- `cleanupTestCase()` removes test apps dir and cleans plugin config override.

**Dependencies**
- Internal: `RunnerModel`, `RunnerMatchesModel`.
- Qt: `QTest`, `QSignalSpy`, `QAbstractItemModelTester`, `QStandardPaths`.
- KDE: `KConfigGroup`, `KSharedConfig`, `KSycoca`, `KRunner::RunnerManager`.

**Integration role**
Acts as regression guard for Kicker search UX semantics:
- category persistence across query changes,
- asynchronous query completion signaling,
- merge-results mode correctness,
- runner ecosystem interaction under CI constraints.

**Risks**
- Async waits often ignore return values (`wait()` result not asserted in some spots), which can hide timing failures.
- Relies on filesystem and sycoca state; still potentially flaky across environments.
- DBus-runner disabling is config-based and assumes metadata convention remains stable.
- `qWarning()` in test may add noisy logs in CI.

**Study notes**
- Strong example of stabilizing KRunner tests by isolating app fixtures and disabling slow external runners.
- The “keep categories, clear matches” assertion captures intended model contract and is key for future refactors.
- `QAbstractItemModelTester` inclusion signals invariants on Qt model behavior beyond explicit assertions.


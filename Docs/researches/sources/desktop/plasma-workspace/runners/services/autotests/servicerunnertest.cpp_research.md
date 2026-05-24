# Research: sources/desktop/plasma-workspace/runners/services/autotests/servicerunnertest.cpp

Source group: `group-013127-e11483e17e14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/runners/services/autotests/CMakeLists.txt`

- **Purpose**
  - Defines autotest targets for the services runner test suite: one integration-style runner test and one focused Bitap algorithm test.
- **Important symbols/configuration**
  - `remove_definitions(-DQT_NO_CAST_FROM_ASCII)`: relaxes strict Qt ASCII-cast prohibition for this test scope.
  - `ecm_add_test(servicerunnertest.cpp ... LINK_LIBRARIES Qt::Test KF6::Service KF6::Runner)`: builds/runs service runner behavior tests with KDE Frameworks dependencies.
  - `krunner_configure_test(servicerunnertest krunner_services)`: wires runner test environment/plugin setup for KRunner services.
  - `ecm_add_test(bitaptest.cpp ... LINK_LIBRARIES Qt::Test)`: standalone algorithm test with only QtTest dependency.
- **Dependencies**
  - ECM test macros, Qt Test, KF6 Service, KF6 Runner, and KRunner test configuration macro.
- **Integration role**
  - Entry point that ensures both ranking/matching algorithm checks and full runner matching behavior are executed in CI/autotest runs.
- **Risks**
  - Build/test behavior depends on `krunner_configure_test` side effects; failures can look like logic regressions when they are environment/setup regressions.
- **Study notes**
  - If adding tests that require runner plugins/services fixtures, mirror `servicerunnertest` setup path rather than `bitaptest` minimal setup.

## `sources/desktop/plasma-workspace/runners/services/autotests/bitaptest.cpp`

- **Purpose**
  - Validates fuzzy matching primitive (`Bitap::bitap`) and relevance scoring (`Bitap::score`) used by services runner ranking.
- **Important symbols/configuration**
  - `Bitap::bitap(text, pattern, 1)` exercised across exact, substitution, insertion/deletion, transposition-like, and no-match cases.
  - `Bitap::Match{.size, .distance}` expected match metadata.
  - `std::nullopt` expectations define explicit rejection boundaries (too-long pattern, weak/irrelevant matches, non-adjacent swap cases).
  - `score(...)` checks normalization by string length and distance penalty (`-0.05` per distance at threshold 1, inferred from assertions).
- **Dependencies**
  - QtTest framework and local `../bitap.h` implementation.
- **Integration role**
  - Guards low-level matching semantics that directly affect service ranking/order in higher-level runner tests.
- **Risks**
  - Assertions hardcode nuanced behavior (e.g., transposition acceptance/rejection); algorithm refactors may break expected UX-relevance tuning.
  - Uses max-distance `1` only; broader distance behavior is untested here.
- **Study notes**
  - Read this file first to understand intended fuzzy-match contract before interpreting `servicerunnertest` ranking expectations.

## `sources/desktop/plasma-workspace/runners/services/autotests/servicerunnertest.cpp`

- **Purpose**
  - End-to-end verification of KRunner services runner matching/ranking against controlled desktop-entry fixtures and menu/sycoca state.
- **Important symbols/configuration**
  - Inherits `KRunner::AbstractRunnerTest`; core driver is `launchQuery(...)`.
  - `launchQueryAndSort(...)`: applies deterministic two-pass sort (`text` desc then stable `relevance` desc) to reduce flaky ties.
  - `initTestCase()` sets hermetic environment:
    - `QStandardPaths::setTestModeEnabled(true)`
    - installs `applications.menu` fixture
    - copies `.desktop` fixtures into test `ApplicationsLocation`
    - `setlocale(LC_ALL, "C.utf8")`
    - `KSycoca::self()->ensureCacheValid()`
    - `XDG_CURRENT_DESKTOP=KDE`
    - `initProperties()` for runner test harness.
  - Test coverage areas:
    - exact executable matches
    - comments vs name/keyword ranking (Konsole/Yakuake, Kate/Code)
    - category and multi-keyword matching
    - jump-list action matching
    - short query behavior (`do`, `sy`, `vsc`, `emo`, etc.)
    - disassociation/false-positive suppression
    - resource hygiene (`testINotifyUsage` checks no leaked inotify FDs)
    - desktop exec/env argument parsing assumptions (`/bin/true` id suffix).
- **Dependencies**
  - QtTest, QtCore FS/env APIs, KRunner test harness, KF service registry (`KSycoca`), POSIX (`getpid`, `/proc`, `setenv`, `setlocale`).
- **Integration role**
  - Primary regression net for user-visible launcher quality: ordering, relevance scoring, and fixture-backed service discovery.
- **Risks**
  - Highly expectation-driven ordering tests can be brittle when scoring weights evolve.
  - Linux-specific `/proc/<pid>/fd` and inotify assumptions reduce portability.
  - Fixture/content drift can cause many failures unrelated to core algorithm changes.
  - Some acknowledged fuzzy behavior is unstable/unclear (`Welcome Center` comment in `testCodeVsKateVsEmojier`).
- **Study notes**
  - Treat as ranking-spec documentation: test names map well to historical regressions and intended UX outcomes.
  - When modifying relevance math, update both algorithm tests (`bitaptest`) and these scenario expectations together.


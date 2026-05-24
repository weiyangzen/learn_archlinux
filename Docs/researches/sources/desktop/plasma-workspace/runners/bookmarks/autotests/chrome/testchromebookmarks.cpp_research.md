# Research: sources/desktop/plasma-workspace/runners/bookmarks/autotests/chrome/testchromebookmarks.cpp

Source group: `group-013111-30d7fe25922c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/runners/bookmarks/autotests/chrome/testchromebookmarks.cpp`

**Purpose**
- End-to-end unit tests for Chrome/Chromium bookmark runner behavior in KRunner’s bookmarks plugin.
- Verifies profile discovery, bookmark loading, matching/filtering, lifecycle (`prepare`/`teardown`), and error handling.

**Important symbols / configuration**
- `verifyMatch(BookmarkMatch&, title, url)`: helper asserting parsed title+URL correctness.
- `TestChromeBookmarks::initTestCase()`: sets `m_configHome` via `QFINDTESTDATA("chrome-config-home")`, so tests depend on packaged test data layout.
- `FindChromeProfile findChrome("chromium", m_configHome)`: profile scanner under test.
- `Chrome chrome(std::move(finder))`: target parser/matcher under test, fed by fake or real profile finder.
- `chrome.match(query, allBookmarksFlag)`: tested in both broad (`true`) and filtered (`false`) modes.

**Dependencies**
- Qt test framework: `QTest`, `QCOMPARE`, `QTEST_MAIN`, Qt string literal suffix `_s`.
- Runner internals: `browsers/chrome.h`, `browsers/chromefindprofile.h`, `favicon.h`.
- Test fixture data files:
  - `chrome-config-home/.config/chromium/{Default,Profile 1}/Bookmarks`
  - `Chrome-Bookmarks-Sample.json`
  - `Chrome-Bookmarks-SecondProfile.json`

**Integration role**
- Guards contract between profile discovery (`FindChromeProfile`) and bookmark ingestion/matching (`Chrome`).
- Confirms runner behavior expected by KRunner query flow:
  - No results before `prepare()`.
  - Graceful empty results on missing files.
  - Deterministic aggregation across multiple browser profiles.
  - `teardown()` clears cached results/state.

**Risks / fragility**
- Order-sensitive assertions (`matches[0..n]`, `profiles[0..1]`) may fail if implementation changes iteration order.
- Hardcoded `"chromium"` and path template assume specific directory conventions.
- Uses `QFINDTESTDATA`; failures can come from test-data packaging/path issues rather than logic regressions.
- `itShouldFindNothingWhenPrepareIsNotCalled()` stores `matches` but asserts with a second call; harmless but slightly redundant.

**Study notes**
- This file documents the behavioral contract of `Chrome` better than implementation comments likely do.
- Key semantics to retain during refactors: explicit initialization requirement, safe failure on absent files, and profile merge behavior.
- If introducing parallel parsing or new sort logic, revisit order-based checks first.

---

## FILE: `sources/desktop/plasma-workspace/runners/bookmarks/autotests/chrome/testchromebookmarks.h`

**Purpose**
- Declares the test suite and a local mock (`FakeFindProfile`) used to inject controlled profile inputs into `Chrome` tests.

**Important symbols / configuration**
- `class FakeFindProfile : public FindProfile`:
  - `addProfile(path, name, std::unique_ptr<Favicon>)` appends `Profile` entries.
  - `find() override` returns stored `QList<Profile>`.
- `class TestChromeBookmarks : public QObject` with `Q_OBJECT` and slot-based test cases.
- `m_configHome` fixture root shared by tests.

**Dependencies**
- `browsers/findprofile.h` for abstract finder and `Profile` type.
- `favicon.h` for favicon ownership/model compatibility.
- Qt object system (`QObject`, private slots) and STL `std::unique_ptr`.

**Integration role**
- Provides dependency injection seam so parser/matcher tests are isolated from filesystem profile discovery when needed.
- Keeps ownership semantics explicit for icons in test-created profiles, aligning with production object model.

**Risks / fragility**
- `find()` returns a copy of `m_profiles`; if production relies on move-only state transitions, this mock may not expose such issues.
- Mock is minimal and does not simulate finder errors/latency/partial corruption; only happy-path profile list injection.

**Study notes**
- Good example of lightweight test double for plugin architecture (`FindProfile` abstraction).
- The test suite is split cleanly: discovery tests use real `FindChromeProfile`; parsing/matching tests use `FakeFindProfile`.


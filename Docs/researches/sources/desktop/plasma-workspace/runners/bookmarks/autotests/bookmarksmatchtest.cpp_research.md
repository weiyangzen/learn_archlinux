# Research: sources/desktop/plasma-workspace/runners/bookmarks/autotests/bookmarksmatchtest.cpp

Source group: `group-013110-bd4dd8d0a37b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/runners/bookmarks/autotests/CMakeLists.txt`

**Purpose**
- Registers bookmark runner unit tests with KDE ECM (`ecm_add_tests`).

**Important symbols / configuration**
- `ecm_add_tests(...)`: declares three test sources:
  - `chrome/testchromebookmarks.cpp`
  - `firefox/testfirefoxbookmarks.cpp`
  - `bookmarksmatchtest.cpp`
- `LINK_LIBRARIES Qt::Test krunner_bookmarks_common`:
  - `Qt::Test` provides QTest framework.
  - `krunner_bookmarks_common` provides bookmark runner shared logic under test.

**Dependencies**
- KDE Extra CMake Modules (ECM) test macro availability.
- Qt Test module.
- Internal target `krunner_bookmarks_common`.

**Integration role**
- Build-system entry point that binds browser-specific parsing tests and bookmark matching behavior tests into the autotest suite.

**Risks**
- If `krunner_bookmarks_common` API changes without matching test updates, compile/link breaks will surface here.
- Test coverage is only as broad as listed files; omissions here silently reduce CI coverage.

**Study notes**
- This file is a test manifest, useful for quickly locating bookmark runner test surface and linked unit-under-test target.


### `sources/desktop/plasma-workspace/runners/bookmarks/autotests/bookmarksmatchtest.cpp`

**Purpose**
- Verifies `BookmarkMatch` behavior: conversion to `QueryMatch` and filtering/insertion via `addTo`.

**Important symbols / configuration**
- Test class: `TestBookmarksMatch : QObject` with QTest slots:
  - `testQueryMatchConversion()`
  - `testQueryMatchConversion_data()`
  - `testAddToList()`
- Data-driven test columns:
  - `searchTerm`, `bookmarkDescription`, `expectedMatchCategoryRelevance`, `expectedRelevance`.
- Core API under test:
  - `BookmarkMatch(...)`
  - `BookmarkMatch::asQueryMatch(nullptr)`
  - `BookmarkMatch::addTo(QList<BookmarkMatch>&, bool addEverything)`
- Assertions check:
  - `QueryMatch::text()` -> expected title (`"KDE Community"`).
  - `QueryMatch::data().toString()` -> expected URL.
  - `categoryRelevance()` and `relevance()` exact expected values.

**Dependencies**
- Qt test stack: `QObject`, `QTest`, Qt string literals (`Qt::StringLiterals`).
- KRunner types (`KRunner::BookmarkMatch`, `QueryMatch`) via included bookmark/firefox headers and linked common library.

**Integration role**
- Acts as a contract test for ranking/scoring semantics used by KRunner bookmark results.
- Guards user-visible relevance ordering behavior (exact vs partial title/url/description matches).

**Risks**
- Brittle to scoring-tuning changes: hardcoded relevance floats (`0.18`, `0.45`, `0.2`, `0.3`, `1.0`) can fail on intentional algorithm refinements.
- Assumes exact URL/text normalization behavior (e.g., `"https://somehost.com/"` exact-match semantics).
- `asQueryMatch(nullptr)` implies null-runner-context path is expected to be safe; if context becomes required, test will expose regression.

**Study notes**
- Good file to infer current scoring heuristics:
  - exact title/description -> `Highest`, relevance `1.0`
  - partial matches remain `Low` with distinct weights
  - URL exact/partial currently weighted similarly low.
- `testAddToList` documents `addEverything` gate semantics:
  - `false`: only matching entries inserted
  - `true`: all entries inserted regardless of match quality.


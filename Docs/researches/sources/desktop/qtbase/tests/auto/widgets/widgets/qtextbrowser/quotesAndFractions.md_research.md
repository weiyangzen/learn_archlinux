# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/quotesAndFractions.md

Source group: `group-016838-c7f7fa867fd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/.gitignore`
- **Purpose:** Ignore local test binary artifact `tst_qtextbrowser`.
- **Important symbols/configuration:** Single ignore entry: `tst_qtextbrowser`.
- **Dependencies:** Git ignore behavior only.
- **Integration role:** Keeps repo clean when running this auto test locally.
- **Risks:** If build outputs change path/name, stale binaries may appear unignored.
- **Study notes:** Typical for per-test-dir Qt autotest layouts.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/BLACKLIST`
- **Purpose:** Mark known failing test functions on specific platform(s).
- **Important symbols/configuration:** `forwardButton` and `sourceInsideLoadResource` blacklisted on `android`; references `QTBUG-87434`.
- **Dependencies:** Qt test blacklist mechanism, platform matcher.
- **Integration role:** Prevents expected Android failures from breaking CI.
- **Risks:** Can hide regressions if bug gets fixed but blacklist remains.
- **Study notes:** Useful pointer for platform-specific behavior differences.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/CMakeLists.txt`
- **Purpose:** Build `tst_qtextbrowser` and package test data.
- **Important symbols/configuration:** `qt_internal_add_test(...)`; recursive glob of `*.html`, `*.md`, `markdown.really`, and `subdir/*`; conditional `BUILTIN_TESTDATA` define.
- **Dependencies:** `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`, Qt internal test infrastructure.
- **Integration role:** Wires source + fixture files to test runner; supports standalone and in-tree Qt builds.
- **Risks:** `GLOB_RECURSE` can pull unintended files; behavior differs when `BUILTIN_TESTDATA` is enabled (some tests skip).
- **Study notes:** `BUILTIN_TESTDATA` materially affects URL/path semantics in tests.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/anchor.html`
- **Purpose:** Fixture for anchor navigation and fragment handling.
- **Important symbols/configuration:** Link to `file.html#anchor`; destination anchor `name="jumphere"`.
- **Dependencies:** Parsed by `QTextBrowser` HTML loader.
- **Integration role:** Used to verify no reload on fragment-only navigation and history/title behavior.
- **Risks:** Uses legacy named anchors; parser behavior differences could affect tests.
- **Study notes:** Keeps content minimal to isolate anchor logic.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/bigpage.html`
- **Purpose:** Long-scroll fixture to test viewport position/history restoration and anchor jumps.
- **Important symbols/configuration:** Very large `<p>` content; anchor `name="bottom"`; element `id="id-anchor"`.
- **Dependencies:** `QTextBrowser` rendering + `QScrollBar` state.
- **Integration role:** Enables assertions like `verticalScrollBar()->value() > 0` after navigation.
- **Risks:** Scroll-value assertions are coarse and potentially platform/font dependent (though threshold is intentionally loose).
- **Study notes:** Includes both `name` and `id` anchor targets to cover both mechanisms.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/firstpage.html`
- **Purpose:** Navigation fixture with two outgoing links.
- **Important symbols/configuration:** Links to `secondpage.html` and `thirdpage.html`.
- **Dependencies:** Local relative URL resolution in `QTextBrowser`.
- **Integration role:** Drives focus/highlight history behavior tests.
- **Risks:** Bare `<p>` tags (no close tags) rely on tolerant HTML parsing.
- **Study notes:** Link text strings are asserted directly by tests.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/heading.html`
- **Purpose:** HTML fixture for source-type detection and heading-level extraction.
- **Important symbols/configuration:** `<h3>` plus paragraph.
- **Dependencies:** HTML parser + block format heading metadata.
- **Integration role:** Baseline for `QTextDocument::HtmlResource` expectations.
- **Risks:** If heading-format mapping changes, `expectedMaxHeadingLevel` assertions fail.
- **Study notes:** Minimal fixture isolates heading metadata path.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/markdown.md`
- **Purpose:** Markdown fixture with standard `.md` extension.
- **Important symbols/configuration:** `###` heading and paragraph.
- **Dependencies:** `QT_CONFIG(textmarkdownreader)` feature toggle.
- **Integration role:** Tests auto-detection from extension/content and heading conversion.
- **Risks:** Without markdown support, behavior intentionally falls back to HTML path.
- **Study notes:** Used in matrix with expected source type varying by build config.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/markdown.really`
- **Purpose:** Markdown-content fixture with nonstandard extension.
- **Important symbols/configuration:** Same text as `markdown.md`, different filename.
- **Dependencies:** Explicit source-type argument to `setSource(...)`.
- **Integration role:** Differentiates explicit markdown parse vs unknown-type autodetect.
- **Risks:** Autodetect case intentionally should *not* treat this as markdown.
- **Study notes:** Good probe for extension-based heuristics boundaries.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/pagewithbg.html`
- **Purpose:** Fixture for document background propagation.
- **Important symbols/configuration:** `<title>Page With BG</title>`, `<body bgcolor="blue">`.
- **Dependencies:** HTML attribute mapping to root frame `BackgroundBrush`.
- **Integration role:** Validates background set and title captured in history.
- **Risks:** Legacy `bgcolor` attribute parsing could differ by renderer changes.
- **Study notes:** Title string is reused heavily in history assertions.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/pagewithimage.html`
- **Purpose:** Fixture to trigger relative image resource loading.
- **Important symbols/configuration:** `<img src="foobar.png"/>`.
- **Dependencies:** `loadResource` path resolution and document base URL logic.
- **Integration role:** Used to inspect `lastResource`, `sourceInsideLoadResource`, `baseInsideLoadResource`.
- **Risks:** Depends on current working directory setup in test init.
- **Study notes:** Central to known unsupported expectation (`QEXPECT_FAIL`) path.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/pagewithoutbg.html`
- **Purpose:** Control fixture for “no background color” case.
- **Important symbols/configuration:** No background-related HTML attributes.
- **Dependencies:** Root-frame format state reset on source changes.
- **Integration role:** Ensures previous background brush does not persist.
- **Risks:** If state-clearing regresses, false visual carry-over is caught.
- **Study notes:** Pairs directly with `pagewithbg.html`.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/qtextbrowser.html`
- **Purpose:** Minimal local file target for relative-path tests.
- **Important symbols/configuration:** Placeholder text only.
- **Dependencies:** File must exist for `setSource("subdir/../qtextbrowser.html")`.
- **Integration role:** Confirms path normalization/acceptance without empty document.
- **Risks:** Deleting/renaming breaks relative-links test path.
- **Study notes:** Content is irrelevant; existence is key.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/quotesAndFractions.md`
- **Purpose:** Unicode fidelity fixture for markdown ingestion.
- **Important symbols/configuration:** Curly apostrophe/quotes, ornamental quotes, small ampersand, vulgar fractions, guillemets.
- **Dependencies:** Markdown reader + Unicode text preservation through document blocks.
- **Integration role:** Validates exact text roundtrip via expected escaped string.
- **Risks:** Normalization/substitution differences could cause fragile equality failures.
- **Study notes:** Test only runs when markdown feature is enabled.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/secondpage.html`
- **Purpose:** Intermediate navigation fixture.
- **Important symbols/configuration:** Link to `thirdpage.html` with distinct anchor text.
- **Dependencies:** Relative link resolution + keyboard activation flow.
- **Integration role:** Enables history/focus restoration checks across multi-step navigation.
- **Risks:** Unclosed `<p>` again relies on permissive parser.
- **Study notes:** Link label distinguishes source page in assertions.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/thirdpage.html`
- **Purpose:** Terminal destination page fixture.
- **Important symbols/configuration:** Simple paragraph text.
- **Dependencies:** Basic HTML load path.
- **Integration role:** End state for first/second page navigation chains.
- **Risks:** Minimal; mostly existence/content sanity.
- **Study notes:** Used to clear selection after Enter-triggered navigation.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtextbrowser/tst_qtextbrowser.cpp`
- **Purpose:** Comprehensive widget autotest for `QTextBrowser` behavior: navigation, history signals/state, anchors, source/resource handling, focus behavior, encoding, markdown source-type detection, and Unicode.
- **Important symbols/configuration:**  
  - `TestBrowser`: overrides `loadResource` to capture `htmlLoadAttempts`, `lastResource`, `sourceInsideLoadResource`, `baseInsideLoadResource`.  
  - `HelpBrowser`: synthetic `qhelp://` resource provider for non-local relative URL resolution.  
  - `HackBrowser`: exposes protected focus traversal methods for direct testing.  
  - `initTestCase()` skips Wayland entirely due to known failure.  
  - `#ifdef BUILTIN_TESTDATA` gates tests requiring filesystem-relative semantics.  
  - `QEXPECT_FAIL` documents currently unsupported behavior in `sourceInsideLoadResource`.
- **Dependencies:** Qt Test (`QTest`, `QSignalSpy`), `QTextBrowser`, `QTextDocument` resource types, widget focus/scroll machinery, private `qapplication_p.h`.
- **Integration role:** Guards regression-sensitive behavior in Qt Widgets text browser component across parsing, UI interaction, and platform/config variability.
- **Risks:**  
  - GUI/focus tests can be flaky across platforms/window systems.  
  - Reliance on `QDir::setCurrent(...)` and local file semantics makes environment setup critical.  
  - Conditional skips/blacklists reduce coverage on Wayland/Android.  
  - Assertions on selected text/history ordering are brittle to subtle behavior changes.
- **Study notes:**  
  - Read alongside fixture files to map each slot to specific HTML/MD inputs.  
  - Distinguish “feature expected” vs “documented gap” via `QEXPECT_FAIL` and `BLACKLIST`.  
  - `sourceType_data/sourceType` and `unicode_data/unicode` form clean data-driven examples of Qt Test table usage.


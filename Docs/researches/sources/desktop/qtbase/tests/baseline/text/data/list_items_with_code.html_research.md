# Research: sources/desktop/qtbase/tests/baseline/text/data/list_items_with_code.html

Source group: `group-016868-a7fad00631ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/baseline/text/data/colored_list.html`

- **Purpose**: Baseline HTML fixture to validate Qt text/HTML rendering of list markers (`ul`/`ol`) under varied marker types, colors, and custom marker content.
- **Important symbols/configuration**:
  - `li.unchecked::marker { content: "\2610"; }` and `li.checked::marker { content: "\2612"; }` test CSS pseudo-element marker replacement with Unicode ballot box glyphs.
  - Mixed list types: default `ul`, `ul type="circle"`, `ul type="square"`, plus `ol` with `type` values `A`, `a`, `i`, `I`.
  - Color separation tests where `<li>` has one color and inner `<span>` has another (marker vs text color behavior).
  - `body` dark background with white default text increases contrast for visual diffing.
- **Dependencies**: Qt rich text HTML/CSS parser/layout engine support for HTML4 doctype, list `type` attribute, `::marker`, Unicode glyph rendering, inline styles.
- **Integration role**: Acts as deterministic visual input in `qtbase/tests/baseline/text` to catch regressions in marker style, numbering style, and color inheritance/override.
- **Risks**:
  - `::marker` support may vary by Qt version/backend; potential fragile baseline if feature support changes.
  - Font differences can alter marker glyph shape/metrics and cause baseline image diffs.
- **Study notes**: Good file for isolating marker/text color inheritance bugs and legacy HTML list type handling versus CSS-driven markers.

## `sources/desktop/qtbase/tests/baseline/text/data/emoji0.html`

- **Purpose**: Massive emoji rendering corpus (part 1) for baseline testing of grapheme shaping and fallback rendering.
- **Important symbols/configuration**:
  - Single-line `<body style="font-size: 14px">` densely enumerates emoji sequences.
  - Includes base emoji, variation-selector forms, skin-tone modifiers, ZWJ profession/gender sequences, and many compatibility variants.
- **Dependencies**: Unicode emoji segmentation/shaping, ZWJ handling, variation selectors, color emoji font availability, Qt text shaping stack (HarfBuzz/font fallback path).
- **Integration role**: Stress fixture for baseline visual tests; detects regressions in cluster formation, glyph fallback, and spacing across very large mixed emoji sets.
- **Risks**:
  - Highly environment-sensitive (OS emoji font/version changes can alter glyph design and baseline output).
  - Long single line may expose layout/wrapping or performance edge cases.
- **Study notes**: Use alongside `emoji1.html`/`emoji2.html` as a split dataset; this file emphasizes faces/people/professions and modifier combinations.

## `sources/desktop/qtbase/tests/baseline/text/data/emoji1.html`

- **Purpose**: Continuation corpus (part 2) focused on people actions, gestures, sports, and family/relationship ZWJ sequences.
- **Important symbols/configuration**:
  - Same minimal HTML wrapper and `font-size: 14px`.
  - Heavy use of gender variants, skin-tone modifiers, and ZWJ-composed roles/activities.
- **Dependencies**: Same as `emoji0.html`, with extra reliance on correct handling of long chains of person-activity-gender-tone combinations.
- **Integration role**: Extends coverage to movement/action emoji and complex family/relationship joins, improving regression detection breadth.
- **Risks**:
  - Incomplete/legacy ZWJ support can split one intended emoji into multiple glyphs.
  - Rendering differences across platforms likely; baseline maintenance burden is high.
- **Study notes**: Particularly useful when debugging grapheme cluster boundaries and emoji presentation selectors in human-figure sequences.

## `sources/desktop/qtbase/tests/baseline/text/data/emoji2.html`

- **Purpose**: Continuation corpus (part 3) covering hands/body parts, symbols, objects, transport, signs, punctuation-like emoji, and regional flags.
- **Important symbols/configuration**:
  - Very broad category coverage in one file; includes keycap sequences, variation-selector alternates, and many flag regional indicators.
  - Contains repeated variants with/without VS16 and some duplicate trailing black flags.
- **Dependencies**: Unicode rendering stack for regional indicator pairs, keycap composition, symbol emoji vs text presentation, fallback fonts for large codepoint range.
- **Integration role**: Final broad-spectrum baseline fixture ensuring non-human emoji classes and flags are not regressed.
- **Risks**:
  - Flag rendering depends on regional-indicator support; unsupported pairs may show letter glyphs.
  - Symbol presentation (`text` vs `emoji`) can differ by font/engine, causing expected-output drift.
- **Study notes**: High-value for catching regressions in less common composition classes (flags/keycaps/signs) that typical app tests miss.

## `sources/desktop/qtbase/tests/baseline/text/data/empty.html`

- **Purpose**: Empty-input fixture for parser/layout edge-case testing.
- **Important symbols/configuration**: File is intentionally blank (no HTML skeleton).
- **Dependencies**: Loader/parser behavior on empty source.
- **Integration role**: Verifies no-crash/no-artifact behavior and stable baseline output for zero-content documents.
- **Risks**: If test harness assumes non-empty DOM, this fixture can expose null/initialization bugs.
- **Study notes**: Useful sentinel case for guard-rail logic in document initialization and painting paths.

## `sources/desktop/qtbase/tests/baseline/text/data/list_items_with_code.html`

- **Purpose**: Regression fixture for `QTBUG-99148` around ordered-list items containing inline `<code>` and paragraph wrappers.
- **Important symbols/configuration**:
  - Comment references bug id: `<!-- QTBUG-99148 -->`.
  - Structure: `<ol><li><p>...<code>...</code>...</p></li>...` with varied code placement (middle/start/none).
- **Dependencies**: HTML block/inline layout rules in Qt rich text, list-item numbering alignment with mixed inline formatting.
- **Integration role**: Protects against regressions where inline code inside list items disrupts layout, numbering, or text flow.
- **Risks**:
  - Whitespace/inline-box handling around `<code>` can be fragile.
  - Font metrics differences between normal and monospace code font may shift baselines/line heights.
- **Study notes**: Good minimal reproducer pattern for list + inline-format interaction bugs; keep as targeted fixture rather than expanding with unrelated markup.


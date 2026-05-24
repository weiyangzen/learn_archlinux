# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextmarkdownimporter/data/headingBulletsContinuations.md

Source group: `group-016300-b8dde997898d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `front-marker-malformed1.md`
- **Purpose:** Negative fixture for front matter detection: opening `---` exists, but closing marker is malformed by being appended to YAML text (`name: "Pluto"---`).
- **Important symbols/config:** `---` marker syntax and strict line-boundary handling for YAML front matter.
- **Dependencies / integration role:** Consumed by `qtextmarkdownimporter` tests to verify parser does **not** treat this as valid front matter.
- **Risks:** Lenient parsers may incorrectly accept inline closing marker and strip content.
- **Study notes:** Confirms closing delimiter likely must be on its own line.

### `front-marker-malformed2.md`
- **Purpose:** Negative fixture where second marker is `--- ` (trailing space), intended to be invalid.
- **Important symbols/config:** Exact delimiter matching (`---` with no trailing chars).
- **Dependencies / integration role:** Ensures importer’s front matter recognizer is strict about marker formatting.
- **Risks:** Trimming whitespace too aggressively could misclassify malformed input as valid metadata.
- **Study notes:** Highlights whitespace sensitivity in line tokenization.

### `front-marker-malformed3.md`
- **Purpose:** Edge-case front matter abort: closing marker exists but file ends immediately (no trailing newline), comment says invalid.
- **Important symbols/config:** End-of-front-matter requires newline-terminated marker line.
- **Dependencies / integration role:** Tests EOF/newline handling in front matter state machine.
- **Risks:** Off-by-one EOF handling can produce inconsistent behavior across platforms/editors.
- **Study notes:** Useful for distinguishing line-based parser semantics vs byte-stream tolerance.

### `fuzz20450.md`
- **Purpose:** Fuzz regression input with replacement chars (`�`), mixed list markers and tab-indented lines.
- **Important symbols/config:** Invalid/unknown Unicode bytes, `*` list markers, tab indentation.
- **Dependencies / integration role:** Crash/robustness fixture for importer under malformed encoding and ambiguous structure.
- **Risks:** Unicode decoding + block/list parsing interaction can trigger asserts or mis-nesting.
- **Study notes:** Keep parser resilient to invalid codepoints without losing structural safety.

### `fuzz20580.md`
- **Purpose:** Fuzz regression with pipe/table-like syntax plus odd inline tokens (`<?\`?><?|\``).
- **Important symbols/config:** Leading `|`, alignment-like `--:|`, punctuation-heavy inline sequence.
- **Dependencies / integration role:** Exercises tokenizer around table detection and special-character runs.
- **Risks:** Mis-tokenization or pathological parser paths on symbol-dense short input.
- **Study notes:** Good candidate for finite-state transition audits in table/inline parsing.

### `headingBulletsContinuations.md`
- **Purpose:** Structured fixture for heading + nested/continued list paragraphs across tabs/spaces and blank lines.
- **Important symbols/config:** `# heading`, list markers (`-`), continuations via tab, 4 spaces, 2 spaces, nested bullets, trailing plain paragraph.
- **Dependencies / integration role:** Validates block continuation and list nesting rules in importer.
- **Risks:** Indentation normalization differences (tabs vs spaces) can alter hierarchy/paragraph binding.
- **Study notes:** Useful map for expected behavior of continuation paragraphs vs new list items.

### `oss-fuzz-42533775.md`
- **Purpose:** Minimal fuzz case: `---  ---` on one line, ambiguous front-matter/thematic-break-like token.
- **Important symbols/config:** Combined delimiter-like sequences separated by spaces.
- **Dependencies / integration role:** Regression guard for parser stability on compact malformed delimiter input.
- **Risks:** Ambiguous delimiter interpretation may trigger wrong parser mode transitions.
- **Study notes:** Tests strictness that markers are line-scoped, not inline composites.

### `paragraphs.md`
- **Purpose:** Fixture for paragraph handling and line-break semantics in writer/importer round-trips.
- **Important symbols/config:** Long auto-wrap paragraph, soft line breaks from editor behavior, Unicode Line Separator (`U+2028`) usage.
- **Dependencies / integration role:** Verifies paragraph/block boundaries and wrapping behavior with QTextMarkdownWriter/QTextEdit assumptions.
- **Risks:** Confusion between hard breaks, soft breaks, and block boundaries; Unicode separator mishandling.
- **Study notes:** Contains explicit behavioral comments that indicate intended mapping from editor blocks to markdown paragraphs.

### `thematicBreaks.md`
- **Purpose:** Comprehensive fixture for thematic break recognition vs false positives.
- **Important symbols/config:** Setext heading underline (`-------`), valid breaks (`***`, `*	*	*`, `---`, `_____`), invalid contexts (inside list/indented, extra leading content), trailing whitespace variants.
- **Dependencies / integration role:** Ensures importer correctly classifies horizontal rules under indentation/list/context constraints.
- **Risks:** Over-eager rule detection can break list content; whitespace/tab handling can flip valid/invalid status.
- **Study notes:** Good reference for precedence between list parsing and thematic-break parsing.

### `yaml-only.md`
- **Purpose:** Positive fixture for valid YAML front matter with no markdown body.
- **Important symbols/config:** Standard opening/closing `---`; scalar keys and sequence (`keywords` list).
- **Dependencies / integration role:** Confirms importer accepts metadata-only documents cleanly.
- **Risks:** Parser may require non-empty body or mishandle terminal blank section.
- **Study notes:** Baseline for front matter extraction independent of content rendering.

### `yaml.md`
- **Purpose:** Positive fixture combining valid YAML front matter and markdown body content.
- **Important symbols/config:** Metadata keys (`name`, `discoverer`, `title`, `keywords`) plus emphasis in body (`*Venus*`).
- **Dependencies / integration role:** End-to-end validation: front matter parsing, transition to body parsing, and inline markdown handling.
- **Risks:** Boundary bugs between metadata and document body; metadata stripping affecting first paragraph.
- **Study notes:** Canonical “happy path” counterpart to malformed front-marker fixtures.


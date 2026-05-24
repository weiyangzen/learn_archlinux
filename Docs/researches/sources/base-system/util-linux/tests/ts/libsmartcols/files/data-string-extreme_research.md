# Research: sources/base-system/util-linux/tests/ts/libsmartcols/files/data-string-extreme

Source group: `group-009453-e16259f2f674`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-bool`
- **Purpose:** Column definition fixture for a boolean field in `libsmartcols` tests.
- **Important config:** `name=BOOL,right,type=boolean,json=boolean` (right alignment, boolean typing, JSON boolean serialization hint).
- **Dependencies:** Must be interpreted by the test harness/parser that reads `name=...,key=...` column spec lines.
- **Integration role:** Pairs with boolean data fixtures (notably `data-bool`) to validate typing/format behavior.
- **Risks / study notes:** Behavior depends on parser strictness for boolean lexical forms.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-float`
- **Purpose:** Column definition fixture for floating-point numeric tests.
- **Important config:** `name=NUM,right,type=float,json=float`.
- **Dependencies:** Shared column-spec parser and float formatting/JSON conversion paths.
- **Integration role:** Used with `data-float` to exercise float sorting/rendering/JSON output behavior.
- **Risks / study notes:** Float handling often has edge-case precision/format differences.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-hidden`
- **Purpose:** Fixture for hidden-column behavior.
- **Important config:** `name=FOO,hidden`.
- **Dependencies:** Column visibility logic in `libsmartcols`.
- **Integration role:** Confirms hidden columns exist structurally but are omitted from visible output.
- **Risks / study notes:** Hidden-field handling can diverge between table output and JSON/export modes.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-id`
- **Purpose:** Column definition for ID-style numeric field.
- **Important config:** `name=ID,right,type=number,json=number`.
- **Dependencies:** Numeric parser/formatter plus JSON serializer.
- **Integration role:** Baseline integer column used by multiple table scenarios.
- **Risks / study notes:** Numeric coercion and width/alignment interactions can affect deterministic output.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-name`
- **Purpose:** Minimal string column definition.
- **Important config:** `name=NAME` only.
- **Dependencies:** Defaults in column parser (type/width/alignment inferred).
- **Integration role:** Control fixture for default behavior without extra flags.
- **Risks / study notes:** Useful for detecting regressions in default option resolution.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-noextremes`
- **Purpose:** Column definition toggling “no extremes” behavior.
- **Important config:** `name=NOEXTREME,noextremes`.
- **Dependencies:** Width/statistics logic that may ignore extreme values.
- **Integration role:** Validates trimming/outlier-avoidance behavior in size calculation.
- **Risks / study notes:** Exact semantics of `noextremes` are not shown here; verify in implementation/tests.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-number`
- **Purpose:** Generic numeric column fixture.
- **Important config:** `name=NUM,right,type=number,json=number`.
- **Dependencies:** Integer-like numeric typing and JSON conversion.
- **Integration role:** Paired with number datasets for sort/format/width behavior.
- **Risks / study notes:** Large values in datasets may expose width overflow assumptions.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-parent`
- **Purpose:** Parent reference column (likely for tree/relationship tests).
- **Important config:** `name=PARENT,right,type=number`.
- **Dependencies:** Numeric handling; potentially tree-building logic when combined with ID/tree columns.
- **Integration role:** Supports parent-child linkage test scenarios.
- **Risks / study notes:** No `json=` hint here; compare output-mode differences.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-strict`
- **Purpose:** Fixed-width strict column behavior fixture.
- **Important config:** `name=STRICT,strictwidth,right,width=20`.
- **Dependencies:** Width enforcement and truncation/padding logic.
- **Integration role:** Verifies strict enforcement of configured width.
- **Risks / study notes:** Edge behavior with long/multibyte/control chars should be checked elsewhere.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-string`
- **Purpose:** Basic string column definition.
- **Important config:** `name=STRINGS`.
- **Dependencies:** Default string rendering path.
- **Integration role:** Used with multiple string datasets as baseline text column.
- **Risks / study notes:** Pure default config helps isolate data-driven effects.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-tree`
- **Purpose:** Enables tree rendering mode for a column.
- **Important config:** `name=TREE,tree`.
- **Dependencies:** Tree visualization/layout logic.
- **Integration role:** Combined with ID/PARENT data to validate hierarchical output.
- **Risks / study notes:** Tree formatting is sensitive to missing/invalid parent links.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-trunc`
- **Purpose:** Truncation behavior fixture.
- **Important config:** `name=TRUNC,trunc`.
- **Dependencies:** Text clipping/truncation code paths.
- **Integration role:** Confirms truncated rendering under constrained widths.
- **Risks / study notes:** Truncation marker and boundary rules may vary by output mode.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-wrap`
- **Purpose:** Line wrapping behavior fixture.
- **Important config:** `name=WRAP,wrap`.
- **Dependencies:** Word/character wrapping logic.
- **Integration role:** Validates wrapped output instead of truncation.
- **Risks / study notes:** Wrap behavior can be locale/whitespace sensitive.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-wrapnl`
- **Purpose:** Wrap behavior that considers newline semantics.
- **Important config:** `name=WRAPNL,wrapnl`.
- **Dependencies:** Newline-aware wrapping/printing logic.
- **Integration role:** Used with data containing embedded newline markers.
- **Risks / study notes:** Must confirm whether `\x0A` is decoded before wrapping.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/col-wrapzero`
- **Purpose:** Wrap behavior for NUL-delimited/internal-zero content.
- **Important config:** `name=WRAPZERO,wrapzero`.
- **Dependencies:** Handling of NUL (`\0`) separators in display logic.
- **Integration role:** Paired with zero-containing string dataset.
- **Risks / study notes:** NUL handling is fragile in C-string pipelines; high regression risk.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-bool`
- **Purpose:** Boolean value dataset fixture.
- **Important symbols/content:** Includes `0/1`, `true/false`, uppercase variants, and a blank line separator.
- **Dependencies:** Boolean lexer/parser in test consumer.
- **Integration role:** Exercises normalization/acceptance of multiple boolean spellings.
- **Risks / study notes:** Blank line may represent empty value or case separator; interpretation is harness-dependent.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-float`
- **Purpose:** Floating-point/integer-mix numeric dataset.
- **Important symbols/content:** Values include integers and decimals (`100.5`, `99.9`, `8000.5`) plus large numbers.
- **Dependencies:** Float parsing, ordering, formatting.
- **Integration role:** Validates float column behavior from `col-float`.
- **Risks / study notes:** Potential precision/representation differences across code paths.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-id`
- **Purpose:** Sequential identifier dataset.
- **Important symbols/content:** `1` through `10`.
- **Dependencies:** Numeric ingestion; often used as stable row keys.
- **Integration role:** Anchor IDs for relational/tree tests with parent data.
- **Risks / study notes:** Deterministic, low-risk control input.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-number`
- **Purpose:** General integer dataset with varied magnitudes.
- **Important symbols/content:** Small and very large values (`678993321`).
- **Dependencies:** Numeric parse/format/sort and width estimation.
- **Integration role:** Stress-tests numeric column display and alignment.
- **Risks / study notes:** Large widths can affect table layout assumptions.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-number-tiny`
- **Purpose:** Small bounded integer dataset.
- **Important symbols/content:** `0..9`.
- **Dependencies:** Basic numeric path.
- **Integration role:** Simple control case; useful for predictable width/sort checks.
- **Risks / study notes:** Minimal edge coverage by itself.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-parent`
- **Purpose:** Parent ID mapping dataset for hierarchy tests.
- **Important symbols/content:** Parent references (`0,1,1,1,2,2,3,7,8,7`).
- **Dependencies:** Mapping logic that associates row IDs to parents.
- **Integration role:** Combined with ID/tree columns to build nontrivial hierarchy.
- **Risks / study notes:** Requires synchronized row ordering with ID dataset; mismatches can create invalid trees.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-string`
- **Purpose:** Baseline short-string dataset.
- **Important symbols/content:** Varying token lengths (`aaaa`, `gggggg`, etc.).
- **Dependencies:** String width calculation and rendering.
- **Integration role:** Common input for default/wrap/trunc/strict width cases.
- **Risks / study notes:** Good for visual alignment regression checks.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-string-empty`
- **Purpose:** String dataset containing an empty entry.
- **Important symbols/content:** One blank line between non-empty rows.
- **Dependencies:** Empty-field handling in parser and renderer.
- **Integration role:** Verifies empty cell behavior in formatting/output.
- **Risks / study notes:** Blank lines can be misread as record separators if parser is brittle.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-string-extreme`
- **Purpose:** Dataset tuned for “extreme” width/value tests.
- **Important symbols/content:** Mixed lengths, each ending with `X`, including one very long token.
- **Dependencies:** Width outlier handling (`noextremes`) and trunc/wrap behavior.
- **Integration role:** Drives tests around outlier impact on column sizing.
- **Risks / study notes:** Clarify whether trailing `X` is sentinel marker or plain content.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-string-long`
- **Purpose:** Long-string stress dataset.
- **Important symbols/content:** Multiple very long strings with varied lengths.
- **Dependencies:** Wrapping, truncation, strict width, and buffer safety paths.
- **Integration role:** Stress input for layout algorithms under long content.
- **Risks / study notes:** Useful for overflow/performance regression detection.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-string-nl`
- **Purpose:** Dataset with embedded newline escape markers.
- **Important symbols/content:** Literal `\x0A` sequences inside values (e.g., `cccc\x0ACCCC`).
- **Dependencies:** Escape decoding and newline-aware wrapping (`wrapnl`).
- **Integration role:** Tests multiline cell behavior.
- **Risks / study notes:** Need to confirm whether file stores literal backslash sequences or decoded bytes at runtime.

### `sources/base-system/util-linux/tests/ts/libsmartcols/files/data-string-zero`
- **Purpose:** Dataset with embedded NUL escape markers.
- **Important symbols/content:** Literal `\x00` sequences in strings.
- **Dependencies:** NUL-safe parsing/rendering (`wrapzero`) and internal splitting logic.
- **Integration role:** Exercises edge cases where zero bytes delimit subparts.
- **Risks / study notes:** Highest fragility area for C-based text handling; verify memory/string API assumptions.


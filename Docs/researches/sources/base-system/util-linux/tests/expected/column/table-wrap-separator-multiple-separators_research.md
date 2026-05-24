# Research: sources/base-system/util-linux/tests/expected/column/table-wrap-separator-multiple-separators

Source group: `group-009313-398188ee0287`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/column/ansiescape-scs`
- **Purpose / integration role:** Golden output for `column` handling of ANSI-colored fields when an SCS reset (`ESC ( B`) appears before SGR reset.
- **Important symbols/config:** Uses raw escape bytes (`\x1b[32m`, `\x1b(B`, `\x1b[m`) and a `|` separator to verify visible-width vs byte-width behavior.
- **Dependencies:** Terminal escape-sequence parser and display-width logic in `column`.
- **Risks / study notes:** Easy to regress if parser strips only SGR but not other control-sequence classes; compare against `ansiescape-sgr` to isolate SCS-specific handling.

### `sources/base-system/util-linux/tests/expected/column/ansiescape-sgr`
- **Purpose / integration role:** Baseline for SGR escape handling, including color attributes and OSC-8 hyperlinks, during column alignment.
- **Important symbols/config:** Contains literal escaped control text (`^[[...m`, `^[]8;;...`) and hyperlink terminators (`BEL` and `ST` forms), plus tab-delimited columns.
- **Dependencies:** Escape-aware tokenization, hyperlink/OSC filtering, and width accounting.
- **Risks / study notes:** Mixed escape families (SGR + OSC) are a high-risk edge case; malformed stripping causes column drift or leaked control bytes.

### `sources/base-system/util-linux/tests/expected/column/columnate`
- **Purpose / integration role:** Expected empty output for a `columnate` scenario (likely empty/no-render case).
- **Important symbols/config:** File intentionally blank.
- **Dependencies:** Test harness behavior for empty stdout snapshots.
- **Risks / study notes:** Whitespace-only differences can fail tests; confirm this is truly zero bytes vs newline.

### `sources/base-system/util-linux/tests/expected/column/columnate-fill-cols-250`
- **Purpose / integration role:** Verifies fill-by-columns mode when width is large enough to keep all items on one row.
- **Important symbols/config:** Tab-separated tokens with some empty fields preserved as double tabs.
- **Dependencies:** Column packing algorithm with explicit terminal width/column budget.
- **Risks / study notes:** Handling of empty cells is critical; accidental tab normalization changes expected layout.

### `sources/base-system/util-linux/tests/expected/column/columnate-fill-cols-50`
- **Purpose / integration role:** Tests fill-by-columns packing under narrower width, producing vertical distribution into two columns.
- **Important symbols/config:** Sequence order demonstrates column-major fill behavior.
- **Dependencies:** Width computation and balancing logic for column-first placement.
- **Risks / study notes:** Off-by-one width or padding rules will reorder rows or wrap unexpectedly.

### `sources/base-system/util-linux/tests/expected/column/columnate-fill-cols-80`
- **Purpose / integration role:** Mid-width variant for fill-by-columns mode; validates 3-column packing.
- **Important symbols/config:** Preserves internal empty entries (double tab between fields).
- **Dependencies:** Same packing engine as other `fill-cols-*` fixtures.
- **Risks / study notes:** Good comparator between `50` and `250` for threshold transitions.

### `sources/base-system/util-linux/tests/expected/column/columnate-fill-rows-250`
- **Purpose / integration role:** Fill-by-rows mode at wide width where all entries fit in a single output line.
- **Important symbols/config:** Same token set as fill-cols tests but row-fill semantics.
- **Dependencies:** Row-major assignment routine.
- **Risks / study notes:** Useful to distinguish row-major vs column-major behavior when widths are not constraining.

### `sources/base-system/util-linux/tests/expected/column/columnate-fill-rows-50`
- **Purpose / integration role:** Row-fill behavior under narrow width; outputs multiple lines with two fields per row.
- **Important symbols/config:** Token progression reflects row-major sequencing.
- **Dependencies:** Width-limited row chunking.
- **Risks / study notes:** Regressions often show as transposed order relative to `fill-cols-50`.

### `sources/base-system/util-linux/tests/expected/column/columnate-fill-rows-80`
- **Purpose / integration role:** Mid-width row-fill case resulting in 3 fields per row.
- **Important symbols/config:** Includes empty-cell spacing via repeated tabs.
- **Dependencies:** Row-major fill plus cell padding.
- **Risks / study notes:** Cross-check with `fill-cols-80` highlights algorithmic mode switch correctness.

### `sources/base-system/util-linux/tests/expected/column/invalid-multibyte`
- **Purpose / integration role:** Ensures invalid multibyte input bytes are preserved/handled predictably instead of crashing.
- **Important symbols/config:** Contains raw invalid byte escape representation (`\x94~`).
- **Dependencies:** Locale/charset handling path in width and parsing code.
- **Risks / study notes:** Behavior may vary by locale settings; test stability depends on deterministic invalid-byte policy.

### `sources/base-system/util-linux/tests/expected/column/multi-file`
- **Purpose / integration role:** Validates concatenation/formatting across multiple input files with consistent tabular output.
- **Important symbols/config:** Repeated `0 1 2 3 4 5` triplets aligned into three columns over many lines.
- **Dependencies:** Multi-stream input ingestion plus unified formatting pass.
- **Risks / study notes:** File boundary handling can insert/drop separators; this fixture guards against that.

### `sources/base-system/util-linux/tests/expected/column/separator_table`
- **Purpose / integration role:** Tests table rendering when one field/column is omitted by separator logic.
- **Important symbols/config:** Output skips value `2`, showing `0 1    3 4 5`.
- **Dependencies:** Input-separator parsing and empty-field policy.
- **Risks / study notes:** Ambiguity between “empty field” vs “missing field” can alter spacing and column count.

### `sources/base-system/util-linux/tests/expected/column/table`
- **Purpose / integration role:** Empty expected output for a base `table` scenario.
- **Important symbols/config:** Blank file.
- **Dependencies:** Table mode no-output path and harness diffing.
- **Risks / study notes:** Same zero-bytes vs newline caveat as other empty fixtures.

### `sources/base-system/util-linux/tests/expected/column/table-default`
- **Purpose / integration role:** Canonical default table alignment sample for variable-width text cells.
- **Important symbols/config:** Space-padded columns (`AAA/BBBB/...`) showing inferred widths.
- **Dependencies:** Core table width inference and left alignment defaults.
- **Risks / study notes:** Baseline fixture; any global padding rule change will cascade into many tests.

### `sources/base-system/util-linux/tests/expected/column/table-empty-column`
- **Purpose / integration role:** Checks preservation of empty middle fields.
- **Important symbols/config:** Literal `:a:b` indicates leading empty column in separator-based input.
- **Dependencies:** Separator tokenizer with empty-token retention.
- **Risks / study notes:** Common bug is collapsing consecutive separators and losing empties.

### `sources/base-system/util-linux/tests/expected/column/table-empty-column-at-eol`
- **Purpose / integration role:** Validates trailing empty field handling.
- **Important symbols/config:** Single `|` output represents one separator with both sides empty or one trailing empty.
- **Dependencies:** End-of-line token finalization.
- **Risks / study notes:** Trimming logic can accidentally drop trailing empties.

### `sources/base-system/util-linux/tests/expected/column/table-empty-column-at-eol2`
- **Purpose / integration role:** Similar to prior but with two separators, asserting two trailing empties are preserved.
- **Important symbols/config:** Output `||`.
- **Dependencies:** Repeated separator parsing without collapse.
- **Risks / study notes:** Guards against normalization that compresses adjacent delimiters.

### `sources/base-system/util-linux/tests/expected/column/table-empty-lines`
- **Purpose / integration role:** Verifies table mode retains blank lines while aligning nonblank rows.
- **Important symbols/config:** Visible blank padded lines before/mid data block.
- **Dependencies:** Line-preservation policy in formatter.
- **Risks / study notes:** Stripping empty lines is a frequent cleanup optimization that would break this contract.

### `sources/base-system/util-linux/tests/expected/column/table-header-as-columns`
- **Purpose / integration role:** Tests header interpretation where header row is treated as data columns, including multi-word city splitting.
- **Important symbols/config:** `CITY` appears as two cells for `New`/`York` and `Los`/`Angeles`.
- **Dependencies:** Header parsing and delimiter policy (likely whitespace-separated).
- **Risks / study notes:** Demonstrates ambiguity of space-delimited input for multi-word fields.

### `sources/base-system/util-linux/tests/expected/column/table-header-as-columns-csv`
- **Purpose / integration role:** CSV variant preserving multi-word city fields as single cell.
- **Important symbols/config:** `New York` and `Los Angeles` stay intact under CSV parsing.
- **Dependencies:** CSV-aware tokenizer distinct from whitespace mode.
- **Risks / study notes:** Confirms delimiter configuration impacts semantic field boundaries.

### `sources/base-system/util-linux/tests/expected/column/table-header-as-columns-empty`
- **Purpose / integration role:** Ensures missing header/value positions are represented, not silently dropped.
- **Important symbols/config:** Header has `COL1   COL3` gap; data still has three values.
- **Dependencies:** Header-to-column mapping with sparse entries.
- **Risks / study notes:** Misalignment risk when header cardinality differs from data cardinality.

### `sources/base-system/util-linux/tests/expected/column/table-header-as-columns-json`
- **Purpose / integration role:** Validates structured JSON emission when header names become object keys.
- **Important symbols/config:** Top-level `"table"` array with lowercase keys (`name`, `age`, `city`).
- **Dependencies:** JSON serializer + header normalization path.
- **Risks / study notes:** Key casing and ordering are compatibility-sensitive for downstream parsers.

### `sources/base-system/util-linux/tests/expected/column/table-headers`
- **Purpose / integration role:** Full-width mountinfo table with explicit headers; baseline for rich multi-column rendering.
- **Important symbols/config:** Headers like `MAJMIN`, `TARGET`, `VFS-OPTS`, long `FS-OPTS` values.
- **Dependencies:** Large-table alignment, wide-cell handling, and stable spacing.
- **Risks / study notes:** Sensitive to sample-data drift; long options strings stress truncation/wrapping modes in sibling tests.

### `sources/base-system/util-linux/tests/expected/column/table-hide`
- **Purpose / integration role:** Verifies column-hiding behavior (subset of columns from mountinfo data).
- **Important symbols/config:** Omits `MAJMIN`/`PROP`-style columns seen in `table-headers`.
- **Dependencies:** Selective column projection before formatting.
- **Risks / study notes:** Column index/name mapping errors can hide wrong fields.

### `sources/base-system/util-linux/tests/expected/column/table-input-separator`
- **Purpose / integration role:** Tests explicit input separator parsing with empty fields retained.
- **Important symbols/config:** Rows show blank first/middle cells but fixed output widths.
- **Dependencies:** Tokenizer for custom input delimiter plus table alignment.
- **Risks / study notes:** Equivalent expected output to `table-input-separator-space` helps detect parser-mode parity.

### `sources/base-system/util-linux/tests/expected/column/table-input-separator-space`
- **Purpose / integration role:** Space-separated input variant mirroring `table-input-separator`.
- **Important symbols/config:** Same rendered matrix, including preserved blanks.
- **Dependencies:** Space-delimiter parser and empty-field semantics.
- **Risks / study notes:** Useful for regression checks when delimiter grammar is refactored.

### `sources/base-system/util-linux/tests/expected/column/table-json`
- **Purpose / integration role:** Pretty-printed JSON export of mount table with named fields.
- **Important symbols/config:** Top-level `"mountinfo"` array; objects include `target/source/type/vfs-opts`.
- **Dependencies:** Table-to-JSON mapping, escaping, indentation logic.
- **Risks / study notes:** Ordering of fields and objects must stay deterministic for golden tests.

### `sources/base-system/util-linux/tests/expected/column/table-json-compact`
- **Purpose / integration role:** Compact JSON mode equivalent data to `table-json` but minimized whitespace.
- **Important symbols/config:** Single-line object entries and tight array formatting.
- **Dependencies:** Alternate serializer formatting mode.
- **Risks / study notes:** Confirms semantic parity across pretty/compact emitters.

### `sources/base-system/util-linux/tests/expected/column/table-json-lines`
- **Purpose / integration role:** NDJSON/JSON-lines style output: one object per line.
- **Important symbols/config:** No enclosing array; each line is standalone JSON object.
- **Dependencies:** Streaming JSON emitter for line-oriented pipelines.
- **Risks / study notes:** Downstream tools rely on strict one-record-per-line framing.

### `sources/base-system/util-linux/tests/expected/column/table-limit`
- **Purpose / integration role:** Tests width limiting where long records collapse into dense single-line fields rather than pretty columns.
- **Important symbols/config:** Header shows many columns, subsequent rows are compacted with long contiguous fields.
- **Dependencies:** Limit/overflow mode logic and fallback layout policy.
- **Risks / study notes:** Hard to read but high-value for ensuring no data loss under strict width limits.

### `sources/base-system/util-linux/tests/expected/column/table-long`
- **Purpose / integration role:** Wide-format detailed table with many mount columns kept separately.
- **Important symbols/config:** Includes `ID`, `PARENT`, `MAJ:MIN`, root/target/options split across stable columns.
- **Dependencies:** Multi-column width allocator with large datasets.
- **Risks / study notes:** Serves as source-of-truth for “fully expanded” layout used by other transformed fixtures.

### `sources/base-system/util-linux/tests/expected/column/table-min-width`
- **Purpose / integration role:** Validates minimum column width enforcement with custom `|` output separator.
- **Important symbols/config:** Header `X|YY|Z`, rows pad `b` to `b `.
- **Dependencies:** Min-width constraint application after measuring content.
- **Risks / study notes:** Off-by-one padding issues are common in separator-delimited outputs.

### `sources/base-system/util-linux/tests/expected/column/table-neg-1`
- **Purpose / integration role:** Negative-index/range selection case for table columns.
- **Important symbols/config:** Output order `A|B|C|D` with large fixed-width pads indicates selective projection by positional rule.
- **Dependencies:** Column-selection parser supporting negative semantics.
- **Risks / study notes:** Interpretation of negative indexes is fragile and often differs by implementation.

### `sources/base-system/util-linux/tests/expected/column/table-neg-1-2`
- **Purpose / integration role:** Another negative-selection variant altering order/placement (`C` shifted).
- **Important symbols/config:** `A|B|C|D` rendered with `C` right-aligned to different slot.
- **Dependencies:** Same selection parser plus alignment engine.
- **Risks / study notes:** Good pair with `table-neg-1` to capture boundary behavior.

### `sources/base-system/util-linux/tests/expected/column/table-neg-2`
- **Purpose / integration role:** Third negative-selection fixture with different tail handling (`D` non-padded left of edge).
- **Important symbols/config:** `A|B|C|D` but spacing differs from previous two.
- **Dependencies:** Negative range resolution + output separator handling.
- **Risks / study notes:** Micro-spacing differences imply separate code paths; regression-prone.

### `sources/base-system/util-linux/tests/expected/column/table-noempty-lines`
- **Purpose / integration role:** Confirms option/path that drops empty lines before formatting.
- **Important symbols/config:** Same data style as `table-empty-lines` but blanks removed.
- **Dependencies:** Pre-filter stage for empty-line suppression.
- **Risks / study notes:** Pairwise comparison with `table-empty-lines` validates mode toggle correctness.

### `sources/base-system/util-linux/tests/expected/column/table-noheaders`
- **Purpose / integration role:** Table rendering without header row.
- **Important symbols/config:** Data rows identical alignment profile to `table-default`.
- **Dependencies:** Header-detection/disable configuration.
- **Risks / study notes:** Guards against accidental header auto-inference.

### `sources/base-system/util-linux/tests/expected/column/table-order`
- **Purpose / integration role:** Verifies explicit output column ordering (`TARGET SOURCE TYPE VFS-OPTS`).
- **Important symbols/config:** Reordered subset from mountinfo baseline.
- **Dependencies:** Column reorder by name/index before rendering.
- **Risks / study notes:** Name resolution must be stable across header aliases/casing.

### `sources/base-system/util-linux/tests/expected/column/table-output-separator`
- **Purpose / integration role:** Ensures custom output separator (`|`) is used while preserving alignment widths.
- **Important symbols/config:** Pipe-separated fields with padded interior cells.
- **Dependencies:** Separator injection layer independent of width computation.
- **Risks / study notes:** Common bug is trimming spaces around custom separators.

### `sources/base-system/util-linux/tests/expected/column/table-range`
- **Purpose / integration role:** Column range selection fixture (likely explicit range expression).
- **Important symbols/config:** Produces `A|B|C|D` with a distinct spacing profile vs `table-neg-*`.
- **Dependencies:** Range parser and selected-column renderer.
- **Risks / study notes:** Helps distinguish range semantics from negative-index semantics.

### `sources/base-system/util-linux/tests/expected/column/table-right`
- **Purpose / integration role:** Right-alignment behavior for selected columns in mountinfo table.
- **Important symbols/config:** Numeric/text columns shifted right in fixed-width regions.
- **Dependencies:** Per-column alignment flags in formatter.
- **Risks / study notes:** Wide strings and mixed numeric/text alignment are prone to drift when width rules change.

### `sources/base-system/util-linux/tests/expected/column/table-strictwidth`
- **Purpose / integration role:** Tests strict width policy where column widths remain fixed/padded regardless of short content.
- **Important symbols/config:** `X|YY   |Z` and `b    ` demonstrate enforced width.
- **Dependencies:** Strict-width mode distinct from minimum-width mode.
- **Risks / study notes:** Compare directly with `table-min-width` for mode distinction.

### `sources/base-system/util-linux/tests/expected/column/table-tree`
- **Purpose / integration role:** Validates hierarchical/tree rendering of mount targets.
- **Important symbols/config:** Tree glyphs with ASCII-style branches (`|-`, `` `-``) and indented targets.
- **Dependencies:** Parent-child relationship reconstruction from mount IDs + tree printer.
- **Risks / study notes:** Ordering stability is essential; tree output can be nondeterministic if sort keys change.

### `sources/base-system/util-linux/tests/expected/column/table-trunc-wanted`
- **Purpose / integration role:** Minimal expected fixture for targeted truncation behavior.
- **Important symbols/config:** Header `X|Y`; value `12345` fits first column while second remains `bbb`.
- **Dependencies:** Truncation decision logic with separator output.
- **Risks / study notes:** Acts as human-readable oracle for truncation policy correctness.

### `sources/base-system/util-linux/tests/expected/column/table-truncate`
- **Purpose / integration role:** Full-table truncation mode on long mountinfo values.
- **Important symbols/config:** Many fields clipped (`rw,nosui`, `rw,size`, `rw,xatt`).
- **Dependencies:** Per-column max width and truncation strategy.
- **Risks / study notes:** Must truncate deterministically without breaking alignment or UTF-8 boundaries.

### `sources/base-system/util-linux/tests/expected/column/table-use-spaces`
- **Purpose / integration role:** Confirms output formatted with spaces (not tabs) for separator/padding.
- **Important symbols/config:** Same logical columns as `table-order` style, spacing-only representation.
- **Dependencies:** Whitespace emission mode.
- **Risks / study notes:** Tests are fragile to editor/tab normalization; useful for enforcing plain-space output contracts.

### `sources/base-system/util-linux/tests/expected/column/table-wrap`
- **Purpose / integration role:** Verifies wrapping of overlong cell values into continuation lines.
- **Important symbols/config:** Long `FS-OPTS` values split across subsequent indented lines.
- **Dependencies:** Word/character wrap engine with continuation alignment.
- **Risks / study notes:** Key edge cases are wrap breakpoints and preserving non-wrapped neighboring columns.

### `sources/base-system/util-linux/tests/expected/column/table-wrap-separator-all-columns`
- **Purpose / integration role:** Wrap behavior when separators apply and wrapping can affect all columns.
- **Important symbols/config:** Multi-line middle record (`a`, then `b`/`c` split).
- **Dependencies:** Wrap + separator-aware renderer.
- **Risks / study notes:** Ensures continuation lines keep correct column anchoring.

### `sources/base-system/util-linux/tests/expected/column/table-wrap-separator-basic`
- **Purpose / integration role:** Baseline wrapped-separator scenario (same visual result as `all-columns` here).
- **Important symbols/config:** Simple 3-column grid with one wrapped field.
- **Dependencies:** Core wrapped table path.
- **Risks / study notes:** Duplicate-looking fixture still useful if invoked with different runtime flags.

### `sources/base-system/util-linux/tests/expected/column/table-wrap-separator-multichar`
- **Purpose / integration role:** Tests wrapping of multi-word descriptions in two-column table.
- **Important symbols/config:** `Name`/`Description` where description wraps across several lines.
- **Dependencies:** Multi-character token wrapping with indentation under same row key.
- **Risks / study notes:** Checks that wrapped continuations do not repeat/shift the first column value.

### `sources/base-system/util-linux/tests/expected/column/table-wrap-separator-multiple-separators`
- **Purpose / integration role:** Validates wrapping when a cell contains multiple separator-induced sublines (`b1/b2/b3`).
- **Important symbols/config:** First and third columns stay fixed while second column expands vertically.
- **Dependencies:** Multi-value cell expansion plus row-height reconciliation.
- **Risks / study notes:** Row synchronization bugs can misalign `C` values against continuation lines.

### `sources/base-system/util-linux/tests/expected/column/table-wrap-separator-without-wrap`
- **Purpose / integration role:** Confirms separator parsing without applying wrap; composite field remains inline (`b|c`).
- **Important symbols/config:** Same data family as wrap tests but no continuation lines.
- **Dependencies:** Conditional wrap toggle and separator escape/interpretation.
- **Risks / study notes:** Prevents accidental wrap activation in non-wrap mode; good control fixture against `table-wrap-separator-basic`.


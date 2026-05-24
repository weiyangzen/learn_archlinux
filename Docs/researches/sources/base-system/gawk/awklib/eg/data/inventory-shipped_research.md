# Research: sources/base-system/gawk/awklib/eg/data/inventory-shipped

Source group: `group-002114-8e7308aa2634`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/gawk/awklib/eg/data/class_data1`
- **Purpose**: Sample class-grade dataset for AWK library examples; likely used to demonstrate aggregate/stat functions.
- **Important symbols/config**:
  - Field 1: course key (`Biology_101`, etc.).
  - Literal tokens `sum average data:` appear as operation labels/instructions in-band.
  - Trailing numeric fields are floating-point values to process.
- **Dependencies**: Consumers must parse mixed text+numeric records and treat only final fields as data.
- **Integration role**: Baseline input for scripts that compute summary metrics without sort-specific directives.
- **Risks**:
  - In-band command words can be misread as data if field selection is naive.
  - Underscore course names may need explicit splitting rules if script expects separate name/number fields.
- **Study notes**: Compare with `class_data2` to see how extra directives change behavior while numeric payload stays identical.

### FILE: `sources/base-system/gawk/awklib/eg/data/class_data2`
- **Purpose**: Variant of class dataset that adds sorting directives for example scripts.
- **Important symbols/config**:
  - Includes `sum average sort rsort data:` tokens, indicating both ascending and reverse sort operations.
  - Same course IDs and numeric values as `class_data1`.
- **Dependencies**: Likely paired with AWK code that interprets directive keywords dynamically.
- **Integration role**: Extended test vector to exercise command-driven pipelines (aggregate + sort + reverse sort).
- **Risks**:
  - Directive ordering may matter if parser is positional.
  - Ambiguity between literal labels and executable command names in scripts.
- **Study notes**: Useful A/B input against `class_data1` to validate optional operation handling.

### FILE: `sources/base-system/gawk/awklib/eg/data/guide-mellow.po`
- **Purpose**: Completed gettext translation catalog for a “mellow” tone variant.
- **Important symbols/config**:
  - PO references: `guide.awk:4`, `guide.awk:5`.
  - `msgid` keys: `"Don't Panic"`, `"The Answer Is"`.
  - `msgstr` provides localized/stylized replacements.
- **Dependencies**: Requires AWK i18n flow (likely `gettext` support) and matching `msgid` strings in `guide.awk`.
- **Integration role**: Demonstrates non-empty translation file behavior at runtime.
- **Risks**:
  - Exact string matching is required; any source-text drift breaks lookup.
  - Tone-specific phrasing may be intentional but could be mistaken for informal test noise.
- **Study notes**: Compare against `guide.po` to understand untranslated template vs active translation.

### FILE: `sources/base-system/gawk/awklib/eg/data/guide.po`
- **Purpose**: PO template-style file with untranslated entries.
- **Important symbols/config**:
  - Same source refs and `msgid` entries as `guide-mellow.po`.
  - Empty `msgstr ""` indicates pending translation.
- **Dependencies**: Same gettext path; serves as source for translators or fallback behavior tests.
- **Integration role**: Control case for “no translation available” scenarios.
- **Risks**:
  - If loaded as active catalog, output may default to `msgid` (or empty depending on implementation assumptions).
- **Study notes**: Good fixture for validating fallback and extraction workflows.

### FILE: `sources/base-system/gawk/awklib/eg/data/inventory-shipped`
- **Purpose**: Monthly shipment-like tabular dataset, likely for reporting/statistics AWK examples.
- **Important symbols/config**:
  - Column 1: month abbreviation.
  - Columns 2–5: integer metrics (no headers in file).
  - Blank line splits two periods/batches (12-month block + 4-month continuation).
- **Dependencies**: Scripts must infer schema by position and handle blank-line record separators.
- **Integration role**: Realistic multi-column numeric input for grouping, totals, trends, or period comparisons.
- **Risks**:
  - No explicit header row; semantic meaning of columns must come from script/docs.
  - Duplicate month names across separated blocks can confuse yearless time-series logic.
- **Study notes**: Check AWK examples for `NF`, blank-line handling (`RS`/`FS` assumptions), and per-block aggregation.

### FILE: `sources/base-system/gawk/awklib/eg/data/mail-list`
- **Purpose**: Contact list fixture for text-processing examples (selection/filtering/formatting).
- **Important symbols/config**:
  - Fields: name, phone, email, one-letter category (`F`, `A`, `R`).
  - Fixed whitespace separation; names may include hyphens (`Jean-Paul`).
- **Dependencies**: Consumers rely on whitespace field splitting and likely category-based filtering.
- **Integration role**: Demonstrates AWK handling of mixed string formats (phones/emails/tags).
- **Risks**:
  - Emails contain punctuation and varying domains; regex patterns must be robust.
  - Category semantics are undocumented in-file; scripts must define mapping externally.
- **Study notes**: Good dataset for exercises in field extraction, pattern matching, and grouped counts by final tag.


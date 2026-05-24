## CHUNK: `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (bytes 524288–786432)

**Purpose**
- This chunk is a data table for derived Unicode normalization mappings, primarily `NFKC_CF` (NFKC casefold-style compatibility mapping), then the beginning of `NFKC_SCF` (NFKC Simple Casefold).
- It encodes how code points are reduced to canonical comparison forms for loose matching, identifiers, and normalization pipelines.

**Important symbols/configuration in this chunk**
- Record format: `CODEPOINT_OR_RANGE ; PROPERTY ; MAPPING # category name`.
- `NFKC_CF` dominates most of this chunk:
  - Arabic presentation forms and ligatures map to base Arabic sequences.
  - Vertical/small/fullwidth/halfwidth compatibility forms map to standard ASCII/CJK equivalents.
  - Mathematical alphanumeric symbols map to plain Latin/Greek letters/digits.
  - Many enclosed/squared/circled forms map to plain text sequences.
  - CJK compatibility ideographs map to unified ideographs.
  - Default-ignorable/control-like entries often map to empty (e.g., soft hyphen, tags, reserved-format ranges).
- Section switch appears near the end:
  - `# Derived Property: NFKC_Simple_Casefold (NFKC_SCF)`.
  - Includes explicit construction note: iterative NFKC + simple casefold + removal of default ignorables, with warning to apply NFC on resulting strings.
  - Starts with uppercase-to-lowercase mappings (Latin, Greek, Cyrillic, etc.) plus compatibility decompositions.

**Dependencies**
- Depends on Unicode Character Database semantics and derived-property generation rules.
- Tied to Unicode normalization/casefold definitions referenced in the file comments (TR44/UCD process assumptions).
- Downstream tooling must parse ranges, empty mappings, multi-code-point expansions, and property section boundaries.

**Integration role**
- Serves as authoritative input data for Qt’s Unicode tables/code generation under `qtbase/util/unicode`.
- Feeds runtime behavior for case-insensitive/compatibility-insensitive comparisons, identifier normalization, search-like matching, and text canonicalization logic.

**Risks**
- Over-normalization risk: stylistic distinctions (fullwidth, math alphabets, enclosed forms) collapse, which can be undesirable for rendering-preserving workflows.
- Security/spoofing complexity: compatibility folding reduces variance but can also create many-to-one collisions.
- Data-version sensitivity: any Unicode version bump can change mappings and behavior across the stack.
- String-level correctness risk if consumers ignore the note about post-mapping NFC and iterative stabilization.

**Study notes**
- Treat `NFKC_CF` and `NFKC_SCF` as different but related transforms; do not substitute one for the other without checking call-site intent.
- Pay attention to empty mappings and multi-code-point outputs; both are common here and materially affect token length/indexing.
- This chunk is mid-file and partial: it captures large compatibility blocks plus the start of `NFKC_SCF`, not the full property table.

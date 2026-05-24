## `sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt` (chunk `ee400824d4ac-00001-of-00004`)

**Purpose**
- Canonical data table for Unicode IDNA preprocessing per **UTS #46** (header says Unicode **17.0.0**, dated **2025-07-25**).
- Defines per-code-point/range handling for domain-name preprocessing: what is accepted, rejected, ignored, or remapped before IDNA validation/ASCII conversion.

**Important symbols / configuration in this chunk**
- Record shape: `codepoint_or_range ; status ; mapping ; optional_flag # unicode_age name`.
- Core statuses seen: `valid`, `mapped`, `deviation`, `disallowed`, `ignored`.
- `mapped` often performs case-folding/compatibility decomposition (many uppercase→lowercase mappings, multi-code-point expansions like ligatures/fractions/symbols).
- `deviation` entries exist (e.g., final sigma / sharp s patterns), which are operationally important for UTS #46 behavior modes.
- Informative flags appear in a fourth field (`NV8`, `XV8`) on some `valid` entries, indicating IDNA2008 compatibility metadata.
- Chunk coverage is broad: starts at `U+0000` and reaches `U+2E1B`, spanning Latin, Greek, Cyrillic, Armenian, Semitic/Indic scripts, symbols, arrows/math blocks, etc.

**Dependencies**
- Normatively tied to Unicode TR46/UTS #46 data semantics and Unicode versioning.
- Functionally depends on a consumer/parser that understands:
  - hex code points and ranges,
  - semicolon-delimited fields,
  - optional mapping sequences (1..N code points),
  - comments/Unicode version annotations.

**Integration role (in repo context)**
- Located under `qtbase/util/unicode/data`, so this appears to be an input data source for Qt Unicode/IDNA preprocessing tables (likely build-time generated artifacts or runtime lookup tables).
- Acts as policy data, not algorithm code: correctness depends on faithful ingestion by generation/parsing tooling elsewhere in the tree.

**Risks / failure modes**
- Parser bugs around ranges, empty mapping field, or optional `NV8/XV8` field can silently corrupt behavior.
- Incorrect handling of `ignored` and multi-code-point `mapped` entries can cause label normalization mismatches.
- Mishandled `deviation` status can produce transitional/non-transitional inconsistencies.
- Unicode version drift (table vs consuming code assumptions) can create acceptance/rejection regressions across releases.

**Study notes**
- This file is authoritative and large; auditing should focus on **status semantics** and **consumer conformance**, not manual per-line correctness.
- For later chunks, track whether statuses like `disallowed_STD3_*` appear and how they are represented, since they impact strict STD3 behavior.
- Useful verification strategy: diff generated internal tables against this source version and run IDNA conformance tests for representative edge cases (deviation, ignored, multi-char mappings).

# Research: sources/base-system/hwdata/iab.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/hwdata/iab.txt`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/hwdata/iab.txt/chunk-756428e63994-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/hwdata/iab.txt/chunk-756428e63994-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/hwdata/iab.txt/chunk-756428e63994-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/hwdata/iab.txt/chunk-756428e63994-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/hwdata/iab.txt/chunk-756428e63994-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/hwdata/iab.txt/chunk-756428e63994-00006-of-00007_research.md` |
| 7 | 1572864-1778411 | `Docs/researches/chunks/sources/base-system/hwdata/iab.txt/chunk-756428e63994-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-756428e63994-00001-of-00007`

## `sources/base-system/hwdata/iab.txt` (chunk 1/7)

**Purpose**
- Static registry-style data mapping IAB allocations to organizations and postal addresses.
- Used as lookup input (not executable logic) for MAC/vendor attribution workflows.

**Important symbols / format cues**
- File header defines 3 logical columns: `OUI`, `IAB Range`, `Organization/Address`.
- Record pattern in this chunk:
  - `XX-XX-XX (hex)` line (OUI block owner)
  - `YYYYYY-YYYYYY (base 16)` line (allocated subrange)
  - Organization line + optional multi-line address
- Dominant OUIs in this chunk: `00-50-C2` and `40-D8-55`.
- Includes special org label `Private` for some ranges.

**Dependencies / consumers**
- Depends on parsers that can read fixed-width, line-oriented plain text with blank-line-separated records.
- Likely consumed by hardware-data/vendor-resolution tooling in the distro stack (MAC-to-vendor enrichment).

**Integration role**
- Acts as a canonical data source inside `hwdata` for IAB-level vendor mapping.
- Complements other identifier registries (e.g., OUI/vendor tables) by covering sub-allocations.

**Risks and data quality concerns (observed in chunk)**
- Inconsistent formatting/casing/spelling across entries (e.g., punctuation, country names, uppercase patterns).
- Duplicate organizations across many ranges and OUIs; consumers must not assume uniqueness by name.
- Encoding anomalies appear (e.g., mojibake in some names/addresses), implying charset/history issues.
- Some addresses are incomplete/minimal (including blank locality lines), so strict validators may fail.
- Chunk ends mid-record (`Argon ST`), so parsers must tolerate partial input at chunk boundaries in research context.

**Study notes**
- Treat this as append-only reference data; correctness depends on source updates, not code changes.
- For robust parsing, use a state machine keyed by `(hex)` / `(base 16)` markers instead of column offsets alone.
- Normalize organization strings and whitespace before dedup/reporting.
- Keep raw values for provenance; apply normalized fields only in derived indexes.

### Chunk 2: `chunk-756428e63994-00002-of-00007`

## Chunk Notes: `iab.txt` (chunk-756428e63994-00002-of-00007)

**File:** [sources/base-system/hwdata/iab.txt](/home/sansha/Github/learn_archlinux/sources/base-system/hwdata/iab.txt)

- **Purpose**
  - This chunk is part of the IEEE IAB vendor-assignment table shipped as plain text in `hwdata`.
  - It maps MAC-prefix space to organizations, mainly via repeated `00-50-C2` and `40-D8-55` base prefixes plus 12-bit range blocks.

- **Important symbols / format**
  - `XX-XX-XX (hex)`: base OUI/IAB prefix.
  - `NNNNNN-NNNNNN (base 16)`: assigned extension range under that base prefix.
  - Following lines: organization name and postal address (variable number of lines).
  - Special vendor label `Private` appears for reserved/non-public assignments.
  - Repeated organizations across multiple ranges are common (e.g., `Saia-Burgess Controls AG`, `GD Mission Systems`, `Grupo Epelsa S.L.`).

- **Dependencies**
  - Data-only artifact; no executable logic in this file.
  - Downstream dependency is any MAC-vendor lookup parser that consumes `hwdata` IAB/OUI tables.
  - Correctness depends on parser tolerance for variable-width records, free-form addresses, and encoding quirks.

- **Integration role**
  - Serves as a canonical vendor mapping source within the repository’s `base-system/hwdata` inputs.
  - Supports network/device identification workflows where MAC prefixes need manufacturer attribution.

- **Risks / quality concerns in this chunk**
  - Inconsistent formatting and spelling (country/state strings, capitalization, punctuation).
  - Encoding artifacts/entities appear (`&amp;`, `&#39;`, stray backtick in one address).
  - Duplicate/similar vendor names can complicate normalization and deduping.
  - Some country/address lines look mismatched or surprising (`US` on non-US address blocks).
  - Chunk ends mid-record (`Computerwise, I`), confirming partial-view boundaries must not be treated as file corruption by parsers.

- **Study notes**
  - Treat record boundaries structurally (prefix line + range line) rather than by blank-line count.
  - Normalize vendor names and addresses cautiously; preserve raw text for traceability.
  - If building tooling, add validation for:
    - range syntax and hex width,
    - unexpected truncation at chunk/file boundaries,
    - duplicate range collisions under same base prefix,
    - non-ASCII/HTML-entity cleanup policy.

### Chunk 3: `chunk-756428e63994-00003-of-00007`

### `sources/base-system/hwdata/iab.txt` (chunk `chunk-756428e63994-00003-of-00007`)

- **Purpose**
  - This chunk is a mid-file slice of the IEEE IAB vendor registry mirrored in `hwdata`.
  - It maps small MAC-address allocation blocks to organizations, mainly for vendor identification from device MACs.

- **Important symbols / data patterns**
  - Repeating root prefixes like `00-50-C2` and `40-D8-55` (shown as `(hex)`).
  - Per-entry allocation range in `(base 16)` form, e.g. `9A6000-9A6FFF`; these are 4K-address blocks (`...000-...FFF`).
  - Organization name line followed by multiline postal address metadata (city/state/postal/country).
  - Special owner value `Private` appears for non-public assignments.
  - Same organization may appear multiple times with different ranges and sometimes different roots.

- **Dependencies**
  - This is raw reference data; downstream parsers depend on fixed textual markers: `(hex)` and `(base 16)`.
  - Any consumer must handle multiline free-form addresses and non-uniform capitalization/punctuation.
  - Character decoding matters (examples of mojibake/diacritics appear in this chunk).

- **Integration role**
  - Serves as authoritative lookup input for MAC-vendor resolution pipelines in Linux data stacks built from `hwdata`.
  - Likely transformed into faster lookup tables/databases by packaging or build tooling outside this file.

- **Risks / quality concerns**
  - Data hygiene issues: typos, inconsistent country/state formatting, legacy country codes, and mixed encoding.
  - Duplicate/near-duplicate org names (case/spelling variants) can break naïve dedup logic.
  - Presence of multiple roots (`00-50-C2`, `40-D8-55`) means parsers must not assume a single OUI base.
  - Partial-chunk context: first/last record boundaries may be truncated in this view.

- **Study notes**
  - Parse by detecting `(hex)` header lines as record starts, then bind the subsequent `(base 16)` range and trailing address lines until next `(hex)`.
  - Normalize organization names and addresses only in derived artifacts, not by mutating source text.
  - Keep source as append-only reference; apply validation checks in ingestion (range format, root-prefix format, encoding sanity).

### Chunk 4: `chunk-756428e63994-00004-of-00007`

### `sources/base-system/hwdata/iab.txt` (chunk `00004/00007`, bytes `786432-1048576`)

**Purpose**
- This chunk is a middle slice of `iab.txt`, a static vendor-assignment database for MAC address attribution.
- It lists many IAB allocations tied to `00-50-C2` and maps each allocated range to an organization name plus postal address/country.

**Important symbols / structure**
- Repeating record pattern:
  - `00-50-C2 (hex)` line: common parent block indicator.
  - `XXXXXX-XXXXXX (base 16)` line: allocated subrange (often 4K-sized windows like `E37000-E37FFF`).
  - Organization line(s), then optional multiline postal address and country code.
- Special org values include `Private` (non-public assignee labeling).
- Chunk boundaries cut records: starts mid-entry (`s Corp`) and ends mid-entry (`Digital Services Group`), so this is not standalone-parseable without adjacent chunks.

**Dependencies**
- Data dependency only: consumers need parsers that understand IEEE-style textual registries with multiline fields.
- Integration dependency is on tools/components that resolve MAC/vendor names from `hwdata` datasets (inference from file path/package context).

**Integration role**
- Acts as reference data, not executable logic.
- Feeds vendor lookup/reporting in networking diagnostics, inventory, and packet-analysis workflows that use hwdata/IEEE registries.

**Risks / data-quality concerns**
- Irregular formatting: inconsistent spacing, blank lines, punctuation, capitalization.
- Encoding artifacts and mojibake are present (for example corrupted accented/Turkish/Hungarian text).
- Duplicate/similar organizations appear under multiple ranges and with name variants (e.g., `GHL Systems Bhd` vs `GHL Systems Berhad`, repeated `Keith & Koep GmbH`, repeated `Phytec Messtechnik GmbH`).
- Country/address inconsistencies and likely typos (`Harvad University`, malformed locality/state fields, odd country codes in some entries).
- Parsers that assume strict CSV-like structure will break; robust stateful parsing is required.

**Study notes**
- Treat this file as an append-only historical registry snapshot, not normalized master data.
- For analysis pipelines, normalize org names and country codes separately from raw ingestion.
- Preserve raw text for traceability, but build a cleaned index keyed by range for reliable lookups.

### Chunk 5: `chunk-756428e63994-00005-of-00007`

## `sources/base-system/hwdata/iab.txt` (chunk `756428e63994-00005-of-00007`)

**Purpose**
- This chunk is a middle slice of IEEE registry data mapping MAC address allocations to organizations (vendor/company identity metadata).
- It is data-only (no executable logic), intended for lookup/attribution of network hardware addresses.

**Important symbols / structure**
- Repeating two-line key pattern per allocation:
  - `XX-XX-XX (hex)` → base OUI-like prefix (notably `00-50-C2` and `40-D8-55` dominate this chunk).
  - `XXXXXX-XXXXXX (base 16)` → subrange tied to that prefix (typically `...000-...FFF`, i.e., 4K-address blocks).
- Followed by free-form organization name + postal address + country code lines.
- Same org appears multiple times with different ranges (multiple allocations over time).
- Chunk boundaries are partial: it starts/ends mid-record, so record completeness is not guaranteed at edges.

**Dependencies**
- Consumed by tooling that parses IEEE/hwdata text registries for vendor resolution (MAC-to-vendor labeling).
- Parser behavior depends on textual markers `(hex)` and `(base 16)` and line ordering/state, not strict CSV schema.
- Typically complements other registry files (`oui*`/`mam*` style datasets) in hwdata ecosystems.

**Integration role**
- Provides offline, deterministic vendor metadata for network diagnostics, inventory, and packet-analysis workflows.
- Serves as canonical source material that downstream packages/scripts normalize into faster lookup tables/databases.

**Risks**
- Data hygiene risk: inconsistent capitalization, spelling, punctuation, locale text, and occasional malformed characters.
- Format fragility risk: wrapped address lines and blank lines can break naive line-based parsers.
- Temporal drift risk: company names/ownership/addresses may be outdated while identifiers remain historically valid.
- Ambiguity risk: repeated vendor entries under multiple prefixes/ranges can confuse simplistic “one vendor per OUI” assumptions.

**Study notes**
- Treat parsing as a state machine keyed on `(hex)` then `(base 16)`, with subsequent lines as payload until next `(hex)` header.
- Preserve raw text for auditability; normalize only for indexing/search.
- Handle chunk/file boundaries explicitly in batch processing to avoid dropping or merging edge records.
- Validate range math and overlap handling during ingestion (especially when merging with other IEEE assignment files).

### Chunk 6: `chunk-756428e63994-00006-of-00007`

### `sources/base-system/hwdata/iab.txt` (CHUNK `chunk-756428e63994-00006-of-00007`)

**Purpose**
- This chunk is part of a large static registry mapping vendor-assigned MAC subranges to organization names and postal metadata.
- It appears to represent IEEE IAB/MA-S style allocations used for vendor lookup from MAC addresses.

**Important symbols / structure**
- Repeating record pattern:
  - `XX-XX-XX (hex) <Organization>`: parent MAC prefix block.
  - `NNNNNN-NNNFFF (base 16) <Organization>`: assigned subrange (typically 4K-sized block).
  - Following indented lines: free-form postal/contact address.
- Two major prefix families dominate this chunk: `00-50-C2` and `40-D8-55`.
- Special owner values like `Private` appear and should be treated as valid assignments without address fields.

**Dependencies**
- Downstream consumers depend on stable text layout and parseable hex/range fields.
- Parsers must tolerate:
  - variable whitespace/alignment,
  - repeated org names across many ranges,
  - optional/missing address lines,
  - non-ASCII characters and occasional encoding artifacts.

**Integration role**
- Serves as base-system hardware metadata for offline MAC-vendor attribution (inventory, diagnostics, network tooling).
- Likely used alongside other MAC/OUI registries in `hwdata`; this file provides finer-grained sub-block ownership.

**Risks / data quality concerns in this chunk**
- Chunk is partial: it starts/ends mid-stream, so record-level assumptions need full-file context.
- Inconsistent normalization:
  - spelling/casing/punctuation variations,
  - country/address mismatches,
  - duplicate orgs with differing address text,
  - occasional mojibake/diacritic corruption.
- Strict fixed-column parsers are fragile; delimiter-aware parsing is safer.

**Study notes**
- Parse by detecting `(hex)` and `(base 16)` markers rather than hard column offsets.
- Normalize hex keys (`-` removal + uppercase) before lookup comparisons.
- Preserve original text for auditability; avoid lossy canonicalization of organization/address fields.

### Chunk 7: `chunk-756428e63994-00007-of-00007`

## `sources/base-system/hwdata/iab.txt` (chunk `00007-of-00007`)

### Purpose
This chunk is the tail of a large vendor-allocation table mapping MAC-address subranges to organizations, specifically in IEEE IAB-style text form. It is reference data, not executable logic.

### Important symbols / format cues
- Repeating record shape:
  - `XX-XX-XX (hex)` → 24-bit prefix label (often `00-50-C2` in this chunk, later also `40-D8-55`)
  - `NNNNNN-NNNFFF (base 16)` → allocated block/range under that prefix
  - Organization name + postal address lines
- Special organization value: `Private` appears for some ranges.
- Same organization can appear multiple times with different ranges/prefixes (e.g., `Aplex Technology Inc.` with both `00-50-C2` and `40-D8-55` entries).

### Dependencies
- Downstream parsers/tools that ingest `hwdata` vendor allocation text.
- Any resolver logic that converts MAC/IAB ranges into human-readable vendor names depends on this file’s strict line-oriented structure.

### Integration role
- Acts as static identity metadata in the `hwdata` dataset for system/network tooling.
- This final chunk closes out remaining IAB assignments and includes newer-looking appended entries, so it likely affects vendor resolution completeness at runtime.

### Risks / quality concerns seen in-chunk
- Data quality inconsistencies: mixed spelling/casing, inconsistent country/state fields, occasional apparent typos.
- Duplicate/repeated orgs across multiple ranges are valid but can confuse naive dedupe logic.
- Parser fragility risk if a consumer assumes fixed address-line counts or rigid whitespace.
- Presence of `Private` ranges means lookup results may intentionally be non-attributable.

### Study notes
- Treat `base 16` range lines as canonical keys; organization strings are descriptive metadata.
- Robust parsing should use a state machine keyed by:
  1. `(hex)` prefix line
  2. `(base 16)` range line
  3. free-form continuation lines until next prefix line
- Since this is chunked input, avoid drawing conclusions about global uniqueness/order beyond this segment.

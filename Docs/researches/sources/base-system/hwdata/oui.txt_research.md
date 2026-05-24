# Research: sources/base-system/hwdata/oui.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/hwdata/oui.txt`
Chunk count: 24

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00001-of-00024_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00002-of-00024_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00003-of-00024_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00004-of-00024_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00005-of-00024_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00006-of-00024_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00007-of-00024_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00008-of-00024_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00009-of-00024_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00010-of-00024_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00011-of-00024_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00012-of-00024_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00013-of-00024_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00014-of-00024_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00015-of-00024_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00016-of-00024_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00017-of-00024_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00018-of-00024_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00019-of-00024_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00020-of-00024_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00021-of-00024_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00022-of-00024_research.md` |
| 23 | 5767168-6029312 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00023-of-00024_research.md` |
| 24 | 6029312-6199445 | `Docs/researches/chunks/sources/base-system/hwdata/oui.txt/chunk-7930b5177460-00024-of-00024_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7930b5177460-00001-of-00024`

## `sources/base-system/hwdata/oui.txt` (CHUNK `chunk-7930b5177460-00001-of-00024`)

### Purpose
This is a raw IEEE OUI/MA-L vendor mapping table: MAC address prefixes (first 24 bits) mapped to organization names and postal addresses. It is data, not code.

### Important symbols / format cues
- Header declares schema: `OUI/MA-L`, `company_id`, `Organization`, `Address`.
- Each logical record is multi-line:
  - Hyphenated prefix line: `XX-XX-XX (hex) <Org>`
  - Compact hex line: `XXXXXX (base 16) <Org>`
  - 1–3 address lines + country code.
- Special org values appear, e.g. `Private`, `IEEE Registration Authority`.
- Repeated vendors with many OUIs (e.g., Apple, Huawei, Cisco, Intel, Nokia, Samsung, Amazon) indicate one-to-many mapping.

### Dependencies
- Depends on IEEE-style textual formatting and updater pipeline that generates/ships this file.
- Downstream consumers are any tools/scripts that parse OUI text for MAC-vendor lookup (inventory, diagnostics, security/network analysis).

### Integration role
- Likely an upstream dataset vendored into `hwdata` within this repo’s base-system sources.
- Acts as reference data for package/runtime installation rather than executable logic.

### Risks / quality concerns
- Chunk is partial and ends mid-record (BYD entry truncated), so parsing this chunk alone is unsafe.
- Real-world data noise is high: inconsistent casing, punctuation, spacing, odd characters (`?`, non-ASCII), and occasional malformed address lines.
- Duplicate/rebranded entities and `Private` entries can reduce attribution precision.
- Large file size can cause naive parser performance/memory issues.

### Study notes
- Treat this as append-only registry-like data; avoid hand-editing unless syncing from authoritative upstream.
- If building a parser:
  - Anchor on OUI line patterns, not fixed line counts.
  - Normalize prefix forms (`XX-XX-XX` and `XXXXXX`) and whitespace.
  - Support Unicode/encoding anomalies and missing/extra address lines.
  - Handle duplicates and partial/invalid records defensively.

### Chunk 2: `chunk-7930b5177460-00002-of-00024`

## `sources/base-system/hwdata/oui.txt` (chunk `chunk-7930b5177460-00002-of-00024`)

### Purpose
This chunk is part of the hardware vendor lookup database mapping MAC address OUIs (first 24 bits) to organization names and postal metadata. It is reference data, not executable logic.

### Important symbols / structure
- Entry pattern is mostly:
  - `XX-XX-XX   (hex)   <vendor>`
  - `XXXXXX     (base 16) <vendor>`
  - 1..n address lines
  - country code line (`US`, `CN`, etc.)
- Special vendor labels appear, e.g. `IEEE Registration Authority`, `Private`.
- Many repeated OUIs per large vendors (Huawei, Samsung, Intel, Cisco, TP-Link, Apple, etc.), confirming this is a cumulative registry-style list.
- Chunk boundaries cut records:
  - Starts mid-record (`...gang Zone, Shenzhen`)
  - Ends mid-record (`1320 Ridd...`)

### Dependencies
- Depends on a parser that can handle this legacy text layout (tabs/spaces, blank-line separated records, multi-line addresses).
- Downstream dependency is any component/tool that resolves MAC prefixes to vendor names using hwdata OUI text.

### Integration role
- Functions as a static data source within `hwdata`; likely installed and consumed system-wide by network/hardware-identification tooling.
- In this repo context, it is a packaged upstream dataset rather than authored program code.

### Risks / quality concerns
- Formatting is inconsistent (spacing, punctuation, capitalization, occasional odd postal/country fields).
- Some records include malformed-looking locality/country combinations or placeholders (`0000`, `NA`, partial lines).
- Non-ASCII/typographic variations and mixed delimiters can break strict parsers.
- Duplicate vendor naming variants (`Intel Corporate` vs `Intel Corporation`) may affect normalization.

### Study notes
- For reliable parsing, key off the OUI lines (`(hex)` / `(base 16)`) rather than address formatting.
- Treat this as append-only registry data: prioritize robustness and normalization over strict validation.
- Because this is a partial chunk, validate parser behavior against full-file boundaries and truncated-entry handling.

### Chunk 3: `chunk-7930b5177460-00003-of-00024`

## `sources/base-system/hwdata/oui.txt` (chunk `00003/00024`, bytes `524288-786432`)

- **Purpose**: This chunk is part of the IEEE OUI vendor registry mirror used to map MAC address prefixes to organizations. It is reference data, not executable logic.
- **Important symbols/structure**:
  - Record key appears twice per entry: `XX-XX-XX (hex)` and `XXXXXX (base 16)`.
  - Followed by vendor/org name plus optional postal address lines and country code.
  - Entries are newline-delimited free text with variable spacing.
  - Includes reserved labels like `Private` and very large vendor blocks (notably Cisco, Apple, Huawei, Samsung, Nokia, ZTE).
- **Configuration semantics**:
  - No code-level config knobs in this chunk.
  - Implicit format contract for parsers: prefix lines + continuation metadata lines until next prefix.
- **Dependencies**:
  - Consumed by tooling/components that resolve MAC OUIs to vendor names (network diagnostics, inventory, packet analysis, hwdata consumers).
  - Depends on parser tolerance for inconsistent formatting, casing, and encoding.
- **Integration role**:
  - Acts as a canonical lookup table in the repo’s base-system data stack.
  - Supports device/vendor attribution for logs, scans, and UI labeling.
- **Risks / quality concerns**:
  - Inconsistent capitalization, punctuation, spacing, and address completeness.
  - Mixed/odd encoding artifacts and entities (`&amp;`, accented/non-ASCII characters).
  - Apparent country/address anomalies and legacy company names.
  - Duplicate/near-duplicate org naming variants can fragment attribution.
  - Chunk ends mid-entry (`00-1A-18 ...`), so partial-chunk parsing must not assume record completeness.
- **Study notes**:
  - Parse as a tolerant state machine, not strict fixed columns.
  - Normalize OUI keys to uppercase 6-hex canonical form before indexing.
  - Treat non-prefix lines as optional metadata; vendor-name extraction should be first-line focused.
  - For analytics, maintain alias normalization table (e.g., vendor name variants) separately from raw source fidelity.

### Chunk 4: `chunk-7930b5177460-00004-of-00024`

## `sources/base-system/hwdata/oui.txt` (chunk `7930b5177460-00004-of-00024`)

- **Purpose**
  - This is vendor mapping data for MAC address OUIs (24-bit prefixes), used to resolve hardware MAC prefixes to organization names and postal metadata.

- **Important symbols / format**
  - Repeating record pattern:
    - `XX-XX-XX (hex)` form
    - `XXXXXX (base 16)` normalized compact form
    - Vendor name + optional address/country lines
  - Includes special/non-vendor placeholders like `Private` and `IEEE Registration Authority`.
  - Contains repeated vendors with many OUIs (notably `Cisco Systems, Inc`, Apple, Huawei, etc.).

- **Dependencies**
  - Data-only file; no executable logic in this chunk.
  - Practical dependency is any parser/consumer expecting this exact multi-line text layout and dual-prefix notation.

- **Integration role**
  - Serves as canonical lookup input for MAC-vendor identification in base-system tooling (network diagnostics, inventory, packet analysis, etc.).
  - This chunk spans legacy OUIs (`00-00-xx`, `00-80-xx`, etc.) through newer assignments, so it supports both old and modern hardware fingerprints.

- **Risks / quality concerns observed in this chunk**
  - Inconsistent text quality: typos, capitalization drift, malformed locality strings, odd country codes, and occasional encoding artifacts.
  - Some entries are clearly incomplete/truncated (e.g., final record ends mid-line), which can break strict parsers.
  - Mixed ordering (historical blocks plus later appended modern entries) means consumers should not assume strict sort order.
  - Duplicate organization names across many prefixes are expected and should not be de-duplicated naively.

- **Study notes**
  - Parser should be line-state based, not fixed-column.
  - Key extraction targets are the OUI pair lines; address lines are auxiliary and noisy.
  - Good validation checks: both OUI forms present, 6-hex compact correctness, and safe handling of incomplete tail records.

### Chunk 5: `chunk-7930b5177460-00005-of-00024`

### `sources/base-system/hwdata/oui.txt` (CHUNK `chunk-7930b5177460-00005-of-00024`, bytes `1048576-1310720`)

- **Purpose:** This chunk is part of the IEEE OUI vendor mapping dataset used to resolve MAC address prefixes to organization names (plus mailing/country metadata).
- **Important structure/symbols:**
  - Repeating record shape: `XX-XX-XX (hex)` + `XXXXXX (base 16)` + org/address/country lines.
  - Special org labels present: `IEEE Registration Authority`, `Private`.
  - Country code tail lines (`US`, `CN`, `JP`, etc.) are part of each record payload.
- **Notable content in this segment:** Heavy concentration of repeated OUIs for large vendors (for example Juniper, Commscope, HPE, Dell, Huawei, Apple, Espressif, Cisco, Samsung, Nokia), showing one vendor often owns many prefixes.
- **Dependencies:** Any downstream parser/tool that does OUI lookup (network inventory, packet analysis, MAC vendor labeling) depends on strict parsing of this plain-text format.
- **Integration role:** In `base-system/hwdata`, this acts as a core static data source for hardware/network identity enrichment across system tools.
- **Risks observed in-chunk:**
  - Inconsistent formatting/casing/spelling and occasional odd punctuation/Unicode in org/address fields.
  - Some malformed-looking lines and mixed address conventions; parsers must not assume strict postal normalization.
  - Chunk ends mid-record (`88-6D-2...`), confirming chunk boundaries can split entries and must not be processed independently without reassembly.
- **Study notes:**
  - Validate parser behavior on multiline records, `Private` entries, and noisy address text.
  - For repo-wide research, inspect file header/trailer in other chunks for provenance/update workflow and any schema comments.

### Chunk 6: `chunk-7930b5177460-00006-of-00024`

### `sources/base-system/hwdata/oui.txt` (chunk `7930b5177460-00006-of-00024`)

- **Purpose**
  - Static OUI registry data: maps 24-bit MAC prefixes to organization/vendor identity, with postal metadata.
  - This chunk is a mid-file slice (starts mid-record), so it is not self-contained.

- **Important symbols / structure**
  - Core key lines appear as:
    - `XX-XX-XX   (hex)` (human MAC-prefix form)
    - `XXXXXX     (base 16)` (compact hex form)
  - Followed by variable-length organization/address lines and usually a 2-letter country code.
  - Repeated vendors across many OUIs are common (for example Huawei, Apple, Cisco, Intel, Samsung, Espressif, Xiaomi, ZTE).
  - `IEEE Registration Authority` entries are present as owner labels for some prefixes.

- **Dependencies**
  - No executable logic here; this is pure data.
  - Any in-repo parser/tool consuming `hwdata` OUI text depends on this exact textual format (spacing, marker tokens like `(hex)` / `(base 16)`).

- **Integration role**
  - Provides vendor enrichment for MAC addresses in system/network tooling pipelines (inventorying, diagnostics, packet analysis, logging/UI display).
  - Likely part of a broader `hwdata` asset set used by base-system components.

- **Risks / quality concerns**
  - Formatting is irregular: mixed casing, punctuation differences, variable spacing/tabs, line wrapping, occasional odd characters.
  - Data cleanliness varies (typos, inconsistent locality/country strings, duplicates, renamed entities).
  - Chunk boundary truncation risk: first/last record in chunk may be incomplete.
  - Parsers that assume fixed line counts per record can break.

- **Study notes**
  - Parsing should anchor on `(hex)` / `(base 16)` markers, not whitespace alignment.
  - Treat address/country tail as optional/free-form metadata; vendor mapping should rely primarily on prefix key.
  - For analytics, normalize organization names (case/punctuation) before grouping to avoid false splits.

### Chunk 7: `chunk-7930b5177460-00007-of-00024`

## `sources/base-system/hwdata/oui.txt` (chunk `chunk-7930b5177460-00007-of-00024`)

**Purpose**
- This chunk is part of the IEEE OUI vendor mapping database: MAC address prefixes (`XX-XX-XX`) to organization identity and postal metadata.
- It is reference data, not executable logic.

**Important symbols / structure**
- Repeating record pattern:
  - `AA-BB-CC   (hex)    <Org Name>`
  - `AABBCC     (base 16) <Org Name>`
  - Following indented lines: street/city/state/postal/country.
- Key semantic tokens:
  - OUI prefix (`AA-BB-CC` / `AABBCC`) is the lookup key.
  - Organization label is the primary value used by tooling.
  - Country code line (`US`, `CN`, `JP`, etc.) is secondary metadata.
- Special values observed:
  - `IEEE Registration Authority` and `Private` appear as owner labels.
  - Multiple OUIs per same vendor (Apple, Cisco, Huawei, Samsung, Intel, etc.) are heavily represented.

**Dependencies**
- Data depends on IEEE-assigned OUI allocations and vendor submissions/updates.
- Downstream parsers must tolerate:
  - variable whitespace and indentation,
  - inconsistent capitalization/punctuation,
  - occasional malformed/non-ASCII text and truncated lines.

**Integration role**
- Serves as canonical-ish vendor resolution input for system/network tooling in the `hwdata` ecosystem (MAC→vendor display, diagnostics, inventory enrichment).
- Likely consumed by scripts/tools that build indexed lookup tables at package/runtime.

**Risks / quality concerns in this chunk**
- Clear data cleanliness issues:
  - typos (`Repubilc`, `Teachnologies`, etc.), inconsistent country/state fields, mixed encodings.
  - malformed rows (e.g., missing/odd address fields, dangling separators).
  - duplicated/near-duplicated vendor entries with slight naming variants.
- Chunk boundary artifacts:
  - Starts mid-context (`5` / `AU`) and ends truncated (`r2p A`), confirming this is a partial view.
- Parser fragility risk if code assumes strict formatting or ASCII-only input.

**Study notes**
- For reliable use, normalize on ingest:
  - parse by OUI key first, treat metadata lines as optional,
  - collapse whitespace, preserve original raw line for traceability,
  - canonicalize vendor names only in a separate derived field.
- Validation ideas for later chunks/full file:
  - detect duplicate OUI keys,
  - flag malformed records,
  - compare against upstream IEEE snapshots for drift.

### Chunk 8: `chunk-7930b5177460-00008-of-00024`

### Chunk Notes: [`sources/base-system/hwdata/oui.txt`](/home/sansha/Github/learn_archlinux/sources/base-system/hwdata/oui.txt)

**Purpose**
- Vendor lookup database for MAC address OUIs (24-bit prefixes), mapping prefix → organization/contact block.
- Supports human-readable identification of network hardware vendors from MAC addresses.

**Important symbols / structure**
- Repeating record pattern:
  - `XX-XX-XX   (hex)    <Vendor>`
  - `XXXXXX     (base 16) <Vendor>`
  - Optional multi-line postal address + country code.
- Prefixes are 24-bit OUIs (MA-L style), not full MACs.
- Contains normal vendor entries plus `Private` placeholders.

**Dependencies / consumers**
- Consumed by tooling that resolves MAC prefixes to vendor names (network diagnostics/inventory/forensics workflows).
- Parsing depends on text conventions (tabs/spaces, `(hex)` and `(base 16)` markers), not strict CSV/JSON schema.

**Integration role**
- In `hwdata`, this is a canonical reference dataset rather than executable logic.
- Acts as a shared source of truth that other scripts/tools can index or transform for runtime lookup tables.

**Risks / quality concerns**
- Data cleanliness issues visible in chunk: inconsistent capitalization, typos, malformed locations, occasional mojibake/non-ASCII artifacts, and country/address inconsistencies.
- Duplicate vendor names across many OUIs are expected but can confuse naive dedup/reporting.
- Free-form multi-line addresses make brittle parsers likely if they assume fixed line counts.
- Staleness risk: vendor ownership/rebranding changes over time.

**Study notes**
- Parser design should key only on OUI lines and treat following lines as optional metadata.
- Normalize vendor strings (case/whitespace) and decode text robustly (UTF-8 + fallback handling).
- For analytics, keep raw text plus normalized fields to preserve provenance while enabling reliable matching.

### Chunk 9: `chunk-7930b5177460-00009-of-00024`

## CHUNK Notes — `sources/base-system/hwdata/oui.txt` (bytes `2097152-2359296`)

### Purpose
This chunk is part of the IEEE OUI/vendor registry text used to map MAC address prefixes to vendor identities (plus legacy postal metadata). It is lookup data, not executable logic.

### Important symbols / structure
- Record header pattern:
  - `XX-XX-XX   (hex)` (hyphenated OUI)
  - `XXXXXX     (base 16)` (compact hex key)
- Followed by variable-length vendor/address lines, usually ending with 2-letter country code.
- `Private` appears as a valid “vendor” marker for non-public assignments.
- Records are separated by blank lines; line wrapping and spacing are inconsistent.
- Chunk ends mid-record (`FC-D2-0`), confirming this is a partial slice.

### Dependencies
- Depends on consumers parsing semi-structured plain text (regex + stateful line grouping).
- No direct code/config in this chunk; quality depends on downstream parser tolerance for:
  - inconsistent capitalization,
  - typos/encoding artifacts,
  - missing/incomplete address lines.

### Integration role
- Feeds MAC-vendor resolution in system/network tooling that uses hwdata OUI sources.
- Supports diagnostics, inventory, NAC/log enrichment, and device fingerprinting workflows.
- This segment shows both legacy OUIs and newer appended allocations (e.g., Apple/Huawei/Cisco/HPE/Commscope-heavy blocks).

### Risks
- Data hygiene issues: inconsistent country codes/formatting, occasional malformed text, and legacy spellings.
- Ordering is not reliably monotonic in this slice; consumers should not assume strict sort order.
- Duplicate vendor names across many OUIs are expected; dedup-by-name is unsafe.
- Partial-chunk boundary can break naive line-by-line parsers if chunked processing is used.

### Study notes
- Treat `base 16` key as canonical normalized lookup key; normalize input MAC to first 24 bits.
- Parser should anchor on `\(hex\)`/`\(base 16\)` tokens, not column widths.
- Keep vendor text verbatim for fidelity, but normalize whitespace for search/indexing.
- When validating updates, include tests for `Private`, truncated records, and multi-line address bodies.

### Chunk 10: `chunk-7930b5177460-00010-of-00024`

## `sources/base-system/hwdata/oui.txt` (chunk `7930b5177460-00010-of-00024`)

**Purpose**
- This chunk is a registry slice mapping MAC address OUIs (`XX-XX-XX`) to vendor identities and mailing metadata.
- It supports vendor resolution from raw MAC prefixes during hardware/network identification.

**Important symbols / structure**
- Record pattern is consistent:
  - `XX-XX-XX (hex)` (display form)
  - `XXXXXX (base 16)` (compact form)
  - Vendor name + multi-line postal address + country code
- Special values appear:
  - `Private` entries (non-publicly attributable prefixes)
  - `IEEE Registration Authority` entries (administrative assignments)
- Data quality is intentionally “as registered,” so casing/punctuation varies (`HUAWEI...`, `zte corporation`, mixed spacing, occasional odd characters).

**Dependencies**
- No code dependencies in-file; this is pure reference data.
- Implied dependency: any parser/lookup tooling must handle fixed-prefix lines plus free-form trailing address lines.

**Integration role**
- Acts as a base-system hardware metadata source for MAC→vendor lookup.
- Likely consumed by tooling that annotates NICs/clients/APs in logs, scans, inventory, or diagnostics.

**Risks / gotchas**
- Parser fragility risk due to inconsistent formatting, Unicode, and malformed address text.
- Duplicate vendor identities across many OUIs and slight name variants (`TP-Link Systems Inc` vs `TP-LINK TECHNOLOGIES CO.,LTD.`) can break naive normalization.
- Presence of `Private` and authority-owned ranges means “vendor unknown” is a valid outcome.
- Potential staleness/registry drift if this file is not periodically refreshed.

**Study notes**
- This chunk is dominated by networking/mobile vendors (e.g., Huawei/Honor, Apple, Samsung, Cisco, Intel, Espressif, TP-Link, Fiberhome, Juniper, Dell, Amazon), indicating broad modern device coverage.
- Many vendors appear with large OUI sets; any analysis should aggregate by normalized organization name, not single-prefix counts.
- For robust downstream use, treat address fields as opaque metadata and key only on validated OUI prefix lines.

### Chunk 11: `chunk-7930b5177460-00011-of-00024`

### Chunk Notes: `sources/base-system/hwdata/oui.txt` (bytes `2621440-2883584`)

**Purpose**
- This chunk is part of a large OUI vendor registry: maps 24-bit MAC prefixes to organization identity and postal metadata.
- It supports vendor lookup from MAC addresses (inventory, diagnostics, network forensics, device labeling).

**Important Structure / “Symbols”**
- Repeating record pattern:
  - `XX-XX-XX   (hex)    <Organization>`
  - `XXXXXX     (base 16) <Organization>`
  - One or more free-form address lines, then country code line.
- Key semantic fields in this chunk:
  - OUI prefix (`hex` dashed and `base 16` compact forms)
  - Organization name
  - Address/city/region/postal/country (often inconsistent)
- Special recurring owner in this range: `IEEE Registration Authority` entries (registry-assigned blocks).

**Dependencies / Integration Role**
- Pure data file; no executable logic in this chunk.
- Intended for parsers/tools that convert MAC prefix → vendor text.
- Integration sensitivity is format-based: parsers rely on exact line conventions (`(hex)`, `(base 16)`, spacing/newlines).

**Risks Observed in This Chunk**
- Chunk boundaries split records (starts mid-address, ends mid-record), so chunk-only parsing is unsafe without context stitching.
- Data quality variability:
  - Mixed punctuation/Unicode (`，`, smart quotes, odd glyphs, non-ASCII spaces).
  - Typos and inconsistent geography fields (`Select State`, misspellings, mixed casing).
  - Duplicate vendors with many OUIs and inconsistent company naming variants.
- Rigid parsers may fail on malformed/irregular address lines or unexpected blanks.

**Study Notes**
- Treat this as append-only reference data; normalization should happen in consumer logic, not by destructive cleanup unless schema rules are defined.
- For robust parsing, key on OUI lines and treat following lines as opaque metadata until next OUI header.
- If building analytics, canonicalize vendor names separately (e.g., Huawei/HUAWEI/Huawei Device variants) to avoid false fragmentation.

### Chunk 12: `chunk-7930b5177460-00012-of-00024`

### `sources/base-system/hwdata/oui.txt` (chunk `chunk-7930b5177460-00012-of-00024`)

- **Purpose**
  - This chunk is part of the IEEE OUI vendor registry snapshot used by `hwdata`: it maps MAC address prefixes (first 24 bits) to vendor names and contact/location text.

- **Important symbols / structure**
  - Record start pattern: `XX-XX-XX   (hex)` (canonical OUI key).
  - Companion key line: `XXXXXX     (base 16)` (same value without dashes).
  - Followed by indented free-form vendor/address/country lines.
  - Country appears as 2-letter code (`US`, `CN`, `KR`, etc.), but formatting is not strict.

- **Dependencies**
  - Depends on IEEE-assigned OUI data conventions.
  - Consumed by tools/parsers that resolve MAC vendors from `hwdata` flat files (network diagnostics, inventory, device-identification paths).

- **Integration role**
  - Acts as a static lookup dataset in the base system data layer, not executable logic.
  - Enables offline vendor attribution for NIC MAC prefixes across many ecosystems (consumer, enterprise, IoT, telecom).

- **Risks / data quality issues observed in this chunk**
  - Inconsistent formatting and casing (`zte corporation` vs uppercase vendors).
  - Encoding/character artifacts and malformed punctuation in some lines.
  - Occasional suspicious geo fields (`null`, wrong country pairings, placeholder-like ZIP/state values).
  - `Private` entries and highly variable address completeness can break strict parsers.
  - Repeated vendor presence across many OUIs (expected) can mislead naive dedupe logic.

- **Study notes**
  - Treat this as a **line-oriented, semi-structured** file; parse defensively.
  - Best extraction strategy: anchor on `(hex)` lines, capture next `(base 16)` line, then collect indented metadata until next record.
  - Do not rely on address normalization; use OUI and vendor name as primary stable fields.

### Chunk 13: `chunk-7930b5177460-00013-of-00024`

## `sources/base-system/hwdata/oui.txt` (CHUNK `chunk-7930b5177460-00013-of-00024`)

**Purpose**
- Static OUI registry data: maps MAC address prefixes to organizations/vendors (and often postal contact info).
- Supports vendor lookup from MAC addresses in networking/device-identification tooling.

**Important Symbols / Structure**
- Repeating record pattern:
  - `XX-XX-XX   (hex)` (canonical OUI format)
  - `XXXXXX     (base 16)` (same prefix without separators)
  - Vendor/org name + indented address lines.
- `Private` appears as a legitimate vendor label for some OUIs.
- Chunk is a **partial slice**: starts/ends mid-record, so record boundaries are not guaranteed at chunk edges.

**Dependencies / Consumers**
- Pure data file (no code in this chunk).
- Expected consumer: parsers in hwdata-adjacent or network tools that resolve MAC prefix → vendor name.

**Integration Role**
- Likely packaged as part of system hardware/network metadata in the repo’s base-system data set.
- Acts as a reference database, not runtime logic; correctness and parseability are the key integration properties.

**Risks / Quality Concerns**
- Formatting inconsistencies: variable whitespace, mixed capitalization, occasional blank/malformed lines.
- Encoding artifacts and non-ASCII noise appear in some entries (e.g., mojibake-like characters).
- Frequent duplicates by vendor name across many OUIs (normal), but parser must key on OUI, not name.
- Legacy/outdated company names likely present; data freshness depends on upstream updates.
- Chunked processing risk: strict line-by-line parsers can break if they assume each chunk starts at a new record.

**Study Notes**
- If building/validating a parser, use tolerant stateful parsing:
  - detect OUI header lines first,
  - attach following indented lines as metadata until next OUI header.
- Normalize whitespace and encoding before indexing/searching.
- Keep parser robust to incomplete records at file/chunk boundaries.

### Chunk 14: `chunk-7930b5177460-00014-of-00024`

## `sources/base-system/hwdata/oui.txt` (chunk `chunk-7930b5177460-00014-of-00024`)

- **Purpose**: This chunk is a vendor registry mapping MAC address OUIs (first 24 bits) to organization names and postal metadata. It is reference data, not executable logic.

- **Important symbols/format cues**:
  - Repeating pair format per entry: `XX-XX-XX (hex)` and `XXXXXX (base 16)`.
  - Followed by vendor name and optional multi-line address/country.
  - Includes special vendor labels like `Private` and `IEEE Registration Authority`.
  - Contains both legacy prefixes (e.g., Xerox-era entries) and modern assignments (Apple, Huawei, Intel, TP-Link, Espressif, etc.).
  - Some entries use non-standard/local-looking prefixes (e.g., `02-...`) and many vendor repeats across multiple OUIs.

- **Dependencies**:
  - Upstream dependency on IEEE OUI assignment data quality and update cadence.
  - Downstream dependency for any MAC-vendor lookup consumer in the repo/system (network diagnostics, inventory, packet tooling, UI labeling).

- **Integration role**:
  - Acts as a canonical lookup table for translating raw MAC prefixes into human-readable vendor attribution.
  - Large repeated vendor blocks (e.g., Commscope, HPE, Huawei, WNC) indicate frequent real-world lookup hits and the need for efficient indexed parsing.

- **Risks / data-quality concerns visible in this chunk**:
  - Inconsistent capitalization/spelling and punctuation (`corperation`, mixed country spellings, odd whitespace).
  - Address/country formatting drift (`JO` vs `JP`, malformed postal lines, truncated fields).
  - Potential duplicates/near-duplicates and renamed entities across time.
  - “Private” entries reduce attribution precision.
  - Parser fragility risk if code assumes strict field count or clean ASCII-only lines.

- **Study notes**:
  - Build parser around structural anchors (`(hex)`, `(base 16)`), not line positions.
  - Normalize OUIs to uppercase 6-hex canonical form before matching.
  - Treat address/country as optional metadata blobs.
  - Add validation/reporting for malformed country codes and duplicate OUI keys.
  - Preserve historical entries; avoid destructive “cleanup” unless source-of-truth policy is defined.

### Chunk 15: `chunk-7930b5177460-00015-of-00024`

## `sources/base-system/hwdata/oui.txt` (CHUNK `chunk-7930b5177460-00015-of-00024`)

- **Purpose**: This chunk is part of the IEEE OUI vendor registry mirror used for mapping MAC address prefixes (first 24 bits) to vendor identities and contact/location metadata.
- **Important symbols/configuration**: Records follow a repeated pattern of `XX-XX-XX (hex)` and `XXXXXX (base 16)` plus vendor name/address/country lines. Special-label entries like `Private` and `IEEE Registration Authority` appear and should be treated as valid non-device-vendor assignments. This chunk begins and ends mid-record, so it is not self-contained.
- **Dependencies**: Downstream consumers are parsers/lookup tools that ingest `hwdata` OUI text and expose vendor lookup in diagnostics or inventory flows. Practical parsing depends on line-oriented text handling, separator normalization (`-` vs compact hex), and tolerant Unicode/encoding handling.
- **Integration role**: Acts as a canonical data source layer (not executable logic) in base-system metadata. Other tools/services use it to enrich MAC observations with vendor context for debugging, fleet visibility, and network identification.
- **Risks**: High data-quality variability (inconsistent casing/spelling, punctuation, occasional malformed addresses, encoding artifacts like replacement characters), duplicate vendor presence across many OUIs, and chunk-boundary truncation. Naive parsers can mis-associate multiline addresses or fail on partial records.
- **Study notes**: Build parser tests around multiline record grouping, boundary truncation, and normalization rules. Treat vendor names as display text (not stable IDs), keep OUI prefix as primary key, and expect frequent upstream churn as assignments are updated.

### Chunk 16: `chunk-7930b5177460-00016-of-00024`

## CHUNK Notes: `sources/base-system/hwdata/oui.txt` (chunk `7930b5177460-00016-of-00024`)

### Purpose
This chunk is part of the `hwdata` OUI registry text database: it maps MAC address prefixes (OUIs, 24-bit) to organization/vendor identities and contact/location metadata.

### Important symbols / structure
- Repeating record pattern:
  - `XX-XX-XX   (hex)    <vendor>`
  - `XXXXXX     (base 16) <vendor>`
  - 1+ indented address/location lines, usually ending with 2-letter country code.
- Key parsing markers are literal strings `(hex)` and `(base 16)`.
- Data is plain text with heavy tab/space indentation; not machine-normalized JSON/CSV.
- This chunk includes many repeated vendors across multiple OUIs (e.g., Huawei, Samsung, Apple, Cisco, Intel, Fiberhome), showing one vendor can own many prefixes.

### Dependencies and integration role
- Likely consumed by tools/components that perform MAC-vendor resolution from `hwdata` datasets.
- Integration value is lookup enrichment: converting observed MAC prefixes into vendor names for diagnostics, inventory, telemetry, and network analysis workflows.

### Risks / quality concerns seen in this chunk
- Formatting inconsistency: variable whitespace, mixed capitalization, occasional truncated/malformed address fields.
- Encoding/character issues: mojibake and odd glyphs appear in some entries.
- Data hygiene variance: inconsistent locality/country formatting, occasional placeholder-like values.
- Chunk boundaries cut records (start/end mid-entry), so parsers must operate on whole-file boundaries, not chunk-local assumptions.

### Study notes
- Treat this as a semi-structured legacy flat file; robust parsing should be marker-driven, not column-position driven.
- Normalize vendor names/country fields downstream if deduplication or analytics are needed.
- For research continuity, compare this chunk with adjacent chunks to verify record continuity and detect boundary-split entries.

### Chunk 17: `chunk-7930b5177460-00017-of-00024`

### `sources/base-system/hwdata/oui.txt` (chunk `7930b5177460-00017-of-00024`)

- **Purpose:** This is a raw OUI/vendor registry segment mapping MAC address prefixes to organization identity and postal metadata (company, address, country), used for MAC-vendor resolution.
- **Important symbols/format:** Repeating record pattern:
  - `XX-XX-XX   (hex)` = canonical OUI display form.
  - `XXXXXX     (base 16)` = same OUI without separators.
  - Following indented lines = organization name/address/country.
- **What this chunk specifically contains:** Very dense vendor mappings including many repeated blocks for large vendors (notably Intel Corporate, Apple, Cisco, Huawei, TP-LINK, Samsung, Nokia), plus `Private` and IEEE-related allocations.
- **Dependencies:** Consumers depend on tolerant text parsing (line-oriented but multi-line records), stable OUI normalization (`-` vs plain hex), and handling of non-uniform address text.
- **Integration role:** Feeds base-system/network tooling that enriches MAC addresses in scanners, logs, DHCP/ARP analysis, inventory, and troubleshooting.
- **Risks/data quality issues visible in this chunk:**
  - Inconsistent organization naming (`Intel Corporate` vs `Intel Corporation`, `Cisco Systems, Inc` variants).
  - Non-uniform formatting and occasional odd encoding/characters (`Â`, `Ã`, unusual punctuation/spacing).
  - Country/state/address anomalies and occasional mismatches/legacy entries.
  - Very large repeated-vendor blocks can hide parser bugs and increase lookup/update diff noise.
- **Study notes:**
  - Treat this file as authoritative-but-messy reference data, not normalized schema.
  - Build parsing around record boundaries (`(hex)` + `(base 16)` pairs) rather than fixed line counts.
  - Normalize OUI keys to uppercase 6-hex internally.
  - Preserve raw text for provenance, but use normalized projection for search/indexing.

### Chunk 18: `chunk-7930b5177460-00018-of-00024`

## `sources/base-system/hwdata/oui.txt` (chunk `7930b5177460-00018-of-00024`)

### Purpose
This chunk is part of the IEEE OUI vendor registry mirror used by `hwdata`: it maps MAC address prefixes (24-bit OUIs) to organization names and postal metadata for device/vendor identification.

### Important symbols / structure
- Record pattern is typically:
  - `XX-XX-XX   (hex)    <vendor>`
  - `XXXXXX     (base 16) <vendor>`
  - Optional multi-line address + country code.
- Two equivalent key forms are present per entry:
  - Dashed hex (`00-1F-AB`)
  - Compact base16 (`001FAB`)
- `Private` appears for some prefixes (e.g., `000F09`, `000E22`, `000BF4`, `000578`) and should be treated as intentionally non-attributed.
- Repeated vendors across many OUIs are common (notably Cisco, Nintendo, Microsoft, IBM, etc.).

### Dependencies
- Data-only file; no executable logic.
- Downstream consumers are typically MAC/OUI lookup tooling in base systems (network diagnostics, inventory, packet analysis, udev/hwdata-style resolvers).

### Integration role
- In this repository, this chunk contributes to the packaged vendor-identification database under `base-system/hwdata`.
- It enables higher-level tools to translate raw MAC prefixes into human-readable vendor names during system/network introspection.

### Risks / quality concerns
- Text quality is uneven: typos, capitalization drift, and mojibake (`Ã`, malformed accented text) are visible.
- Country/address fields are not consistently structured; some lines are partial or oddly wrapped.
- Chunk starts with an apparent continuation fragment (`TAOYUAN 33375`), confirming parsers must handle boundary splits safely.
- Duplicate company names with many OUIs can complicate naïve dedup/reporting logic.
- Historical/stale company names are expected in long-lived OUI datasets.

### Study notes
- Parse by OUI key, not by fixed line counts; address blocks are variable length.
- Normalize keys to uppercase 6-hex for indexing; keep original formatting only for display.
- Treat whitespace and line wrapping as non-semantic.
- Preserve non-ASCII safely (UTF-8 handling + fallback sanitation) if re-exporting.
- For analytics, separate:
  - authoritative key-value (`OUI -> vendor`)
  - optional metadata (`address/country`) which is noisier and less normalized.

### Chunk 19: `chunk-7930b5177460-00019-of-00024`

## `sources/base-system/hwdata/oui.txt` (chunk `7930b5177460-00019-of-00024`)

- **Purpose:** This chunk is part of the IEEE OUI/vendor registry snapshot used to map MAC address prefixes to organization/vendor names (plus postal metadata).
- **Data shape:** Repeating record pattern:
  - `XX-XX-XX (hex) <vendor>`
  - `XXXXXX (base 16) <vendor>`
  - Optional multiline address/city/country lines
- **Important symbols/configuration:** Key fields are the 24-bit OUI prefix (both dashed and compact hex forms) and vendor name; address lines are descriptive metadata, not stable keys.
- **Observed content profile:** Mix of very old assignments (legacy vendors) and modern ones (Apple/Huawei/Espressif/etc.), plus many repeated-vendor OUIs and occasional `Private` entries.
- **Dependencies:** Consumed by tooling/parsers that perform MAC-vendor lookup from `hwdata`; downstream behavior depends on text parsing quality rather than compiled schema.
- **Integration role:** Acts as a canonical data source in base-system hardware identification workflows (network inventory, diagnostics, UI/vendor labeling).
- **Risks:**  
  - Inconsistent formatting (spacing/case/punctuation, multiline/blank addresses, odd characters like full-width commas).  
  - Partial/fragment boundaries in this chunk (`5288` at start, truncated tail), so chunk-local parsing is unsafe without full-file context.  
  - Possible malformed locality/country lines and historical naming inconsistencies can degrade normalization.  
  - Very large flat text file increases parser cost if repeatedly scanned without indexing.
- **Study notes:**  
  - Parse by OUI line anchors (`(hex)` / `(base 16)`), not by fixed line counts.  
  - Treat address block as optional free text.  
  - Normalize vendor strings conservatively (trim/casefold) but preserve raw values for traceability.  
  - Validate against full-file record boundaries before generating derived indexes or diffs.

### Chunk 20: `chunk-7930b5177460-00020-of-00024`

## `sources/base-system/hwdata/oui.txt` (chunk `20/24`)

- **Purpose**: This chunk is part of the IEEE OUI vendor map used to resolve MAC address prefixes (first 24 bits) to organization names and contact/location metadata.
- **Key structure / “symbols”**:
  - Repeating record pattern:
    - `XX-XX-XX (hex) <Vendor>`
    - `XXXXXX (base 16) <Vendor>`
    - Optional multiline postal address + country code.
  - Special vendor labels appear, including `Private` and `IEEE Registration Authority`.
- **Notable content in this chunk**:
  - Heavy concentration of repeated assignments for large vendors (e.g., Huawei, Apple, Cisco, Samsung, Intel, Espressif, Nokia, TP-Link, Xiaomi, vivo, Sagemcom).
  - Same company appears under naming variants (`HUAWEI TECHNOLOGIES CO.,LTD` vs `Huawei Device Co., Ltd.`), implying normalization challenges.
- **Dependencies**:
  - Upstream dependency on IEEE registration data quality/timeliness.
  - Downstream dependency on parsers that expect this exact text layout (dual prefix lines plus free-form address lines).
- **Integration role**:
  - Data source for MAC-vendor lookup across the base system/hwdata stack; likely consumed by networking/diagnostic tooling via generated or direct lookup tables.
- **Risks / quality issues**:
  - Free-form text inconsistencies (capitalization, punctuation, spacing, typos, odd characters) can break strict parsers.
  - Duplicate semantic entities under different names reduce lookup consistency.
  - Presence of `Private` and authority-owned blocks can yield ambiguous vendor attribution.
- **Study notes**:
  - Treat this as a **data normalization** problem, not code logic.
  - Parser strategy should anchor on OUI lines, tolerate multiline/dirty address text, and canonicalize vendor names separately.
  - For analysis tasks, track both raw vendor string and normalized organization ID to avoid collapsing distinct legal entities incorrectly.

### Chunk 21: `chunk-7930b5177460-00021-of-00024`

## `sources/base-system/hwdata/oui.txt` — Chunk `chunk-7930b5177460-00021-of-00024`

**Purpose**
- This chunk is part of a large IEEE OUI vendor map: 24-bit MAC prefix (`XX-XX-XX`) to organization name, with optional postal address metadata.
- It supports offline MAC-vendor identification.

**Important symbols / format**
- Repeating record pattern:
  - `AA-BB-CC   (hex)   Vendor Name`
  - `AABBCC     (base 16) Vendor Name`
  - Optional multiline address/country lines.
- Key lookup value is the 24-bit OUI (`AABBCC`).
- Special entries appear, e.g. `IEEE Registration Authority`, `Private`.
- This chunk is a **partial view**: first/last records are cut by chunk boundaries.

**Dependencies**
- Data-only file; no executable symbols.
- Consumed by parsers/tools that map MAC prefixes to vendor labels (network inventory, diagnostics, packet analysis, device discovery).

**Integration role**
- Acts as a canonical vendor-prefix dataset under `hwdata`.
- Downstream integrations likely ignore address lines for lookup and keep vendor string as display metadata.

**Risks / quality concerns**
- Not machine-friendly CSV/JSON; multiline free-form addresses and variable spacing make naive parsers brittle.
- Inconsistent capitalization/spelling and occasional encoding/locale artifacts.
- Duplicated vendors across many OUIs are expected; deduping by vendor name alone is incorrect.
- Presence of `Private` / authority entries means not every row is a concrete device manufacturer.
- Chunk boundaries can split records, so chunk-level processing must reassemble with neighboring chunks.

**Study notes**
- For robust parsing: anchor on OUI line patterns (`^[0-9A-F]{2}(-[0-9A-F]{2}){2}` and `^[0-9A-F]{6}\s+\(base 16\)`), treat following indented lines as optional metadata.
- For practical lookup systems: store `OUI -> vendor`, keep address as optional annotation.
- This segment is heavily populated by major networking/mobile vendors (Apple, Cisco, Huawei, Samsung, Xiaomi, TP-Link, Intel), reflecting broad real-world device coverage.

### Chunk 22: `chunk-7930b5177460-00022-of-00024`

### `sources/base-system/hwdata/oui.txt` (CHUNK: `chunk-7930b5177460-00022-of-00024`)

- **Purpose:** This chunk is a vendor OUI registry segment mapping MAC address prefixes to organizations and postal metadata. It is reference data, not executable logic.
- **Important symbols / structure:**
  - OUI in hyphenated hex form: `XX-XX-XX   (hex)`
  - OUI in compact hex form: `XXXXXX     (base 16)`
  - Vendor name line (often repeated for multiple OUIs)
  - Free-form address/city/region/postal/country lines
  - Example pattern repeats heavily for large vendors (Apple, Cisco, Samsung, Nokia, TP-Link, etc.).
- **Configuration/data conventions observed:**
  - Flat text database with fixed-looking label tokens (`(hex)`, `(base 16)`) but variable whitespace.
  - Records are multi-line and not uniformly normalized.
  - Includes special labels like `Private`.
- **Dependencies:** Depends on upstream OUI assignment sources (typically IEEE registration data) and downstream parsers that consume `oui.txt` in `hwdata`.
- **Integration role:** Likely used by network/diagnostic tooling in the base system to resolve MAC prefixes into vendor names for display, inventory, troubleshooting, and telemetry enrichment.
- **Risks / data quality concerns:**
  - Inconsistent formatting, capitalization, punctuation, and occasional encoding artifacts (`&amp;`, accented/garbled text).
  - Some country fields appear surprising or inconsistent with vendor identity (parser should not assume semantic correctness).
  - Possible typos/truncation in addresses and company names.
  - Strict parsers may fail if they assume fixed spacing or perfect line structure.
  - Chunk ends mid-record (`00-17-23 ... Summit Data Communications`), confirming this is a partial view.
- **Study notes:**
  - Parse by OUI marker lines, not by fixed line counts.
  - Treat vendor name as primary key output; treat address block as optional metadata.
  - Normalize whitespace/encoding and tolerate malformed lines.
  - For deduplication/reporting, group by compact OUI (`base 16`) and keep first valid vendor label.

### Chunk 23: `chunk-7930b5177460-00023-of-00024`

### `sources/base-system/hwdata/oui.txt` (chunk `chunk-7930b5177460-00023-of-00024`)

**Purpose**
- This chunk is part of the IEEE OUI/vendor registry text used to map MAC address prefixes to organization names (and often postal metadata).

**Important symbols / structure**
- Repeating 2-line key pattern per entry:
  - `XX-XX-XX   (hex)` (human-friendly OUI)
  - `XXXXXX     (base 16)` (same OUI without dashes)
- Followed by vendor/org name and optional multi-line address/country.
- Includes special-owner entries like `Private` and `IEEE Registration Authority`.
- Contains both legacy and modern assignments, from very old prefixes (e.g., `00-00-00`) to newer ones (Apple, Huawei, Espressif, HPE, etc.).
- Chunk ends mid-record (`D8-94-03 ... Hewlett Packard Enterprise ...`), so this is a partial view.

**Dependencies**
- Data-only file; no code symbols.
- Depends on consumers/parsers in the `hwdata` ecosystem that ingest OUI text format for MAC-vendor lookup.

**Integration role**
- Acts as a canonical lookup source for userland tools/services that display “vendor from MAC”.
- Likely feeds generated lookup artifacts/databases downstream rather than being queried directly at runtime in this raw form.

**Risks**
- Format irregularities: inconsistent spacing, typos, broken lines, mixed casing, occasional missing fields.
- Duplicate vendor names across many prefixes are expected but can confuse simplistic dedupe logic.
- Historical/stale org names and addresses may not reflect current legal entities.
- Parser fragility risk if assumptions are strict (e.g., fixed column widths, always-present address lines).
- Partial chunk boundaries can split records; chunk-level analysis must avoid treating tail/head fragments as corruption.

**Study notes**
- Treat `OUI` as the primary key; vendor/address text is descriptive metadata.
- Parser strategy should be stateful: detect OUI header lines first, then absorb following free-form lines until next OUI.
- Normalize whitespace/casing and tolerate malformed country/address lines.
- Keep a test set covering: `Private` entries, empty address blocks, repeated vendors, and truncated/end-of-file records.

### Chunk 24: `chunk-7930b5177460-00024-of-00024`

### `sources/base-system/hwdata/oui.txt` (chunk `24/24`)

- **Purpose**: This chunk is a data-only tail segment of the IEEE OUI vendor registry mirror used for mapping MAC address prefixes to vendor identities.
- **Data model observed**: Repeating record blocks with:
  - `XX-XX-XX   (hex)` prefix form
  - `XXXXXX     (base 16)` normalized form
  - Vendor/org name
  - Postal address lines + country code
- **Important “symbols”/fields**:
  - OUI prefix keys (3-byte MAC prefix) are the primary lookup key.
  - Vendor string is the primary resolved value.
  - `Private` and `IEEE Registration Authority` entries indicate non-vendor-specific or registry-admin ranges.
- **Dependencies**:
  - No code dependencies inside the file; it is a static dataset.
  - Downstream parsers/tools depend on fixed textual layout and line ordering assumptions.
- **Integration role**:
  - Feeds MAC/OUI enrichment in networking diagnostics, inventory, and hardware identification workflows.
  - This chunk includes dense allocations for recurring vendors (e.g., Commscope, Apple, Huawei, Espressif, Cisco, Samsung), so parser performance and duplicate handling matter.
- **Risks in this chunk**:
  - Inconsistent formatting and punctuation (Unicode commas, odd spacing, mixed capitalization, non-ASCII characters in names/addresses).
  - Potentially stale or reassigned OUIs over time if dataset update cadence lags.
  - Duplicate vendor names with different legal entity spellings can fragment grouping logic.
  - `Private`/registry entries can be misinterpreted as device manufacturers.
- **Study notes**:
  - Treat this as authoritative structured text, not clean CSV.
  - Build parser logic around block boundaries (`(hex)` start) rather than fixed line counts.
  - Normalize whitespace/Unicode and preserve raw source text for traceability.
  - Since this is chunk `24/24`, it likely represents end-of-file behavior and is useful for validating parser EOF handling.

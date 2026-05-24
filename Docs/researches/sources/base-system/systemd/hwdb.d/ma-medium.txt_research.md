# Research: sources/base-system/systemd/hwdb.d/ma-medium.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/hwdb.d/ma-medium.txt`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/ma-medium.txt/chunk-2c54d9e8425d-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/ma-medium.txt/chunk-2c54d9e8425d-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/ma-medium.txt/chunk-2c54d9e8425d-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/ma-medium.txt/chunk-2c54d9e8425d-00004-of-00005_research.md` |
| 5 | 1048576-1222102 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/ma-medium.txt/chunk-2c54d9e8425d-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2c54d9e8425d-00001-of-00005`

### `sources/base-system/systemd/hwdb.d/ma-medium.txt` (CHUNK `chunk-2c54d9e8425d-00001-of-00005`, bytes `0-262144`)

- **Purpose**
  - This chunk is a raw IEEE MA-M/OUI allocation table snapshot: MAC prefix (`OUI`) + subrange (`OUI-28/MA-M range`) mapped to organization and postal address.
  - It appears to serve as source data for vendor identification, rather than executable logic.

- **Important symbols / data shape**
  - Record pattern is columnar text:
    - `XX-XX-XX (hex)` = 24-bit OUI block identifier.
    - `######-###### (base 16)` = allocated MA-M subrange under that OUI.
    - Organization name + multiline address + country code.
  - Same OUI often appears many times with different subranges and organizations.
  - `Private` entries exist (redacted/non-public allocations).
  - Data contains inconsistent formatting (spacing, punctuation, capitalization, occasional malformed lines, mixed-language text).

- **Dependencies**
  - Parsing depends on text-structure assumptions (header lines, `(hex)`/`(base 16)` markers, multiline address continuation).
  - Likely consumed by a build/update script in the systemd hwdb data pipeline (inference from location under `systemd/hwdb.d` and filename family).

- **Integration role**
  - Functions as a large lookup corpus for MAC-vendor attribution used by hardware database generation.
  - Not a runtime code module; value is in completeness/freshness and parseability.

- **Risks / quality concerns**
  - Parser fragility risk due to inconsistent rows, non-ASCII characters, typoed fields, and occasional truncated/odd lines.
  - Duplicate vendor entries across multiple OUIs/ranges and repeated entities (e.g., many `Annapurna labs` ranges) can complicate normalization.
  - Presence of placeholder states (`Select State`, `null`, blanks) indicates source quality drift.
  - Potential stale allocations if not regularly refreshed from upstream IEEE data.

- **Study notes**
  - Treat this as **upstream registry data**; avoid manual edits unless fixing parse-breaking corruption.
  - Validate any parser against edge cases in this chunk: multiline addresses, `Private` records, repeated OUI blocks, and malformed geography fields.
  - For downstream analysis, key normalization targets are OUI, range, org name canonicalization, and country extraction.

### Chunk 2: `chunk-2c54d9e8425d-00002-of-00005`

### `sources/base-system/systemd/hwdb.d/ma-medium.txt` (chunk `chunk-2c54d9e8425d-00002-of-00005`)

- **Purpose:** This chunk is a vendor-assignment data table mapping MAC/OUI-style prefixes to organization names and postal metadata, likely for hardware/vendor identification in `systemd` hwdb flows.
- **Key symbols/config format:** Repeating record pattern of:
  - `XX-XX-XX (hex)` prefix key
  - `000000-FFFFFF (base 16)` subrange key (often `/20`-like blocks such as `000000-0FFFFF`)
  - vendor/legal entity line(s), then address/city/region/postal/country lines.
- **Notable data characteristics:** Many prefixes map to multiple organizations via different subranges; repeated organizations appear across many prefixes/subranges (for example `Annapurna labs`, `Sercomm Corporation.`, `SERNET`), and `Private` blocks exist for reserved/unpublished assignments.
- **Dependencies:** This file is pure data, but depends on strict text parsing conventions used by the hwdb toolchain (`systemd-hwdb`/build scripts) and on consistent line continuation/whitespace handling.
- **Integration role:** Acts as one shard of the repository’s MAC-vendor knowledge base (`ma-medium` scope), merged with sibling hwdb sources to provide runtime lookup/labeling of network device vendors.
- **Risks in this chunk:** Inconsistent spelling/casing, malformed fields (`null`, `Select State`, mixed encodings, odd punctuation), duplicate/overlapping-looking entries, truncated or wrapped address lines, and partial-record boundaries (chunk starts/ends mid-record) can cause parser ambiguity or noisy downstream output.
- **Study notes:** Validate parser behavior on continuation lines and non-ASCII text; verify dedup/precedence rules when same prefix repeats; and cross-check chunk boundaries against full file before making semantic edits, since this excerpt is not record-complete at either end.

### Chunk 3: `chunk-2c54d9e8425d-00003-of-00005`

## `sources/base-system/systemd/hwdb.d/ma-medium.txt` (chunk `2c54d9e8425d-00003-of-00005`)

- **Purpose:** This chunk is a large slice of the IEEE MA-M vendor allocation dataset used for MAC/EUI vendor attribution. It maps assignment prefixes to organization names and postal metadata.
- **Data model / symbols:** Repeating record pattern:
  - `XX-XX-XX (hex)` = 24-bit base prefix namespace.
  - `YYYYYY-YYYYYY (base 16)` = assigned sub-range under that base (typically a 1M-address MA-M window such as `A00000-AFFFFF`).
  - Following indented lines = organization + address/country.
- **Important configuration characteristics:** The file is plain text, order-sensitive, and normalization-sensitive. Multiple records can share the same `XX-XX-XX` with different subranges and different assignees. Some records are explicitly `Private`.
- **Dependencies:** This data depends on upstream IEEE registration content and downstream parsers/generators in the systemd hwdb pipeline (likely consumed to build MAC-vendor lookup entries used by udev/hwdb at runtime).
- **Integration role:** Acts as source-of-truth input for hardware identity enrichment: converting observed MAC prefixes to vendor labels in system diagnostics/device metadata.
- **Risks observed in this chunk:** Encoding and data-quality issues are common (`?` replacement chars, mixed locales, inconsistent punctuation/casing, malformed fields like “Select State”, duplicate entities with variant spellings, truncated/incomplete addresses). Parsers must be robust to malformed lines and repeated prefixes.
- **Study notes:** Treat this as a registry feed, not curated app data. For reliable processing, validate line grammar, preserve full range semantics (do not collapse by OUI only), and design deduplication rules carefully to avoid losing legitimate multi-range assignments. This chunk starts/ends mid-record, so boundary handling is required when reconstructing full-file context.

### Chunk 4: `chunk-2c54d9e8425d-00004-of-00005`

### `sources/base-system/systemd/hwdb.d/ma-medium.txt` (chunk `00004/00005`)
- **Purpose:** This is a data-only MAC vendor mapping segment (IEEE MA-M style allocations) used by systemd hardware database workflows to map MAC address blocks to organization names and postal metadata.
- **Important symbols/format:** Records follow a repeated pair pattern:  
  `XX-XX-XX (hex) <organization>` and a sub-allocation line like `YYYYYY-ZZZZZZ (base 16) <organization>`, then multiline address/country fields.  
  This chunk shows many repeated prefixes with different subranges (e.g., same OUI with multiple `000000-0FFFFF`-style slices), consistent with MA-M subdivision.
- **Configuration/data characteristics:** Pure declarative text; no executable logic. Contains vendor labels, addresses, and country codes (`US`, `CN`, `DE`, etc.), plus `Private` placeholders and many non-ASCII/garbled characters from source encoding.
- **Dependencies:** Depends on systemd hwdb ingestion/compilation tooling (text db -> binary hwdb) and downstream udev/hwdb consumers that perform MAC vendor resolution.
- **Integration role:** Acts as one shard of the medium-size OUI/vendor corpus; this chunk contributes a large portion of real-world vendor mappings that runtime lookup tools rely on.
- **Risks:**  
  1. **Data quality drift:** typos, inconsistent casing, malformed locations, mojibake (`?`, broken Unicode) can reduce trust/display quality.  
  2. **Ambiguity/duplication:** repeated org names across multiple prefixes and repeated prefixes across multiple orgs increase maintenance and conflict risk if ranges overlap.  
  3. **Partial-file context limits:** this chunk starts/ends mid-stream (last record truncated), so boundary integrity must be validated against adjacent chunks.
- **Study notes:**  
  1. Verify exact parser expectations (whitespace tolerance, UTF-8 handling, duplicate key precedence).  
  2. Cross-check how `Private` entries are treated in lookup output.  
  3. Compare with neighboring chunks to confirm no broken record joins at byte boundaries.

### Chunk 5: `chunk-2c54d9e8425d-00005-of-00005`

## `sources/base-system/systemd/hwdb.d/ma-medium.txt` (chunk `00005/00005`)

- **Purpose**: This is raw MA-M (IEEE OUI-28) assignment data used as source material for systemd’s OUI hardware database generation.
- **Important symbols/configuration**:
  - `XX-XX-XX (hex)`: base OUI prefix.
  - `N00000-NFFFFF (base 16)`: MA-M subrange (extends the prefix with a 4-bit block selector plus 20-bit space).
  - Followed by organization name, postal address lines, and country code.
  - Same OUI prefix appears multiple times with different subranges/vendors.
- **Dependencies**:
  - systemd’s hwdb update tooling reads this file during OUI database refresh (not runtime-parsed by udev directly).
  - Generated output feeds `20-OUI.hwdb` entries such as `ID_OUI_FROM_DATABASE=...`, then compiled via `systemd-hwdb update` into `hwdb.bin`.
- **Integration role**:
  - Provides vendor-name resolution for MAC/OUI lookups in the udev/hwdb pipeline, improving device metadata visibility.
- **Risks / quality concerns in this chunk**:
  - Starts mid-record (`.)`), so boundary context is incomplete.
  - Numerous data hygiene issues in-source: inconsistent capitalization, typos, odd placeholders (`Select State`, malformed region strings), HTML entities (`&quot;`), mixed Unicode punctuation.
  - Repeated vendor blocks across multiple OUIs (for example frequent `Annapurna labs`) increase dedupe/merge error risk during updates.
  - At least one visibly sparse record (e.g., near `Mavenir Systems, Inc.`) suggests occasional incomplete address payloads.
- **Study notes**:
  - This is the tail chunk (bytes `1048576-1222102`), heavily populated with newer additions and corrections.
  - For debugging actual runtime behavior, validate the corresponding generated entry in `20-OUI.hwdb` first; this source file is an intermediate import layer.

References:  
- https://fossies.org/linux/systemd/hwdb.d/20-OUI.hwdb  
- https://git.esotericnonsense.com/pub/systemd.git/tree/hwdb/ids-update.pl?id=5efd9f72ca2684ea1e22af5fa8771cd5b0524477  
- https://man.archlinux.org/man/core/systemd/systemd-hwdb.8.en

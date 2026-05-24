## CHUNK Notes: `sources/base-system/systemd/hwdb.d/ma-small.txt` (bytes 0–262144)

### Purpose
This chunk is a **raw MA-S/OUI assignment table**: it maps `(OUI, OUI-36/MA-S range)` pairs to organization identity and postal metadata.  
It is reference data, not executable code.

### Important symbols / data structure
- Header indicates fields:
  - `OUI` (e.g., `8C-1F-64`, `70-B3-D5`, `00-1B-C5`)
  - `OUI-36/MA-S Range` (e.g., `AFA000-AFAFFF`)
  - `Organization` and multiline address/country block
- Entry pattern is consistent:
  1. OUI line with `(hex)` + org name
  2. Range line with `(base 16)` + org name
  3. 0..n address lines
- Contains:
  - Vendor-assigned ranges
  - `Private` placeholders
  - Repeated organizations with multiple ranges (common and expected)
- This chunk is a **partial view** of a very large file.

### Dependencies
- Data depends on an external registration authority dataset format (IEEE-style MA-S export format).
- In repo terms, this file likely depends on **downstream parsing/conversion tooling** to become usable runtime metadata (it is not in direct key/value `.hwdb` rule syntax in this chunk).

### Integration role
- Serves as a **source dataset** for MAC-vendor resolution in the broader hardware database pipeline.
- Likely feeds generation/refresh of system identification data used by Linux userspace tooling (e.g., udev/systemd hardware database workflows).

### Risks / quality concerns
- **Data hygiene drift**: many inconsistent spellings, punctuation, casing, and address formatting.
- **Encoding issues**: mixed Unicode/legacy artifacts (`?`, unusual apostrophes, broken accents) can break strict parsers.
- **Completeness variance**: some entries have missing/blank location components.
- **Operational risk**: stale ranges can mislabel devices if not refreshed from upstream registry.
- **Normalization risk**: duplicate org names under variant spellings can fragment lookup/reporting.

### Study notes
- Treat this file as **authoritative raw input**, not curated canonical names.
- If building parsers:
  - key by `(OUI, range)` first, org text second.
  - allow multiline, sparse, and malformed address blocks.
  - normalize whitespace/Unicode carefully and preserve original raw text for traceability.
- For audits, sample-check:
  - repeated orgs across multiple OUIs/ranges,
  - `Private` entries,
  - malformed country/state fields.

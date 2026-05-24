## `sources/base-system/systemd/hwdb.d/ma-large.txt` (chunk `chunk-e6173c2fbf63-00006-of-00025`)

### Purpose
This chunk is part of the **MA-L (MAC Address Block Large)** registry data: it maps 24-bit OUI prefixes to organizations and postal metadata. In systemd context, it is source data for hardware database vendor resolution.

### Important symbols / data structure
- Record key appears twice per entry:
  - `XX-XX-XX   (hex)` (human-readable OUI)
  - `XXXXXX     (base 16)` (compact hex key)
- Followed by free-form organization/address/country lines (indented).
- No code symbols/functions; this is a structured text dataset.
- Special values like `Private` also appear as valid assignees.

### Dependencies
- Depends on external OUI assignment authority data quality (IEEE RA-style registry format).
- Depends on downstream parsers/generators tolerating:
  - variable spacing,
  - mixed casing,
  - multiline addresses,
  - punctuation/encoding irregularities.

### Integration role
- Acts as an upstream source fragment for generating/maintaining systemd hwdb MAC-vendor mappings.
- Enables vendor attribution in tooling paths that consume hwdb-derived metadata (e.g., device introspection/diagnostics).

### Risks observed in this chunk
- **Format variability**: inconsistent casing/spelling/whitespace (`zte`/`Zitte`, mixed country formatting, occasional typos).
- **Data hygiene issues**: duplicate vendor names across many OUIs (expected), but also inconsistent organization naming variants.
- **Parser fragility risk**: multiline addresses and odd characters (`?`, non-ASCII punctuation, accidental truncation).
- **Chunk-boundary incompleteness**: starts/ends mid-stream, so record completeness must be validated at full-file parse time.

### Study notes
- Treat this as **data**, not logic: verify with schema-style checks before conversion.
- Use a state-machine parser keyed on `(hex)` / `(base 16)` markers, not fixed line counts.
- Normalize organization strings cautiously (for search/reporting), but preserve original values for provenance.

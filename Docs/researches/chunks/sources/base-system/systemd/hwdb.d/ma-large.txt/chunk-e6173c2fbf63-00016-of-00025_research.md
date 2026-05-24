## Chunk Notes: `sources/base-system/systemd/hwdb.d/ma-large.txt` (chunk `chunk-e6173c2fbf63-00016-of-00025`)

### Purpose
This chunk is a **data-only vendor registry segment** for MAC address blocks (MA-L / 24-bit prefixes), mapping prefixes to organization names and postal contact metadata.

### Important symbols / structure
- Repeating record pattern:
  - `XX-XX-XX   (hex)` (human-readable OUI form)
  - `XXXXXX     (base 16)` (compact hex form of same prefix)
  - One or more indented lines with vendor/legal name and address.
- Example record key fields are effectively:
  - `prefix_hex_dashed`
  - `prefix_hex_compact`
  - `organization`
  - `address/country lines`
- No code logic, no key/value properties, no comments beyond embedded contact text.

### Dependencies
- Depends on upstream IEEE-style assignment data format conventions.
- Likely consumed by tooling in the systemd/hwdb pipeline as a source dataset (not executable on its own).

### Integration role
- Acts as a **lookup source** for vendor identification from MAC prefixes in the broader hardware database ecosystem.
- Supports user-space hardware/network identification workflows (indirectly via generated/consuming hwdb artifacts).

### Risks / quality concerns
- **Data hygiene variance** is visible: inconsistent capitalization, punctuation, spacing, postal formats, and occasional malformed/odd address content.
- Frequent duplicates by vendor across many OUIs are expected but make manual review noisy.
- Potential stale or reassigned entries over time if upstream refresh lags.
- Large flat text size increases diff churn and makes manual edits error-prone.

### Study notes
- Treat as **authoritative imported data**, not hand-maintained source code.
- If parsing, use block boundaries (blank lines) and anchor on the dashed/compact prefix pair.
- For analysis/ETL, normalize organization names and country/address fields separately; do not assume strict schema cleanliness.
- Best practice for changes is upstream-data refresh/regeneration, not ad hoc line edits.

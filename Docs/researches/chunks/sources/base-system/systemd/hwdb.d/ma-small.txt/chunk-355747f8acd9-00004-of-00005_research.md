## `sources/base-system/systemd/hwdb.d/ma-small.txt` (chunk `00004-of-00005`)

### Purpose
This chunk is a **data-only vendor assignment table** for MAC address blocks (IEEE MA-S style), mapping address ranges to organization names and postal metadata.

### Important symbols / configuration patterns
- Record pattern is consistent:
  - `XX-XX-XX (hex)` → 24-bit OUI/prefix root.
  - `YYYYYY-YYYYYY (base 16)` → assigned sub-range within that prefix.
  - Following indented lines → vendor/org name and address/country.
- In this chunk, major repeated roots include:
  - `70-B3-D5`
  - `00-1B-C5`
  - `8C-1F-64`
- `Private` entries exist and should be treated as valid labels, not parse errors.
- Repeated vendor names with multiple ranges are common and expected.

### Dependencies
- Depends on the **hwdb ingestion pipeline** (systemd hwdb tooling/parser) rather than runtime code in this file.
- Upstream source quality (IEEE/vendor feed normalization) strongly affects correctness.

### Integration role
- Feeds the built hardware database used for **MAC vendor resolution** in system-level device identification workflows.
- Acts as static lookup content; behavior comes from parser/consumer logic elsewhere.

### Risks / quality concerns observed in this chunk
- Non-uniform text quality: typos, inconsistent capitalization, mixed punctuation, occasional malformed locality/state values (`null`, placeholders, odd spacing).
- Encoding/format oddities: HTML entities (`&quot;`), diacritics, occasional hidden/zero-width-like characters.
- Potential parser fragility if logic assumes strict field cleanliness instead of tolerant line-based parsing.
- Duplicate-looking entries across different prefixes/ranges can be misread as conflicts unless full key is `(OUI + range)`.

### Study notes
- For downstream research, confirm exact parser rules for:
  - continuation lines,
  - non-ASCII/escaped text,
  - incomplete address blocks.
- If dedup/normalization is needed, do it on canonical MAC range keys, not vendor strings.
- Validate whether overlapping ranges are checked during build or accepted as-is.

## `sources/base-system/systemd/hwdb.d/ma-large.txt` (chunk `e6173c2fbf63-00023-of-00025`)

### Purpose
This chunk is a **data-only vendor registry**: it maps MAC/OUI prefixes to organization names and postal metadata. It is part of systemd’s large hardware database source used for network-device vendor identification.

### Important symbols / structure
- Repeating record pattern:
  - `XX-XX-XX   (hex) <ORG>`
  - `XXXXXX     (base 16) <ORG>`
  - Optional multiline address/city/region/country.
- Key lookup token is the **24-bit OUI prefix** (`XX-XX-XX` / `XXXXXX`).
- Content is mostly sorted in descending prefix ranges in this slice (e.g., `FC...` down toward `00-12...`).
- Includes special-value org names like `Private`.

### Dependencies / consumers
- Consumed by systemd hwdb build/lookup flow (not executable by itself).
- Depends on consistent text formatting so downstream parsers can extract prefix→vendor mappings.
- Upstream source appears registry-derived (IEEE-style OUI records), with local packaging/versioning in this repo.

### Integration role
- Feeds OS-level hardware metadata resolution so tools can show vendor names for MAC addresses.
- Acts as a canonical, broad-coverage mapping layer for many vendors (networking, embedded, industrial, consumer electronics).

### Risks and quality concerns seen in this chunk
- **Data hygiene variability**: typos, inconsistent capitalization, malformed locality fields, and mixed country codes.
- **Encoding artifacts**: HTML entities (`&amp;`, `&#39;`), odd Unicode/transliteration, inconsistent punctuation.
- **Potential stale entries**: legacy company names and repeated organizational variants.
- **Ambiguity/duplication**: same company appears under many OUIs and sometimes different naming forms.

### Study notes
- Treat this file as authoritative **lookup data**, not normalized business metadata.
- If building tooling around it, normalize org names/locations separately from prefix parsing.
- Validation focus should be format robustness and duplicate-handling, not perfect address quality.

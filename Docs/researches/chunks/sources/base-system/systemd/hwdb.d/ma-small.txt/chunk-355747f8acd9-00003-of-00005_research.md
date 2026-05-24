## Chunk Notes: `sources/base-system/systemd/hwdb.d/ma-small.txt` (bytes 524288–786432)

### Purpose
This chunk is a **vendor-prefix mapping table** for MAC address identification, using many IEEE MA-S style allocations. It maps address blocks to organization names and postal/contact metadata, so system components can resolve hardware/vendor identity from MACs.

### Important symbols / structure
- Repeating record pattern:
  - `XX-XX-XX (hex)` → shared OUI root.
  - `XXXXXX-XXXXXX (base 16)` → assigned subrange under that root.
  - Following indented lines → org name/address/country.
- Major roots heavily represented in this chunk:
  - `70-B3-D5`
  - `8C-1F-64`
  - `00-1B-C5`
- Includes `Private` assignments (non-public org identity).
- Multiple entries for same company across different ranges are common (expected for multiple allocations).

### Dependencies
- Data-only file; no executable logic in this chunk.
- Consumed downstream by **systemd hwdb/udev lookup pipeline** and tools that surface vendor names from MAC addresses.

### Integration role
- Acts as a normalization source for device identity enrichment.
- Improves readability of inventory/logging/diagnostics by replacing raw prefixes with vendor/org labels.

### Risks / quality concerns observed
- This chunk begins/ends mid-record (partial-view risk while reviewing).
- Noticeable formatting inconsistencies:
  - Mixed capitalization, punctuation, spacing, country/state text.
  - Occasional apparent typos or malformed fields (`null`, odd region strings, misspellings).
- Duplicate org names with variant spellings (e.g., same company styled differently) can complicate name-based analytics.
- Non-ASCII characters appear in names/addresses; parsers must handle UTF-8 safely.

### Study notes
- Treat this as an **authoritative mapping dataset**, not clean business metadata.
- Parsing strategy should key on prefix/range, not company-name normalization.
- Avoid deduplicating by org string alone; preserve one-to-many prefix-to-org mappings.
- For validation tasks, focus on structural integrity (record boundaries/range format) rather than textual polish.

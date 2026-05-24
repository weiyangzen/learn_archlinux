## CHUNK Research Notes — `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `00009/00012`)

### Purpose
This chunk is part of systemd’s OUI hardware database, mapping MAC-address prefixes to vendor names via `ID_OUI_FROM_DATABASE`.  
It is data-only (no executable logic), used to enrich device metadata from network interface MAC addresses.

### Important symbols / configuration
- Match key format: `OUI:<hex-prefix>*`
- Assigned property: `ID_OUI_FROM_DATABASE=<vendor>`
- Prefix lengths vary in this chunk (e.g., classic 24-bit OUI-like prefixes and longer MA-M/MA-S-style prefixes), so matching depends on wildcard prefix semantics rather than fixed-length keys.
- `Private` appears as a legitimate mapped value for some ranges.

### Dependencies
- Consumed by systemd hwdb/udev machinery (compiled hwdb database at build/install/update time).
- Downstream consumers are any tools/services reading udev properties for NIC/device identity.

### Integration role
- Provides vendor attribution for MACs during device discovery.
- Feeds higher-level UX/diagnostics/inventory tooling that displays manufacturer names.
- This chunk continues a very large contiguous vendor mapping region (roughly `8C...` through `9C...` prefixes in this slice).

### Risks / quality concerns
- Data quality issues are visible in this slice: inconsistent naming/casing, punctuation, occasional typos, duplicates, and mixed Unicode/vendor spellings.
- Overlapping prefix lengths can create subtle precedence concerns if not handled with longest-prefix match semantics.
- Chunk starts mid-entry (`...M_DATABASE=Surge Networks, Inc.`), so this partial view cannot validate stanza boundary correctness at the chunk edge.
- Frequent repeated vendors across many prefixes may hide stale/reassigned blocks if upstream data is outdated.

### Study notes
- Treat this file as generated/reference data, not hand-curated logic.
- For correctness review, inspect:
  1. Full-file header/comments for source-of-truth and generation process.
  2. hwdb match precedence rules for variable-length OUI prefixes.
  3. How `ID_OUI_FROM_DATABASE` is consumed in your stack (udev props, logs, inventory UI).

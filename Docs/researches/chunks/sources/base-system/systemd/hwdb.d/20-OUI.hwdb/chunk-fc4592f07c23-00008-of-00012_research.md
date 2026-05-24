## `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `00008/00012`)

### Purpose
- This chunk is part of systemd’s OUI hardware database: it maps MAC-address prefixes to a human-readable vendor/org name.
- Each match rule assigns:
  - `ID_OUI_FROM_DATABASE=<vendor>`.

### Important Symbols / Configuration
- Match format is prefix-based, e.g.:
  - `OUI:70B5E8*` (classic 24-bit OUI style),
  - longer forms like `OUI:8C1F640...*` (more granular MA-M/MA-S style ranges).
- Assigned property is consistently:
  - `ID_OUI_FROM_DATABASE`.
- `Private` values appear for reserved/private blocks.
- Chunk begins and ends mid-stream (e.g., leading `34*`, truncated tail), so this is a partial view rather than a standalone-valid slice.

### Dependencies
- Consumed by systemd hwdb tooling (`systemd-hwdb` compile/update pipeline) and udev hwdb lookup.
- Depends on hwdb parser semantics (`OUI:<hex/glob>` key patterns and property assignment lines).

### Integration Role
- Provides vendor enrichment for MAC-bearing devices during device metadata resolution.
- Supports higher-level tooling (udev properties, diagnostics, inventory, logs, UI labeling) by exposing `ID_OUI_FROM_DATABASE`.

### Risks / Quality Notes
- Data quality risks are mostly catalog-level:
  - duplicate vendor names across many prefixes,
  - inconsistent capitalization/spelling/punctuation,
  - occasional encoding/transliteration artifacts in company names.
- Incorrect or stale mappings would mislabel vendors but should not break device enumeration.
- Because this is generated/list-like data at scale, manual edits are error-prone.

### Study Notes
- Treat this file as authoritative lookup data, not logic.
- For debugging, focus on exact prefix match behavior and wildcard length (24-bit vs longer assignments).
- When validating changes, check compiled hwdb output and a sample MAC lookup path rather than line-by-line manual inspection.

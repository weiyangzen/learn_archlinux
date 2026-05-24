## `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `00007/00012`)

### Purpose
Data-only hardware database segment mapping MAC/OUI prefixes to vendor names via `ID_OUI_FROM_DATABASE`. This chunk is part of systemd’s large OUI lookup table used for vendor attribution from network identifiers.

### Important symbols / configuration
- Match keys follow `OUI:<hex-prefix>*`.
- Value payload is `ID_OUI_FROM_DATABASE=<Vendor Name>`.
- Prefix lengths vary (examples in chunk: `6C94F8*`, `6CDFFB0*`, `70B3D5001*`), indicating mixed assignment granularities (classic OUIs plus longer sub-prefix allocations).
- The `*` wildcard means prefix-style matching, not exact full-MAC matching.
- This chunk appears to start/end mid-record due to chunk boundaries (first and last lines are truncated), so it is a partial view.

### Dependencies
- Consumed by systemd hwdb tooling (`systemd-hwdb`) that compiles text hwdb into binary lookup data.
- Queried by udev/hwdb lookup paths that enrich device properties (especially for network interfaces/devices with MAC-derived identifiers).

### Integration role
- Provides human/vendor attribution for MAC prefixes across the system.
- Feeds downstream diagnostics and inventory workflows (e.g., udev properties surfaced to tooling/logging), not runtime control logic.
- Acts as reference data shared broadly by user-space components that read udev properties.

### Risks / quality concerns
- Very high-volume manual-like data surface: typo/casing inconsistency risk is visible (mixed capitalization, punctuation, spacing, spelling variants).
- Duplicate/repeated vendors under many prefixes are expected, but can hide accidental duplication/errors.
- Some entries are generic (`Private`) or potentially stale; vendor ownership changes over time.
- Any malformed line can affect parsing for nearby entries if syntax is broken.

### Study notes
- Treat this file as authoritative lookup data, not executable logic.
- For deeper validation, inspect file header/comments in earlier chunks for provenance/update method (often generated/imported from IEEE registries).
- If auditing, focus on parser tolerance, malformed/truncated line handling, and update cadence rather than per-vendor semantic correctness.

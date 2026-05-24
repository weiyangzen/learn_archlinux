## `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `fc4592f07c23-00006-of-00012`)

### Purpose
This chunk is a vendor lookup table mapping MAC-address prefixes (`OUI:*`) to human-readable vendor names via `ID_OUI_FROM_DATABASE`. It is data-only and appears to be part of systemd’s hardware database feed for network device identification.

### Important symbols / configuration
- `OUI:<hex-prefix>*`: match key for a MAC prefix.
- `ID_OUI_FROM_DATABASE=<vendor>`: value exported when matched.
- Prefix lengths vary in this chunk (examples: `48E533*`, `4C4BF90*`, `6C4780E*`), implying mixed-granularity allocations.
- Chunk boundaries show partial records:
  - Starts with an orphan value line (`OUI_FROM_DATABASE=...`) indicating prior key is in previous chunk.
  - Ends mid-stream (`OUI:6C93081* ...`), so this is not a complete logical segment.

### Dependencies
- Consumed by systemd hwdb tooling/runtime (inference from file path/name and key format).
- Depends on upstream OUI/vendor assignment data quality.
- Requires hwdb compilation/update workflow to become runtime-effective (inference).

### Integration role
- Enriches detected NIC/device identities with vendor metadata used by userspace diagnostics, inventory, and policy tooling that reads udev/systemd properties.
- Serves as a large static normalization layer between raw MAC prefixes and display/automation-friendly vendor labels.

### Risks
- Data hygiene issues are visible: inconsistent capitalization/punctuation, probable typos, and odd placeholders (`Private`, numeric-like vendor names, unusual strings).
- Duplicate/near-duplicate vendor naming variants can fragment downstream analytics.
- Potential overlap ambiguity across different prefix lengths; correctness depends on match precedence logic in hwdb consumer.
- Because this chunk is partial, local validation must include adjacent chunks/files to avoid false conclusions.

### Study notes
- Treat this as generated/reference data, not hand-maintained business logic.
- When auditing behavior, test specific prefixes that use different prefix lengths to verify “most specific match” behavior.
- Useful follow-up checks:
  - normalize vendor-name variants for reporting pipelines,
  - flag suspicious entries (placeholder names, malformed punctuation),
  - confirm regeneration source and update cadence for this table.

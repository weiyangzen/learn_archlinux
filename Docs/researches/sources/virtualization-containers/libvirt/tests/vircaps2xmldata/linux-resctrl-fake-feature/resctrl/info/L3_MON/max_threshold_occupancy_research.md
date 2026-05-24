# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/L3_MON/max_threshold_occupancy

Source group: `group-030516-31e787f5e683`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/L3_MON/max_threshold_occupancy`

- **Purpose**: Test fixture value for `resctrl` L3 monitoring threshold occupancy capability.
- **Important symbol/config**: `270336` (single numeric scalar; likely interpreted as a hardware/ABI-reported limit).
- **Dependencies**: Consumed by libvirt test code that reads fake `resctrl` filesystem entries under `vircaps2xmldata`.
- **Integration role**: Helps validate capability parsing and XML generation for L3 monitoring attributes.
- **Risks**:
  - Unit ambiguity (bytes vs cache lines) can cause parser/expected-XML mismatch.
  - If parser expects formatting constraints (newline, integer width), fixture edits can silently break tests.
- **Study notes**: Cross-check where this value appears in expected caps XML to confirm exact mapping and units.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/L3_MON/mon_features`

- **Purpose**: Feature list fixture for L3 monitoring (`L3_MON`) capability detection.
- **Important symbols/config**:
  - Known-style entries: `llc_occupancy`, `mbm_total_bytes`, `mbm_local_bytes`
  - Deliberate extra/unknown-style entries: `llc_new_feature`, `llc_unknown_feature`, `mbm_new_feature`, `mbm_unknown_feature`, `ukn_feature`, `fak_feature`, `fake_unknown_feature`
- **Dependencies**: Parsed by libvirt capability code that tokenizes line-based feature names from fake `resctrl`.
- **Integration role**: Exercises both recognized feature handling and forward-compat/ignore behavior for unknown tokens.
- **Risks**:
  - Overly permissive parsing could wrongly advertise unsupported features.
  - Overly strict parsing could regress forward compatibility by rejecting unknown lines.
  - Typos intentionally resemble realistic noise; accidental normalization logic may hide parser defects.
- **Study notes**: Verify expected XML contains only intended recognized features and confirms unknown-feature behavior explicitly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/L3_MON/num_rmids`

- **Purpose**: Fixture for number of RMIDs (Resource Monitoring IDs) exposed by L3 monitoring.
- **Important symbol/config**: `176` (integer capacity-style value).
- **Dependencies**: Read by the same resctrl capability parser as part of L3_MON capability assembly.
- **Integration role**: Validates numeric parsing and propagation of monitoring capacity into generated capabilities output.
- **Risks**:
  - Off-by-one or range-check bugs if parser or XML schema assumes smaller/larger limits.
  - Non-numeric handling paths are not covered by this file (only a valid integer case here).
- **Study notes**: Locate tests that assert RMID count in output; add negative/edge fixtures elsewhere if robustness coverage is needed.


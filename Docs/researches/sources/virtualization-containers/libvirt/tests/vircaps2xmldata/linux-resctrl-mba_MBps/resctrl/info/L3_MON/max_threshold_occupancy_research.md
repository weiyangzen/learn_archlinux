# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3_MON/max_threshold_occupancy

Source group: `group-030523-9733a5ec3801`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3_MON/max_threshold_occupancy`

- **Purpose**: Test-fixture value for the `resctrl` L3 monitoring capability `max_threshold_occupancy`.
- **Important symbol/config**: Single numeric value `229376` (no unit string in file; parser must treat as scalar numeric input).
- **Dependencies**:
  - libvirt test code that reads synthetic `resctrl/info/L3_MON/*` files.
  - Expected Linux `resctrl`-style file layout/content conventions.
- **Integration role**: Contributes one field to capability detection/conversion in `vircaps2xml` tests for the `linux-resctrl-mba_MBps` scenario.
- **Risks**:
  - Unit/semantic ambiguity if parser or test expectations assume a specific unit not encoded in the file.
  - Fragility if upstream kernel/output formatting changes (extra whitespace, different numeric range).
- **Study notes**: Verify where this value is consumed in test assertions and whether normalization/units are applied before XML generation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3_MON/mon_features`

- **Purpose**: Declares available L3 monitoring feature names for this fixture.
- **Important symbol/config**:
  - `llc_occupancy`
  - `mbm_total_bytes`
  - `mbm_local_bytes`
- **Dependencies**:
  - Feature-token parser (newline-delimited list).
  - Mapping logic from kernel feature strings to libvirt capability model/XML.
- **Integration role**: Defines which L3 monitor capabilities should appear in converted caps output for this test case.
- **Risks**:
  - Token mismatch/renaming can silently drop features.
  - Ordering or whitespace handling bugs if parser is strict.
- **Study notes**: Cross-check expected XML for exact presence of all three features and whether unknown tokens are ignored or fatal.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3_MON/num_rmids`

- **Purpose**: Fixture value for number of RMIDs available in L3 monitoring context.
- **Important symbol/config**: Numeric value `128`.
- **Dependencies**:
  - Numeric-file parsing in test harness/capability builder.
  - Any validation logic for minimum/maximum RMID counts.
- **Integration role**: Supplies capacity-related monitor metadata used by `vircaps2xml` conversion tests.
- **Risks**:
  - Edge-case handling may not be covered (e.g., very low/high RMID counts, invalid values).
  - Parsing assumptions around trailing newline/format.
- **Study notes**: Locate assertion path that consumes RMID count to confirm whether it affects exposed caps directly or only internal validation.


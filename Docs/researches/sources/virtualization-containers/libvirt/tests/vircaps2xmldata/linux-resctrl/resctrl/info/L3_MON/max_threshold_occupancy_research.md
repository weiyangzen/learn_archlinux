# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/L3_MON/max_threshold_occupancy

Source group: `group-030891-2b04c44285a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/L3_MON/max_threshold_occupancy`

- **Purpose**: Test-fixture value for the resctrl `L3_MON` info file `max_threshold_occupancy`.
- **Important symbol/config**: Contains a single scalar `270336` (newline-terminated), representing the kernel-exposed maximum occupancy threshold for this mocked environment.
- **Dependencies**: Consumed by libvirt test logic that reads a synthetic resctrl filesystem tree; depends on filename/path matching Linux resctrl layout.
- **Integration role**: Helps shape expected capability output in `vircaps2xml` tests when L3 monitoring is present.
- **Risks**: If parser assumptions (numeric format, units, newline handling) change, this fixture may silently drift from real-kernel behavior.
- **Study notes**: Confirm how libvirt maps this field into capabilities XML and whether it treats the value as raw numeric vs unit-aware.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/L3_MON/mon_features`

- **Purpose**: Declares available L3 monitoring feature names in the mocked resctrl info tree.
- **Important symbols/config**:
  - `llc_occupancy`
  - `mbm_total_bytes`
  - `mbm_local_bytes`
- **Dependencies**: Parsed as line-delimited feature tokens; relies on kernel-style naming used by resctrl.
- **Integration role**: Drives which monitoring capabilities libvirt advertises during test conversion (`vircaps2xml`), especially occupancy and memory-bandwidth monitoring.
- **Risks**: Feature list is kernel-version sensitive; missing/extra tokens can cause capability mismatches or brittle golden outputs.
- **Study notes**: Check whether libvirt preserves ordering, deduplicates features, and how unknown feature strings are handled.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/L3_MON/num_rmids`

- **Purpose**: Fixture for the number of available RMIDs (Resource Monitoring IDs) in L3 monitoring.
- **Important symbol/config**: Single integer `176`, newline-terminated.
- **Dependencies**: Read by resctrl capability parsing code; tied to expected Linux info-file format.
- **Integration role**: Influences modeled monitoring capacity in generated capabilities data.
- **Risks**: Hard-coded capacity can become unrealistic across platforms; parser edge cases (non-integer/large values) are not covered by this one sample.
- **Study notes**: Useful to pair with negative/edge fixtures (e.g., `0`, malformed text) to validate parser robustness.


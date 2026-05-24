# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/L3/min_cbm_bits

Source group: `group-030890-d4745b0d6221`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/L3/cbm_mask`

- **Purpose**: Test fixture value for Linux `resctrl` L3 cache allocation capability (`cbm_mask`).
- **Important symbol/config**: `fffff` (hex mask). This represents the allowed L3 cache bitmask exposed to the parser.
- **Dependencies**: Consumed by libvirt test logic that reads simulated `resctrl/info/L3/*` files (likely capability-to-XML conversion tests).
- **Integration role**: Defines the L3 CAT mask boundary used when generating/validating capabilities output in `vircaps2xml` tests.
- **Risks**:  
  - Fixture may be too specific (mask width fixed to this value), reducing coverage for other hardware shapes.  
  - If parser behavior changes around hex formatting/width, this single value may not catch regressions.
- **Study notes**: Verify where `cbm_mask` is parsed and how mask length/bit-count are represented in expected XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/L3/min_cbm_bits`

- **Purpose**: Fixture for minimum number of cache bits required in an L3 CBM assignment.
- **Important symbol/config**: `2`.
- **Dependencies**: Read together with `cbm_mask` and other `info/L3` files by test-side capability parsing.
- **Integration role**: Constrains valid CBM granularity in the generated capability model.
- **Risks**:  
  - Single minimal value may not exercise validation edge cases (e.g., higher minimums).  
  - Parser assumptions about numeric format (plain decimal text) could be under-tested.
- **Study notes**: Check whether test expectations enforce this field explicitly or only implicitly through derived capability output.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/L3/num_closids`

- **Purpose**: Fixture for number of available CLOSIDs at L3 in `resctrl`.
- **Important symbol/config**: `4`.
- **Dependencies**: Used with other L3 capability files to model CAT resource partitioning limits.
- **Integration role**: Drives the reported allocation-class capacity in virtualization capability conversion tests.
- **Risks**:  
  - Low fixed value may miss behavior at larger CLOSID counts.  
  - If code merges per-resource CLOSID limits, mismatches with other fixture directories could cause subtle test drift.
- **Study notes**: Inspect how this value influences final XML fields and whether boundary checks exist for `0/1/high` CLOSID scenarios.


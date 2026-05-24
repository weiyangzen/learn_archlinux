# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/info/L3DATA/min_cbm_bits

Source group: `group-030509-9f40586daf1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/info/L3DATA/cbm_mask`

- **Purpose**: Test fixture value representing the `resctrl` L3 Data Cache Bit Mask (CBM) capability for CDP mode.
- **Important symbols/configuration**:  
  - Value: `fffff` (hex mask with 20 bits set).
- **Dependencies**: Consumed by libvirt test logic that reads synthetic `resctrl/info/L3DATA/*` files when generating/parsing capabilities XML (`vircaps2xml` test path).
- **Integration role**: Defines the maximum allocatable L3DATA mask width for this fixture; paired with `min_cbm_bits` and `num_closids` to model cache allocation capabilities.
- **Risks/edge cases**:
  - If parser expects formatting differences (prefix `0x`, uppercase/lowercase), fixture strictness may hide compatibility issues.
  - Mask width assumptions (20 bits here) may not reflect all hardware layouts.
- **Study notes**: Verify how libvirt converts this string into internal bitmask structures and whether validation checks coherence with `min_cbm_bits`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/info/L3DATA/min_cbm_bits`

- **Purpose**: Fixture value for minimum contiguous bits required in an L3DATA CBM.
- **Important symbols/configuration**:  
  - Value: `1`.
- **Dependencies**: Read alongside `cbm_mask` to describe CAT/CDP constraints in the emulated `resctrl` capability set.
- **Integration role**: Represents the least restrictive granularity (single-bit minimum) for mask validity in this test scenario.
- **Risks/edge cases**:
  - Extremely permissive minimum (`1`) may not exercise stricter validation paths.
  - Potential mismatch risk if future fixture edits change mask semantics but not this field.
- **Study notes**: Check whether tests assert minimum-bit constraints explicitly or only passively include them in generated XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/info/L3DATA/num_closids`

- **Purpose**: Fixture value for number of Class of Service IDs (CLOSIDs) available for L3DATA allocation.
- **Important symbols/configuration**:  
  - Value: `8`.
- **Dependencies**: Used with other `L3DATA` info files to model allocatable classes in the fake `resctrl` tree.
- **Integration role**: Establishes capacity of distinct cache allocation classes in this test environment, influencing capability output and potential scheduling/allocation logic tests.
- **Risks/edge cases**:
  - Fixed low count may not cover high-CLOSID hardware behavior.
  - Off-by-one interpretation risk (total count vs max index) depends on parser implementation.
- **Study notes**: Trace whether libvirt stores this as raw count or derives index ranges, and confirm XML output preserves intended semantics.


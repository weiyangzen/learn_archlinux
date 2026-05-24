# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/L3/min_cbm_bits

Source group: `group-030515-2cf5d3095b74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/L3/cbm_mask`

- **Purpose**: Fake `resctrl` L3 capability value for tests; represents the cache bitmask width/shape exposed by the kernel interface.
- **Important symbol/config**: `fffff` (hex mask). Indicates 20 contiguous capacity bits are available in this synthetic setup.
- **Dependencies**: Consumed by libvirt test logic that reads `resctrl/info/L3/*` files (sysfs-style parsing path).
- **Integration role**: Helps `vircaps2xml`-related tests validate capability detection/serialization for L3 CAT-like features.
- **Risks**:  
  - If parser expectations change (hex formatting, newline handling), this fixture may silently become invalid.  
  - If other fixture files assume a different mask width, cross-file inconsistency can skew test meaning.
- **Study notes**: Compare with expected XML output in the same test suite to confirm how mask width is surfaced.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/L3/min_cbm_bits`

- **Purpose**: Provides minimum contiguous bits allowed for an L3 CBM in the fake `resctrl` tree.
- **Important symbol/config**: `2` (minimum 2 bits).
- **Dependencies**: Parsed together with `cbm_mask` and `num_closids` by capability discovery code.
- **Integration role**: Constrains valid cache allocation granularity in test scenarios.
- **Risks**:  
  - Too-small/too-large values relative to `cbm_mask` can make fixture unrealistic or conflict with validation logic.  
  - Numeric parsing edge cases (string vs int, whitespace) can affect portability of tests.
- **Study notes**: Check whether libvirt enforces minimum-bit validation during capability ingestion or later during allocation checks.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/L3/num_closids`

- **Purpose**: Defines number of Class of Service IDs available for L3 in this fake environment.
- **Important symbol/config**: `4` (four CLOS IDs).
- **Dependencies**: Interpreted by the same resctrl capability parser; semantically linked to allocation capacity tests.
- **Integration role**: Sets upper bound for class-based resource partitions represented in generated capabilities.
- **Risks**:  
  - Mismatch with test expectations for number of classes can cause brittle failures.  
  - Low value may hide scaling issues; high value may expose untested code paths.
- **Study notes**: Validate where this number appears in output XML/cap structures and whether tests cover boundary values (`1`, max-like values).


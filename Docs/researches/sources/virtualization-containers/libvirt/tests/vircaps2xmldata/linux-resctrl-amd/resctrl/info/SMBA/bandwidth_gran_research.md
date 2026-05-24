# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/SMBA/bandwidth_gran

Source group: `group-030043-87fad2defe3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/SMBA/bandwidth_gran`

- **Purpose**: Test fixture value for AMD `resctrl` SMBA capability describing bandwidth step size.
- **Important symbol/config**: `bandwidth_gran = 1`.
- **Dependencies**: Read by libvirt `vircaps2xml` test input loader that emulates `/sys/fs/resctrl/info/SMBA/*`.
- **Integration role**: Contributes to generated capabilities XML; indicates the smallest programmable increment in this fixture.
- **Risks**: Unit/meaning is not self-described in-file; parser assumptions (percent vs abstract units) can silently skew capability interpretation.
- **Study notes**: Verify against kernel `resctrl` docs and expected XML for this test case to confirm how `1` is encoded/output.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/SMBA/delay_linear`

- **Purpose**: Fixture flag for whether SMBA delay behavior is linear.
- **Important symbol/config**: `delay_linear = 0`.
- **Dependencies**: Consumed by the same test-path parser mapping SMBA sysfs attributes into libvirt capability structures.
- **Integration role**: Affects how capability metadata is represented (linear vs non-linear behavior indicator).
- **Risks**: Boolean-like flag encoded as plain text numeric; mishandling truthy/falsey parsing could invert semantics.
- **Study notes**: Check expected test XML to confirm `0` maps to the intended capability flag and not omitted/defaulted.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/SMBA/min_bandwidth`

- **Purpose**: Fixture value for minimum SMBA bandwidth setting.
- **Important symbol/config**: `min_bandwidth = 0`.
- **Dependencies**: Parsed from synthetic sysfs tree by `vircaps2xml` test harness.
- **Integration role**: Defines lower bound exposed in generated capability data for this AMD scenario.
- **Risks**: `0` can mean “no minimum,” “unsupported,” or literal zero depending on parser/spec interpretation.
- **Study notes**: Confirm expected XML and parser logic for sentinel-vs-literal handling of zero minima.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/SMBA/num_closids`

- **Purpose**: Fixture value for number of available CLOS IDs in SMBA.
- **Important symbol/config**: `num_closids = 16`.
- **Dependencies**: Used by capability parsing code that sizes/advertises class-of-service capacity.
- **Integration role**: Determines how many allocation classes libvirt reports for this resource control feature set.
- **Risks**: Off-by-one or max-limit assumptions in consumers can cause incorrect schedulability/resource partitioning metadata.
- **Study notes**: Cross-check with related fixture files (`MBA`, cache allocation classes) to ensure consistent platform profile.


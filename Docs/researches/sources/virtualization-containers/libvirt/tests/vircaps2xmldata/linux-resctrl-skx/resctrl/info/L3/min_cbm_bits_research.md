# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/resctrl/info/L3/min_cbm_bits

Source group: `group-030882-8c74c4bf9a4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/resctrl/info/L3/cbm_mask`

- **Purpose**: Test-fixture value representing the L3 Cache Bit Mask capability exposed by Linux `resctrl`.
- **Important symbol/config**: `7ff` (hex) — an 11-bit mask (`0b11111111111`), indicating which LLC cache ways are maskable.
- **Dependencies**: Consumed by libvirt test logic that reads synthetic `resctrl` filesystem data for capability-to-XML conversion (`vircaps2xml` test path).
- **Integration role**: Helps emulate Skylake-X (`skx`) L3 CAT capabilities in unit/integration tests.
- **Risks**: If kernel/hardware semantics or expected mask width change, this static value can cause false confidence or brittle expectations.
- **Study notes**: Cross-check with sibling fixture values (`min_cbm_bits`, `num_closids`) and expected XML output to confirm parser interpretation of hex mask width.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/resctrl/info/L3/min_cbm_bits`

- **Purpose**: Fixture for minimum CBM granularity supported by L3 CAT in `resctrl`.
- **Important symbol/config**: `1` — minimum number of bits required in a valid CBM.
- **Dependencies**: Used by the same capability-reading/parsing path as other `resctrl/info/L3/*` files.
- **Integration role**: Defines lowest allocation granularity in the emulated platform profile used by the test.
- **Risks**: Overly permissive minimum (`1`) may not reflect all platforms; tests may miss validation edge cases for stricter hardware.
- **Study notes**: Compare against parser validation rules for CBM contiguity/bit-count constraints in libvirt capability code.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/resctrl/info/L3/num_closids`

- **Purpose**: Fixture for number of Class of Service IDs available for L3 resource control.
- **Important symbol/config**: `16` — maximum number of CLOS IDs the test platform advertises.
- **Dependencies**: Read together with other L3 capability fields during test capability synthesis.
- **Integration role**: Influences how libvirt models/exports cache allocation capacity in generated capabilities XML.
- **Risks**: Hardcoded capacity can diverge from newer kernels/platforms, reducing realism of virtualization capability tests.
- **Study notes**: Validate whether downstream XML assertions explicitly depend on `16` and whether other test datasets cover smaller/larger CLOSID counts.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/MB/bandwidth_gran

Source group: `group-030892-47521e2251a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/MB/bandwidth_gran](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/MB/bandwidth_gran)
- Purpose: Test fixture leaf file representing Linux `resctrl` Memory Bandwidth (`MB`) granularity.
- Important symbol/configuration: Value is `10`, likely the bandwidth step unit used when programming MB control values.
- Dependencies: Consumed by libvirt test code that reads a mocked `resctrl` filesystem tree under `vircaps2xmldata`.
- Integration role: Helps `vircaps2xml` tests verify MB capability parsing and XML emission from host-like `resctrl` metadata.
- Risks: Semantics are implicit; without unit/context in-file, maintainers can misread what `10` means. Hardcoded value can drift from evolving kernel expectations.
- Study notes: Cross-check parser expectations for `bandwidth_gran` type/range and how this maps into generated capability XML fields.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/MB/min_bandwidth](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/MB/min_bandwidth)
- Purpose: Test fixture file for minimum assignable MB value in mocked `resctrl` MB info.
- Important symbol/configuration: Value is `10`, indicating the lower bound accepted by MB control logic in this fixture.
- Dependencies: Read by libvirt’s capability-detection/parsing path during `vircaps2xml` test execution.
- Integration role: Ensures minimum-bandwidth constraints are reflected correctly when converting host capabilities to XML.
- Risks: No explicit units or comments; interpretation depends on kernel `resctrl` conventions and parser assumptions.
- Study notes: Verify whether tests assert this exact number in output or only validate presence/parseability of the field.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/MB/num_closids](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/info/MB/num_closids)
- Purpose: Fixture file defining available `CLOSID` count for MB resource control in mocked `resctrl`.
- Important symbol/configuration: Value is `4`, representing maximum class-of-service IDs available in this test scenario.
- Dependencies: Parsed by libvirt test-side `resctrl` capability reader.
- Integration role: Drives capability limits in generated XML, affecting how many MB control classes libvirt reports as supported.
- Risks: Small static count may underrepresent modern platforms; tests can become narrow and miss scaling/edge behavior.
- Study notes: Compare with sibling fixtures for other resources (for example CAT/L3) to confirm consistency of CLOSID modeling across subsystems.


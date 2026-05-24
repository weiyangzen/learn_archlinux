# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/present

Source group: `group-031962-1e1430065760`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/online`

- **Purpose**: Test fixture for Linux CPU topology parsing in libvirt host CPU data tests; models CPUs currently online.
- **Observed content**: `0-4,6`  
  - Online CPUs are `0,1,2,3,4,6`.
  - CPU `5` is intentionally absent from online set.
- **Important symbols/configuration**: Uses Linux cpulist range syntax (`a-b,c`) as exposed by sysfs-style CPU mask files.
- **Dependencies**: Consumed by test logic that parses cpulist text (likely alongside `present`, `possible`, etc. in the same fixture tree).
- **Integration role**: Enables validation of behavior when a CPU is physically present but offline (cross-check with `present` below).
- **Risks**:
  - Parser bugs around mixed range/list syntax.
  - Off-by-one or normalization issues when comparing online vs present masks.
- **Study notes**:
  - This fixture encodes a nontrivial state: not all present CPUs are online.
  - Good case to verify handling of sparse online masks.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/present`

- **Purpose**: Companion test fixture listing CPUs present in the system.
- **Observed content**: `0-7`  
  - Present CPUs are `0` through `7`.
- **Important symbols/configuration**: Same Linux cpulist syntax; contiguous range.
- **Dependencies**: Interpreted together with `online` to derive offline-present CPUs.
- **Integration role**: Baseline topology extent for the fixture; defines total present CPU domain against which online state is compared.
- **Risks**:
  - If tests assume `present == online`, this fixture should expose that incorrect assumption.
  - Potential mismatch handling when building vCPU pinning/host capability views.
- **Study notes**:
  - Combined with `online`, this implies CPUs `5` and `7` are present but offline in this scenario.
  - Useful for validating host CPU discovery under partial availability.


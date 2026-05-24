# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/kernel_max

Source group: `group-030979-1ad7c189565e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/kernel_max`

- **Purpose**: Test fixture for Linux CPU topology parsing; represents `/sys/devices/system/cpu/kernel_max`.
- **Important value/config**: `2047` indicates kernel CPU index ceiling (max possible CPU ID), not necessarily physically present/online CPUs.
- **Dependencies**: Consumed by libvirt test code that emulates sysfs CPU state for `virhostcpudata` logic.
- **Integration role**: Provides an upper-bound input used alongside `present` and `online` to validate handling of sparse/high CPU IDs and deconfigured CPUs.
- **Risks**: If code assumes `kernel_max` implies contiguous actual CPUs, it can over-allocate or miscount.
- **Study notes**: Verify parser/logic distinguishes:
  - max index capacity (`kernel_max`)
  - physically present set (`present`)
  - currently online subset (`online`)

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/online`

- **Purpose**: Fixture for `/sys/devices/system/cpu/online` in a deconfigured/sparse topology scenario.
- **Important value/config**: `16,24,40,48,72,104,112,120,128,136` (explicit sparse list; only 10 CPUs online).
- **Dependencies**: Parsed by libvirt CPU range/list parser used in host CPU discovery tests.
- **Integration role**: Exercises non-contiguous online masks and ensures online CPUs are treated as subset of present CPUs.
- **Risks**: Bugs in comma-list parsing, sparse-set iteration, or assumptions about dense ranges can break correctness.
- **Study notes**: Cross-check each listed CPU ID exists in `present`; this fixture does so.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/present`

- **Purpose**: Fixture for `/sys/devices/system/cpu/present`; models CPUs physically present/known to kernel.
- **Important value/config**: `16-31,40-55,72-79,104-143` (multiple disjoint ranges, intentionally sparse and offset from CPU0).
- **Dependencies**: Same range parser as `online`; likely shared utilities for bitmap/set conversion.
- **Integration role**: Validates handling of deconfigured/absent low-numbered CPUs and disjoint CPU blocks when building host CPU maps.
- **Risks**: Range expansion and boundary handling errors (off-by-one, merging mistakes) may produce incorrect counts or masks.
- **Study notes**:
  - `online` is a strict sparse subset of these ranges.
  - Combined with `kernel_max=2047`, fixture checks separation of “possible index space” vs “actually present CPUs.”


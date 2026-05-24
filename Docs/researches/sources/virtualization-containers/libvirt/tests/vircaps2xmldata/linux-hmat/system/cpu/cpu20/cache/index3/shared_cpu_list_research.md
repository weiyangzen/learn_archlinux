# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/cache/index3/shared_cpu_list

Source group: `group-029973-8b6f4ceee1a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/cache/index3/id`

- **Purpose**: Provides cache ID value for `cpu20` at cache `index3` in a Linux sysfs-style test fixture.
- **Important symbol/config**: Value is `20` (cache identifier).
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) under the same `index3`.
- **Integration role**: Used by libvirt test input parsing (`vircaps2xmldata`) to build CPU/cache topology in generated capabilities XML/HMAT-related output.
- **Risks**: If `id` does not align with other CPUs’ shared cache records, topology reconstruction may be inconsistent.
- **Study notes**: Verify whether cache ID `20` is unique or intentionally repeated across CPUs sharing this cache in the broader fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/cache/index3/level`

- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Important symbol/config**: Value is `3` (L3 cache level).
- **Dependencies**: Must be coherent with `type=Unified` and `size=16384K`; parsed with other index3 files.
- **Integration role**: Drives emitted cache-level metadata in test-generated XML.
- **Risks**: Wrong level value would misclassify cache hierarchy and could break expectations in topology-sensitive tests.
- **Study notes**: Cross-check other `index*` entries for `cpu20` to ensure level ordering (L1/L2/L3) is internally consistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/cache/index3/shared_cpu_list`

- **Purpose**: Declares which logical CPUs share this cache.
- **Important symbol/config**: Value is `20` (only CPU 20 listed).
- **Dependencies**: Semantically tied to cache sharing model and potentially related `id` usage across CPUs.
- **Integration role**: Influences how libvirt infers cache sharing domains when converting host-like data to XML.
- **Risks**: A single-CPU list for L3 may be intentional in fixture data, but could also indicate incomplete sharing topology if mismatched elsewhere.
- **Study notes**: Compare with other CPUs’ `index3/shared_cpu_list` to confirm whether this fixture models private-per-CPU L3 or a truncated snapshot.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/cache/index3/size`

- **Purpose**: Provides cache capacity for this cache record.
- **Important symbol/config**: Value is `16384K` (16 MiB).
- **Dependencies**: Interpreted with `level=3` and `type=Unified`; parser must handle `K` suffix format.
- **Integration role**: Feeds size fields in generated capabilities/cache XML nodes.
- **Risks**: Unit parsing errors (`K` vs KiB assumptions) can cause incorrect emitted cache sizes and test failures.
- **Study notes**: Validate expected normalization in libvirt output (raw string vs converted numeric bytes).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/cache/index3/type`

- **Purpose**: Specifies cache class/type.
- **Important symbol/config**: Value is `Unified`.
- **Dependencies**: Should align with L3 semantics and size/share metadata in neighboring files.
- **Integration role**: Determines cache-type annotation in parsed topology output.
- **Risks**: Type mismatches (e.g., `Data`/`Instruction` vs `Unified`) alter capability modeling and may invalidate expected XML baselines.
- **Study notes**: Confirm exact enum/string mapping used by libvirt test parser for `Unified` to avoid case/format regressions.


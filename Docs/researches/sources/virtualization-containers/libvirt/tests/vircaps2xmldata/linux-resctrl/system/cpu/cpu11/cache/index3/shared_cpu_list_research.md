# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index3/shared_cpu_list

Source group: `group-030917-9ea46b83b82a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index3/id`
- **Purpose**: Test-fixture sysfs leaf for cache instance identifier under `cpu11/cache/index3`.
- **Important symbol/config**: Value `1` (cache ID).
- **Dependencies**: Interpreted alongside sibling cache attributes (`level`, `type`, `shared_*`, `size`) to model one shared cache domain.
- **Integration role**: Helps `vircaps2xml` test logic group CPUs by cache ID/domain, not just per-CPU paths.
- **Risks**: If ID semantics differ across kernels/platforms, grouping assumptions in tests can become brittle.
- **Study notes**: Compare with other CPUs’ `index3/id` in this fixture to confirm domain sharing behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index3/level`
- **Purpose**: Declares cache hierarchy level for this cache index.
- **Important symbol/config**: Value `3` (L3 cache).
- **Dependencies**: Must align with `index3` directory intent and with `type=Unified`, `size`, and shared CPU topology.
- **Integration role**: Drives capability output that distinguishes L1/L2/L3 cache properties.
- **Risks**: Mismatch between directory index and level could hide parser bugs or create misleading fixture data.
- **Study notes**: Validate whether test code keys on `level` explicitly or relies on index naming.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU set sharing this cache instance.
- **Important symbol/config**: Value `6-11`.
- **Dependencies**: Should correspond to `shared_cpu_map=fc0` and same `id` across listed CPUs.
- **Integration role**: Used by topology/capability parsing to build shared-cache relationships.
- **Risks**: Range parsing edge cases (`a-b`, commas, sparse sets) are common failure points; this fixture only covers a contiguous range.
- **Study notes**: Good anchor case for verifying list-to-bitmask consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: Value `fc0` (hex mask).
- **Dependencies**: Must match `shared_cpu_list`; `0xfc0` is consistent with CPUs 6–11 set.
- **Integration role**: Exercises parser paths that consume kernel cpumap format instead of list format.
- **Risks**: Hex width/endianness/uppercase handling bugs; silent divergence from `shared_cpu_list` can mask issues if only one field is trusted.
- **Study notes**: Check whether libvirt prefers list or map when both are present.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index3/size`
- **Purpose**: Cache capacity attribute for this shared cache.
- **Important symbol/config**: Value `15360K` (15 MiB nominal).
- **Dependencies**: Parsed with unit suffix; should be coherent with shared domain size expectations for CPUs 6–11.
- **Integration role**: Feeds capability XML cache size reporting and normalization.
- **Risks**: Unit parsing (`K` vs KiB) and integer conversion are common pitfalls.
- **Study notes**: Verify whether output preserves original unit or converts to bytes/KiB.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index3/type`
- **Purpose**: Identifies cache function/class.
- **Important symbol/config**: Value `Unified`.
- **Dependencies**: Works with `level=3`; unified L3 is typical and affects classification logic.
- **Integration role**: Ensures capability generation labels cache type correctly (vs `Data`/`Instruction`).
- **Risks**: Case-sensitive string matching or unsupported enum values can break parsing.
- **Study notes**: Confirm test coverage includes non-`Unified` types elsewhere to avoid overfitting parser logic.


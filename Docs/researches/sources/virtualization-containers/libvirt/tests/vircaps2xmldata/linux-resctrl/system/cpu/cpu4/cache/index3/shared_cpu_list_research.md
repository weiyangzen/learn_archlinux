# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index3/shared_cpu_list

Source group: `group-030935-8004f24edc25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index3/id`
- **Purpose**: Test-fixture value for cache `id` in a sysfs-like CPU cache tree used by `vircaps2xmldata` tests.
- **Important symbol/config**: `0` (cache identifier).
- **Dependencies**: Consumed together with sibling cache attributes (`level`, `type`, sharing fields, `size`) by test parsing logic.
- **Integration role**: Helps validate that libvirt reads and serializes cache identity consistently for CPU4/index3.
- **Risks**: If `id` semantics differ across kernels/platforms, hardcoded fixture expectations may become brittle.
- **Study notes**: Confirm how parser uses `id` (display-only vs topology grouping key).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index3/level`
- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Important symbol/config**: `3` (L3 cache).
- **Dependencies**: Interpreted with `type` and sharing fields to model topology.
- **Integration role**: Supports capability XML generation that reflects cache level correctly.
- **Risks**: Incorrect numeric parsing or level mapping would misrepresent host cache hierarchy.
- **Study notes**: Verify expected XML node/attribute for L3 in related golden outputs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU set sharing this cache.
- **Important symbol/config**: `0-5`.
- **Dependencies**: Should align with `shared_cpu_map`.
- **Integration role**: Tests parser handling of list-form CPU masks for shared cache scope.
- **Risks**: Range parsing bugs (`0-5`) can cause wrong cache-sharing topology.
- **Study notes**: Cross-check parser precedence if both list and map are available.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask-form CPU sharing map for the same cache.
- **Important symbol/config**: `03f` (hex mask corresponding to CPUs 0–5).
- **Dependencies**: Must be consistent with `shared_cpu_list`.
- **Integration role**: Validates mask parsing path and potential list/map normalization.
- **Risks**: Hex parsing or endian/format assumptions could desync topology interpretation.
- **Study notes**: Check whether test code compares canonicalized CPU sets rather than raw strings.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index3/size`
- **Purpose**: Cache capacity fixture for this cache index.
- **Important symbol/config**: `15360K`.
- **Dependencies**: Parsed with unit suffix handling (`K`).
- **Integration role**: Ensures XML output or internal model reflects cache size from sysfs text.
- **Risks**: Unit conversion/normalization errors (KiB vs KB assumptions) may cause subtle mismatches.
- **Study notes**: Verify exact expected unit representation in generated XML/tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index3/type`
- **Purpose**: Cache type classification for this entry.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Interpreted with `level` to characterize L3 behavior.
- **Integration role**: Confirms type-string parsing and downstream serialization for cache descriptors.
- **Risks**: Case-sensitivity or enum-mapping issues could break cross-platform fixtures.
- **Study notes**: Review accepted type vocabulary in parser (`Data`, `Instruction`, `Unified`).


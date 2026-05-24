# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index0/shared_cpu_list

Source group: `group-030944-13149c8fb57f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index0/id`
- **Purpose**: Fixture value for sysfs cache `id` of CPU6 cache `index0`.
- **Important symbol/config**: Value `8` (cache identifier used to correlate shared caches across CPUs).
- **Dependencies**: Consumed with sibling cache files (`level`, `type`, `shared_cpu_*`, `size`) by libvirt test parsers.
- **Integration role**: Helps vircaps/resctrl test logic group cache instances correctly in generated capabilities XML.
- **Risks**: If `id` disagrees with `shared_cpu_list/map`, parser behavior may diverge from expected topology.
- **Study notes**: Track whether libvirt treats `id` as global/package-local and how collisions are handled.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index0/level`
- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/config**: Value `1` (L1 cache).
- **Dependencies**: Interpreted alongside `type=Data` and `size=32K`.
- **Integration role**: Drives capability modeling of per-level caches (L1 vs L2/L3) in test output.
- **Risks**: Wrong level would misclassify cache and affect scheduling/topology assumptions in downstream XML.
- **Study notes**: Verify expected XML distinguishes L1D from other levels for this fixture set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index0/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing list for this cache.
- **Important symbol/config**: Value `6` (only CPU6 shares this cache).
- **Dependencies**: Must align with `shared_cpu_map=040` and cache `id`.
- **Integration role**: Indicates this L1D is private to core/thread context represented by CPU6 in fixture.
- **Risks**: List/map inconsistency can expose parser edge cases or create false test failures.
- **Study notes**: Check parser precedence if list and map disagree.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index0/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: Value `040` (hex cpumask, consistent with CPU6 set).
- **Dependencies**: Paired with `shared_cpu_list`; interpretation depends on kernel cpumask formatting rules.
- **Integration role**: Exercises libvirt’s cpumask parsing path used for cache-sharing topology reconstruction.
- **Risks**: Leading-zero/width handling bugs; map format assumptions may break cross-platform fixtures.
- **Study notes**: Confirm test code normalizes mask strings before comparison.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index0/size`
- **Purpose**: Cache capacity attribute for this entry.
- **Important symbol/config**: Value `32K`.
- **Dependencies**: Parsed with unit suffix; tied to `level=1` and `type=Data`.
- **Integration role**: Validates size parsing and serialization into capability XML fields.
- **Risks**: Unit parsing (`K` vs bytes) and numeric conversion errors can skew reported cache sizes.
- **Study notes**: Check whether parser stores raw string or normalized bytes in intermediate structures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index0/type`
- **Purpose**: Cache functional type classification.
- **Important symbol/config**: Value `Data` (L1D, not Instruction/Unified).
- **Dependencies**: Interacts with `level` and `id` when building cache descriptors.
- **Integration role**: Ensures tests cover type-specific handling in capability generation.
- **Risks**: Case-sensitivity or enum mapping bugs (`Data` token) can mislabel cache type.
- **Study notes**: Verify expected XML/type enums include exact mapping for `Data` and fallback behavior for unknown types.


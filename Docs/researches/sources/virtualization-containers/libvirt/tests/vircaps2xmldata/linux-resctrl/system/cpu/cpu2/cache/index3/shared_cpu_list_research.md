# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index3/shared_cpu_list

Source group: `group-030923-8d1ba0fd969c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index3/id`

- **Purpose**: Fixture value for cache `id` in a mocked Linux sysfs cache topology used by `vircaps2xml` tests.
- **Important symbol/config**: `0` indicates this cache instance’s identifier (commonly shared among CPUs in the same last-level cache domain).
- **Dependencies**: Interpreted together with `level`, `shared_cpu_list`, and `shared_cpu_map` from the same `index3` directory.
- **Integration role**: Helps libvirt test logic reconstruct cache grouping when converting host capabilities to XML.
- **Risks**: If parser assumes per-CPU-unique IDs, shared LLC modeling could be wrong; test may hide bugs if `id` semantics differ across kernels.
- **Study notes**: Validate where libvirt maps cache `id` into XML (or ignores it) and whether equality of IDs across CPUs is required.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index3/level`

- **Purpose**: Declares cache hierarchy level for this fixture entry.
- **Important symbol/config**: `3` = L3 cache.
- **Dependencies**: Must align with `type=Unified`, `size=15360K`, and shared CPU scope files to represent an LLC.
- **Integration role**: Drives classification of cache in capability output (L1/L2 vs L3 handling can differ in XML generation).
- **Risks**: Hard-coded level assumptions in code/tests can fail on unusual topologies (e.g., nonstandard numbering or missing LLC exposure).
- **Study notes**: Check if test expects only one L3 index per CPU and how multiple LLC slices would be represented.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index3/shared_cpu_list`

- **Purpose**: Human-readable CPU sharing domain for this cache.
- **Important symbol/config**: `0-5` means CPUs 0 through 5 share this cache.
- **Dependencies**: Should be consistent with `shared_cpu_map=03f` (bitmask form of same set).
- **Integration role**: Used to infer cache sharing boundaries, important for NUMA/resctrl/capability topology correctness.
- **Risks**: Range parsing bugs (`0-5`, comma/range mixes) can miscompute sharing groups; mismatch with bitmap may cause ambiguous behavior.
- **Study notes**: Confirm parser precedence if `shared_cpu_list` and `shared_cpu_map` disagree in fixtures or real systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index3/shared_cpu_map`

- **Purpose**: Bitmask-encoded CPU sharing domain for this cache fixture.
- **Important symbol/config**: `03f` (hex) corresponds to CPUs 0–5 set.
- **Dependencies**: Redundant/paired with `shared_cpu_list=0-5`; both should describe the same topology.
- **Integration role**: Exercises bitmap parsing path in capability detection, which is common in sysfs consumers.
- **Risks**: Endianness/bit-order misunderstandings can invert CPU mapping; hex width/padding handling may break on large CPU counts.
- **Study notes**: Inspect whether libvirt normalizes map width and supports multi-word masks for >64 CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index3/size`

- **Purpose**: Cache capacity fixture value.
- **Important symbol/config**: `15360K` (15 MiB) for the L3 cache entry.
- **Dependencies**: Parsed with unit suffix logic; combined with `level`/`type` in emitted cache descriptors.
- **Integration role**: Verifies size parsing and formatting in generated host capabilities XML.
- **Risks**: Unit parsing edge cases (`K`, `M`, locale/spacing variants) can produce wrong byte counts; integer conversion overflow in older code paths.
- **Study notes**: Check expected internal unit (KiB vs bytes) and whether libvirt preserves original units or normalizes output.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index3/type`

- **Purpose**: Cache functionality class for this fixture entry.
- **Important symbol/config**: `Unified` indicates combined instruction+data cache (typical for L3).
- **Dependencies**: Interacts with `level=3`; lower levels may be `Data`/`Instruction`, so type affects classification logic.
- **Integration role**: Ensures vircaps parsing emits correct cache type metadata in capability XML.
- **Risks**: Case-sensitive parsing or unrecognized type strings could drop/incorrectly label cache entries.
- **Study notes**: Verify accepted type vocabulary in parser and fallback behavior for unknown kernel strings.


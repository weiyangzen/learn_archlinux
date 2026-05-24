# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/physical_line_partition

Source group: `group-030161-51e25739f3e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/coherency_line_size`
- **Purpose**: Captures cache line size for `cpu22` cache `index2` in the sysfs fixture.
- **Important symbol/config**: `64` bytes.
- **Dependencies**: Linux cacheinfo ABI (`/sys/devices/system/cpu/.../cache/...`) and libvirt test readers that parse it.
- **Integration role**: Used to model cache geometry in `vircaps2xml` test capability output.
- **Risks**: Wrong line size would distort derived cache characteristics in expected XML.
- **Study notes**: Consistent with common x86 cache line size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/id`
- **Purpose**: Provides cache identifier for this cache instance.
- **Important symbol/config**: `50`.
- **Dependencies**: Kernel-provided cache ID semantics; consumer must treat as opaque numeric ID.
- **Integration role**: Helps correlate shared cache objects across CPUs.
- **Risks**: Assuming global stability of ID values across hosts would be incorrect outside fixture scope.
- **Study notes**: In tests, ID is deterministic fixture data, not runtime-discovered variability.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/level`
- **Purpose**: Declares cache hierarchy level.
- **Important symbol/config**: `2` (L2).
- **Dependencies**: Linux cache level encoding.
- **Integration role**: Drives level-specific capability serialization and topology interpretation.
- **Risks**: Mislabeling level can break logic that distinguishes L1/L2/L3 sharing and sizing.
- **Study notes**: Aligns with this fixture’s `size` and sharing pattern (per-core pair).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/number_of_sets`
- **Purpose**: Exposes set count for cache geometry.
- **Important symbol/config**: `2048`.
- **Dependencies**: Parsed with line size and associativity for consistency checks.
- **Integration role**: Enables reconstruction/validation of cache size and structure.
- **Risks**: Inconsistency with other geometry files can indicate broken fixture or parser assumptions.
- **Study notes**: `2048 sets * 8 ways * 64B = 1,048,576B` (matches `1024K`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/physical_line_partition`
- **Purpose**: Records physical line partitioning factor.
- **Important symbol/config**: `1`.
- **Dependencies**: Linux cacheinfo field; often multiplied in cache-size formulas.
- **Integration role**: Confirms no extra partitioning factor in size derivation.
- **Risks**: If consumer ignores non-`1` values generally, behavior could fail on other fixtures/platforms.
- **Study notes**: Here it is neutral (no scaling effect).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Important symbol/config**: `22,54`.
- **Dependencies**: Linux cpulist formatting parser.
- **Integration role**: Defines cache-sharing topology for capabilities/resctrl-related modeling.
- **Risks**: Parsing bugs around ranges/lists would impact topology mapping.
- **Study notes**: Indicates this L2 is shared by exactly two logical CPUs (likely SMT siblings).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of sharing topology.
- **Important symbol/config**: `00400000,00400000`.
- **Dependencies**: Linux cpumap parsing (comma-separated 32-bit chunks).
- **Integration role**: Machine-friendly equivalent of `shared_cpu_list`; can be cross-validated against list.
- **Risks**: Endianness/bit-order interpretation mistakes can map wrong CPUs.
- **Study notes**: Should correspond to CPUs 22 and 54 in this fixture’s numbering scheme.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/size`
- **Purpose**: Declares cache capacity.
- **Important symbol/config**: `1024K`.
- **Dependencies**: Unit parsing (`K`) and consistency with geometry fields.
- **Integration role**: Direct input for reported cache size in generated capabilities XML.
- **Risks**: Unit parsing mistakes (`K` vs KiB assumptions) can cause off-by-factor errors.
- **Study notes**: Matches computed size from sets/ways/line size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/type`
- **Purpose**: Indicates cache data/instruction policy.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Linux cache type strings.
- **Integration role**: Affects how libvirt represents cache characteristics (vs `Data`/`Instruction`).
- **Risks**: String handling should be strict enough for known values but tolerant to kernel variants.
- **Study notes**: Typical for L2 on many x86 CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/uevent`
- **Purpose**: Placeholder for uevent metadata in sysfs fixture.
- **Important symbol/config**: Empty content.
- **Dependencies**: Reader behavior when optional sysfs files are empty.
- **Integration role**: Verifies parser does not require uevent payload for cache capability extraction.
- **Risks**: Code that assumes non-empty `uevent` may regress on minimal fixtures.
- **Study notes**: Explicitly empty fixture data is a useful robustness case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index2/ways_of_associativity`
- **Purpose**: Supplies associativity (ways) for cache geometry.
- **Important symbol/config**: `8`.
- **Dependencies**: Combined with sets and line size in size/shape validation.
- **Integration role**: Contributes to accurate cache model in vircaps test output.
- **Risks**: Incorrect way count can silently skew reconstructed capacity/topology assumptions.
- **Study notes**: Coherent with `number_of_sets=2048` and `size=1024K`.


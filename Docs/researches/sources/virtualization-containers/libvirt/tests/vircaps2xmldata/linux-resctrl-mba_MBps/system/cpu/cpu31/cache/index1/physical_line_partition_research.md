# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/physical_line_partition

Source group: `group-030705-61fc16daf6a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/coherency_line_size`
- **Purpose**: Fixture value mirroring Linux sysfs cache metadata for CPU31 cache `index1`.
- **Key config/symbol**: `64` (bytes) cache coherency line size.
- **Dependencies**: Consumed by libvirt capability parsing logic that reads sysfs-like trees in `vircaps2xml` tests.
- **Integration role**: Helps shape computed cache geometry in generated capabilities XML.
- **Risks**: Unit ambiguity if parser assumes non-byte units; mismatch with other cache fields can break derived size checks.
- **Study note**: Cross-check with `size`, `ways_of_associativity`, and `number_of_sets` for internal consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/id`
- **Purpose**: Provides cache instance identifier in the mock sysfs tree.
- **Key config/symbol**: `65` (cache ID).
- **Dependencies**: Linux cacheinfo conventions; libvirt parser behavior for optional/opaque cache IDs.
- **Integration role**: Enables stable identification/deduplication of shared caches across CPUs.
- **Risks**: If parser treats ID as globally unique but fixture scope differs, grouping logic may diverge.
- **Study note**: Compare IDs across sibling CPUs/indexes in the same dataset to confirm sharing model.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/level`
- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Key config/symbol**: `1` (L1).
- **Dependencies**: Parser mapping from numeric level to XML cache descriptors.
- **Integration role**: Critical for classifying this entry as top-level private/shared cache.
- **Risks**: Wrong level skews topology and feature exposure.
- **Study note**: Interpreted together with `type=Instruction`, implying L1I cache entry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/number_of_sets`
- **Purpose**: Supplies cache set count in fixture data.
- **Key config/symbol**: `64` sets.
- **Dependencies**: Used with line size, ways, partitions to infer capacity.
- **Integration role**: Supports geometry validation and possible XML detail emission.
- **Risks**: Arithmetic inconsistency vs `size` may expose parser tolerance/strictness issues.
- **Study note**: `64 sets * 8 ways * 64B * 1 partition = 32KiB`, matching `size=32K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/physical_line_partition`
- **Purpose**: Captures physical line partitioning factor from sysfs.
- **Key config/symbol**: `1` (no extra partitioning multiplier).
- **Dependencies**: Linux cacheinfo field semantics; optional parser use.
- **Integration role**: Part of full cache geometry tuple for capacity derivation.
- **Risks**: Some implementations ignore this field; inconsistency can silently alter computed size.
- **Study note**: With value `1`, geometry math remains straightforward.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/shared_cpu_list`
- **Purpose**: Lists logical CPUs sharing this cache instance.
- **Key config/symbol**: `7,31`.
- **Dependencies**: CPU topology interpretation in parser/tests.
- **Integration role**: Drives shared-cache grouping across hyperthreads/cores.
- **Risks**: If list format parsing differs (CSV/range handling), sharing graph may be wrong.
- **Study note**: Indicates this L1I is shared between CPUs 7 and 31 in fixture topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/shared_cpu_map`
- **Purpose**: Bitmask form of cache sharing set.
- **Key config/symbol**: `0000,80000080`.
- **Dependencies**: Kernel cpumap formatting; parser bitmask decoding.
- **Integration role**: Redundant/alternate source to `shared_cpu_list` for share-domain validation.
- **Risks**: Endianness/word-order misinterpretation can produce incorrect CPU membership.
- **Study note**: Should resolve to CPUs 7 and 31, matching `shared_cpu_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/size`
- **Purpose**: Declares cache capacity.
- **Key config/symbol**: `32K`.
- **Dependencies**: Size-unit parser (`K` handling) and optional normalization to bytes/KiB.
- **Integration role**: Appears directly in capabilities output or validation logic.
- **Risks**: Decimal-vs-binary KB interpretation differences can cause subtle test failures.
- **Study note**: Geometry fields align with 32KiB, reinforcing fixture consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/type`
- **Purpose**: Identifies cache function type.
- **Key config/symbol**: `Instruction`.
- **Dependencies**: Mapping to libvirt XML cache type enums/strings.
- **Integration role**: Distinguishes L1I from L1D/unified caches in capability modeling.
- **Risks**: Case-sensitive parsing or unexpected token handling can misclassify cache.
- **Study note**: Combined with `level=1`, this is a classic L1 instruction cache entry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/uevent`
- **Purpose**: Placeholder for sysfs uevent metadata file in fixture tree.
- **Key config/symbol**: Empty content.
- **Dependencies**: Parser should tolerate empty/non-essential files.
- **Integration role**: Preserves realistic sysfs layout completeness for tests.
- **Risks**: Over-strict readers may fail on empty file if they expect key-value pairs.
- **Study note**: Useful negative/robustness signal: metadata absent but cache entry still valid.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index1/ways_of_associativity`
- **Purpose**: Encodes associativity of this cache.
- **Key config/symbol**: `8` ways.
- **Dependencies**: Geometry calculations and optional XML emission.
- **Integration role**: Helps validate cache structure and capacity computations.
- **Risks**: Some kernels may use special values for fully associative caches; parser assumptions matter.
- **Study note**: Together with sets/line size/partition, confirms a coherent 32KiB 8-way L1I fixture.


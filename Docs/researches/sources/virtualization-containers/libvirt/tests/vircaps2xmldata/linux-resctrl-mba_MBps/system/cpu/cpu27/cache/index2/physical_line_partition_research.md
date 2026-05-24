# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/physical_line_partition

Source group: `group-030671-9c7247bce67b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size used by libvirt capability parsing tests.
- **Important symbol/data:** `64` (bytes), typical cache coherency line granularity.
- **Dependencies/integration:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size` during cache topology/capacity validation in `vircaps2xml` test input.
- **Risks/study notes:** If changed independently, cache-size consistency checks can fail or silently represent unrealistic hardware.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/id`
- **Purpose:** Stable cache-instance identifier fixture for this CPU cache index.
- **Important symbol/data:** `75` (kernel-exposed cache ID).
- **Dependencies/integration:** Used with `shared_cpu_list/map` to model which logical CPUs share this cache object.
- **Risks/study notes:** ID is host/topology-specific; portability is not the goal here, reproducibility of this captured test dataset is.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/level`
- **Purpose:** Encodes cache hierarchy level for this index.
- **Important symbol/data:** `2` (L2 cache).
- **Dependencies/integration:** Combined with `type=Unified` and capacity fields to emit correct cache descriptors in capabilities XML.
- **Risks/study notes:** Wrong level would distort cache hierarchy representation even if size/associativity are valid.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/number_of_sets`
- **Purpose:** Provides set count for cache geometry.
- **Important symbol/data:** `2048` sets.
- **Dependencies/integration:** Multiplies with line size and associativity (and partition) to match `size`.
- **Risks/study notes:** Geometry drift causes internal inconsistency: `2048 * 64 * 16 * 1 = 2,097,152` bytes (`2048K`), matching the `size` file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/physical_line_partition`
- **Purpose:** Captures physical line partitioning factor from sysfs.
- **Important symbol/data:** `1` (no extra partition multiplier).
- **Dependencies/integration:** Part of cache-size derivation from geometry fields.
- **Risks/study notes:** Non-1 values are uncommon in many environments; keeping this aligned with size math is important for realistic fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important symbol/data:** `3,27` (cache shared by logical CPUs 3 and 27).
- **Dependencies/integration:** Should correspond to `shared_cpu_map`; used to validate parser handling of sibling/shared-cache topology.
- **Risks/study notes:** Mismatch with map encoding can create subtle topology test failures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/data:** `0000,08000008`.
- **Dependencies/integration:** Machine-oriented companion to `shared_cpu_list`; both should represent CPUs `3` and `27`.
- **Risks/study notes:** Bit ordering/format parsing is error-prone; this fixture is useful for regression coverage of mask decoding logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/size`
- **Purpose:** Declares total cache capacity as exposed in sysfs.
- **Important symbol/data:** `2048K` (2 MiB).
- **Dependencies/integration:** Cross-check target for computed capacity from sets/line/ways/partition.
- **Risks/study notes:** Unit parsing (`K`) must remain consistent in tests; binary vs decimal interpretation can introduce bugs if parser assumptions change.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/type`
- **Purpose:** Specifies cache type classification.
- **Important symbol/data:** `Unified`.
- **Dependencies/integration:** Affects emitted cache semantics in capabilities (vs Instruction/Data split caches).
- **Risks/study notes:** Incorrect type can misrepresent hierarchy behavior for schedulers or placement logic consuming capabilities output.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent content in captured fixture tree.
- **Important symbol/data:** Empty file.
- **Dependencies/integration:** Confirms parser/test harness tolerates absent or irrelevant uevent payload for cache entries.
- **Risks/study notes:** Empty content should be treated as valid in this dataset; code assuming non-empty metadata may regress.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index2/ways_of_associativity`
- **Purpose:** Provides associativity width for cache geometry.
- **Important symbol/data:** `16` ways.
- **Dependencies/integration:** Used with sets and line size to validate/derive total cache size and represent cache characteristics in output XML.
- **Risks/study notes:** Associativity is central to geometry consistency; changes require synchronized updates to `size` and possibly expected XML fixtures.


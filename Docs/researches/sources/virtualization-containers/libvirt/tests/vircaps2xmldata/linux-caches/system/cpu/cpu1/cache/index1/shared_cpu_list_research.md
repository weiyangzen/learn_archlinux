# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index1/shared_cpu_list

Source group: `group-029868-ec48d2bc916f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index1/id`
- **Purpose:** Fixture value for Linux sysfs cache ID used by `vircaps2xmldata` tests.
- **Important symbol/config:** `0` (cache identifier within this CPU cache index context).
- **Dependencies:** Interpreted together with sibling files (`level`, `type`, `size`, sharing fields) to form one cache descriptor.
- **Integration role:** Helps libvirt test expected host-capability XML generation from sysfs-like input.
- **Risks:** ID collisions/ambiguity if other fixture cache entries reuse IDs inconsistently.
- **Study notes:** Treat as raw kernel-exported scalar, not globally unique across all levels unless paired with index/CPU path.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index1/level`
- **Purpose:** Encodes cache hierarchy level for this fixture entry.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies:** Semantically tied to `type=Instruction` and `size=32K`.
- **Integration role:** Drives XML fields describing cache topology depth.
- **Risks:** If level mismatches type/size patterns, tests may validate unrealistic hardware topology.
- **Study notes:** In Linux cache sysfs, level is numeric and must be read as integer.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing set for this cache.
- **Important symbol/config:** `0-1` (cache shared by CPUs 0 and 1).
- **Dependencies:** Should match `shared_cpu_map=03`.
- **Integration role:** Validates libvirt parsing of cache sharing/topology for capability reporting.
- **Risks:** Divergence from `shared_cpu_map` can create inconsistent parser behavior or brittle tests.
- **Study notes:** Range syntax is kernel-style cpulist format.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important symbol/config:** `03` (bitmask for CPUs 0 and 1 set).
- **Dependencies:** Must correspond to `shared_cpu_list=0-1`.
- **Integration role:** Exercises parser support for map-based topology interpretation.
- **Risks:** Hex/endianness parsing mistakes can silently skew CPU-sharing relationships.
- **Study notes:** Commonly parsed as hex string where lower bits map to lower CPU IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index1/size`
- **Purpose:** Cache capacity fixture field.
- **Important symbol/config:** `32K` (32 KiB-style kernel string format).
- **Dependencies:** Interpreted with `level=1` and `type=Instruction` as an L1I cache size.
- **Integration role:** Confirms size normalization/serialization into capability XML.
- **Risks:** Unit parsing bugs (`K` handling) can produce incorrect numeric output.
- **Study notes:** Kernel sysfs often uses compact suffix notation, requiring parser unit conversion.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index1/type`
- **Purpose:** Defines cache functional type.
- **Important symbol/config:** `Instruction`.
- **Dependencies:** Coupled with level/size/sharing fields to characterize this cache slice.
- **Integration role:** Distinguishes instruction vs data/unified cache in generated capabilities XML.
- **Risks:** Case-sensitive/string-enum mapping issues may misclassify cache type.
- **Study notes:** Expect parser enum mapping from kernel strings like `Instruction`, `Data`, `Unified`.


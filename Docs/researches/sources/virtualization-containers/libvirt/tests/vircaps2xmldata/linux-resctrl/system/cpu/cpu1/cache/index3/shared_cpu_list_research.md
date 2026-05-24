# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index3/shared_cpu_list

Source group: `group-030905-8e9fe64fc36a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index3/id`

- **Purpose**: Mock sysfs cache identifier for `cpu1` cache `index3` in a libvirt test fixture.
- **Important value**: `0` (cache ID), likely used to group logically shared cache instances across CPUs.
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, shared CPU mask/list, size).
- **Integration role**: Feeds `vircaps2xml` test logic that reconstructs cache topology from Linux-style sysfs data.
- **Risks**: If parser assumes nonzero or per-index uniqueness, `0` can expose fragile assumptions.
- **Study notes**: Verify how libvirt maps cache `id` vs `indexN` and whether `id` is used for deduplication across cores.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index3/level`

- **Purpose**: Declares cache hierarchy level in the fixture.
- **Important value**: `3` (L3 cache).
- **Dependencies**: Must stay coherent with `type=Unified`, `size=15360K`, and sharing mask/list (typical LLC semantics).
- **Integration role**: Drives topology classification in capabilities XML generation.
- **Risks**: Incorrect level can misrepresent LLC vs private cache behavior in output XML.
- **Study notes**: Check whether tests validate level numerically or derive behavior from level+sharing fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index3/shared_cpu_list`

- **Purpose**: Human-readable CPU sharing set for this cache instance.
- **Important value**: `0-5` (cache shared by CPUs 0 through 5).
- **Dependencies**: Should match `shared_cpu_map=03f`; both encode the same membership.
- **Integration role**: Used by parsers that accept list format directly or for cross-checking mask decoding.
- **Risks**: Range parsing edge cases (`0-5`, commas, sparse sets) can break if parser is too strict.
- **Study notes**: Confirm which source libvirt prioritizes when both list and map exist.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index3/shared_cpu_map`

- **Purpose**: Hex CPU bitmask representation of cache sharing.
- **Important value**: `03f` (binary `111111`, CPUs 0–5).
- **Dependencies**: Must be semantically consistent with `shared_cpu_list=0-5`.
- **Integration role**: Exercises bitmap parsing path in capability discovery code.
- **Risks**: Endianness/bit-order assumptions and zero-padding handling (`03f` vs `3f`) are common parser pitfalls.
- **Study notes**: Validate how libvirt normalizes masks and whether it tolerates variable-width hex strings.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index3/size`

- **Purpose**: Cache capacity value for this mock cache entry.
- **Important value**: `15360K` (15 MiB in KiB units as kernel-style text).
- **Dependencies**: Unit parsing depends on kernel-style suffix handling (`K`), and should align with L3/shared cache expectations.
- **Integration role**: Contributes to cache size fields in generated capabilities XML.
- **Risks**: Unit conversion bugs (`K` interpretation, integer overflow, KiB vs KB ambiguity) can skew reported cache size.
- **Study notes**: Inspect test assertions for exact numeric conversion and formatting in output XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index3/type`

- **Purpose**: Specifies cache type classification in the fixture.
- **Important value**: `Unified`.
- **Dependencies**: Combined with `level=3` and sharing metadata to model a shared last-level unified cache.
- **Integration role**: Influences cache-type tags/attributes in capabilities XML.
- **Risks**: Enum/string matching issues (case sensitivity, unexpected values) can cause misclassification or drops.
- **Study notes**: Check accepted type vocabulary in parser (`Data`, `Instruction`, `Unified`) and fallback behavior for unknown values.


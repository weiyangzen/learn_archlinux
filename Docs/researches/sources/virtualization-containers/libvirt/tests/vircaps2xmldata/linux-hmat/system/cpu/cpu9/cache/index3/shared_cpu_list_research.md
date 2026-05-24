# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu9/cache/index3/shared_cpu_list

Source group: `group-030023-4ae07e08f054`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu9/cache/index3/id`
- **Purpose**: Test-fixture leaf file representing cache identifier for `cpu9` cache `index3`.
- **Important symbol/config**: Value `9` (cache ID).
- **Dependencies**: Read together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) by libvirt test input parsers.
- **Integration role**: Helps `vircaps2xml` test logic map sysfs-like cache metadata into capability XML/HMAT-related output.
- **Risks**: If ID mismatches sibling cache records, parser behavior or expected XML assertions may become inconsistent.
- **Study notes**: Cache ID is not cache level; treat as identifier field within one cache entry.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu9/cache/index3/level`
- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/config**: Value `3` (L3 cache).
- **Dependencies**: Interpreted with `type` and `size` for full cache characterization.
- **Integration role**: Drives XML generation fields that distinguish L1/L2/L3 structures in capability output.
- **Risks**: Wrong level can skew topology modeling and expected test baselines.
- **Study notes**: `index3` path name is not guaranteed to equal cache level; this file is authoritative for level.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu9/cache/index3/shared_cpu_list`
- **Purpose**: Encodes which logical CPUs share this cache.
- **Important symbol/config**: Value `9` (only CPU 9 listed).
- **Dependencies**: Should be consistent with cache-sharing topology implied across other CPU fixture trees.
- **Integration role**: Affects generated CPU cache sharing relationships in capabilities XML.
- **Risks**: Single-CPU list for an L3 cache may be intentional test shaping; accidental mismatch could hide/trigger topology bugs.
- **Study notes**: Format follows sysfs-style CPU list syntax; here it is a single CPU, not a range.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu9/cache/index3/size`
- **Purpose**: Provides cache capacity for this entry.
- **Important symbol/config**: Value `16384K` (16 MiB in KiB units).
- **Dependencies**: Parsed with unit suffix; combined with `level/type` to represent cache characteristics.
- **Integration role**: Feeds numeric cache-size fields in converted capability XML.
- **Risks**: Unit parsing errors (`K` suffix) can cause incorrect normalization or assertion failures.
- **Study notes**: Keep literal sysfs-like format in fixtures; parser code usually handles conversion.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu9/cache/index3/type`
- **Purpose**: Specifies cache functional type.
- **Important symbol/config**: Value `Unified`.
- **Dependencies**: Interacts with `level` and `size` to define cache semantics in output.
- **Integration role**: Determines whether generated XML marks cache as data/instruction/unified.
- **Risks**: Type mismatches can alter guest capability interpretation and break strict expected XML.
- **Study notes**: `Unified` typically indicates combined instruction+data cache behavior for that level.


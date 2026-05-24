# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/physical_line_partition

Source group: `group-030749-f9c7b0dda746`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes — group-030749-f9c7b0dda746

### [coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/coherency_line_size)
- Purpose: Fixture value for cache-line granularity of `cpu37` `cache/index3`.
- Important config/symbol: `64` (bytes), typical coherence line size.
- Dependencies/integration: Interpreted with `size`, `number_of_sets`, `ways_of_associativity`, and `type` by libvirt capability parsing tests.
- Risks/study notes: If mismatched with sibling cache geometry fields, test realism drops and parser edge behavior may be masked.

### [id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/id)
- Purpose: Cache instance identifier in sysfs-style layout.
- Important config/symbol: `1`.
- Dependencies/integration: Used alongside `shared_cpu_list/map` to distinguish this shared cache domain from others.
- Risks/study notes: Duplicate or inconsistent IDs across fixtures can confuse assumptions in topology-to-XML mapping tests.

### [level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/level)
- Purpose: Declares cache hierarchy level.
- Important config/symbol: `3` (L3).
- Dependencies/integration: Drives XML capability classification (L1/L2/L3 semantics) in `vircaps2xmldata` test flow.
- Risks/study notes: Wrong level causes structural misreporting of cache topology in expected output.

### [number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/number_of_sets)
- Purpose: Cache geometry parameter for set count.
- Important config/symbol: `32768`.
- Dependencies/integration: Combines with associativity and line size to represent capacity characteristics.
- Risks/study notes: Incoherent geometry (vs `size`) may not break parser but can reduce fixture credibility.

### [physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/physical_line_partition)
- Purpose: Reports partitioning factor per physical line.
- Important config/symbol: `1`.
- Dependencies/integration: Minor cache attribute consumed from sysfs snapshot; may be passed through or ignored depending on parser scope.
- Risks/study notes: Nonstandard values are useful for robustness tests; this value is baseline/neutral.

### [shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/shared_cpu_list)
- Purpose: Explicit CPU list sharing this cache.
- Important config/symbol: `1,3,5,...,47` (odd logical CPUs up to 47).
- Dependencies/integration: Cross-validates with `shared_cpu_map`; defines cache-sharing domain used in topology emission.
- Risks/study notes: List/map mismatch is a high-value failure mode for parser validation.

### [shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/shared_cpu_map)
- Purpose: Bitmask form of CPUs sharing this cache.
- Important config/symbol: `aaaa,aaaaaaaa` (hex mask pattern).
- Dependencies/integration: Alternate encoding of `shared_cpu_list`; parser may normalize one/both into internal CPU sets.
- Risks/study notes: Endianness/grouping interpretation bugs can appear here; keep list/map consistency checks in study scope.

### [size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/size)
- Purpose: Declares total cache capacity.
- Important config/symbol: `30720K` (30 MiB).
- Dependencies/integration: Core attribute for cache capability output, interpreted with `level=3` and `type=Unified`.
- Risks/study notes: Unit parsing (`K`) is a common parser edge; verify expected normalization in tests.

### [type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/type)
- Purpose: Declares cache functional type.
- Important config/symbol: `Unified`.
- Dependencies/integration: Influences emitted cache descriptors and compatibility with instruction/data cache handling paths.
- Risks/study notes: Type mismatches can silently alter generated XML semantics.

### [uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/uevent)
- Purpose: Placeholder for sysfs uevent metadata.
- Important config/symbol: empty content.
- Dependencies/integration: Likely optional for this test; presence of empty file models minimal sysfs snapshot.
- Risks/study notes: Good case for ensuring parser tolerates empty optional attributes without failure.

### [ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index3/ways_of_associativity)
- Purpose: Cache associativity parameter.
- Important config/symbol: `15` ways.
- Dependencies/integration: Part of cache geometry with `number_of_sets` and `coherency_line_size`; may be surfaced in capability details.
- Risks/study notes: Non-power-of-two associativity is realistic on some platforms; useful for avoiding hidden parser assumptions.


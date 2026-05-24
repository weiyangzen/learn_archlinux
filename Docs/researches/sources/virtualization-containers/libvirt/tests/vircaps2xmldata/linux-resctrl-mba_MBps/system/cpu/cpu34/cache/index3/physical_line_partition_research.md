# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index3/physical_line_partition

Source group: `group-030728-7309cd4d8037`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu34/cache/index3/coherency_line_size`
- **Purpose**: Fixture for Linux sysfs cache metadata used by libvirt `vircaps2xml` tests.
- **Important symbol/value**: `64` (cache coherency line size, bytes).
- **Dependencies**: Parsed together with sibling `index3/*` cache attributes.
- **Integration role**: Helps libvirt model cache geometry when converting host capabilities to XML.
- **Risks**: Unit ambiguity if parser assumes non-byte units; mismatch with other cache fields can create unrealistic topology.
- **Study notes**: Check how parser validates line size and whether it is emitted directly or normalized.

### FILE: `.../cpu34/cache/index3/id`
- **Purpose**: Cache instance identifier fixture.
- **Important symbol/value**: `0` (cache ID for this index).
- **Dependencies**: Correlates with `shared_cpu_list/map` to represent which CPUs share this cache.
- **Integration role**: Lets test ensure stable cache object identity in capabilities output.
- **Risks**: ID collisions across fixtures could hide deduplication bugs.
- **Study notes**: Verify whether libvirt uses `id` as primary key or only as optional metadata.

### FILE: `.../cpu34/cache/index3/level`
- **Purpose**: Declares cache hierarchy level in fixture.
- **Important symbol/value**: `3` (L3 cache).
- **Dependencies**: Interpreted with `type`, `size`, associativity fields.
- **Integration role**: Drives XML cache level classification.
- **Risks**: Wrong level changes topology semantics significantly.
- **Study notes**: Confirm output schema for cache level numbering (numeric vs label).

### FILE: `.../cpu34/cache/index3/number_of_sets`
- **Purpose**: Supplies cache set count for geometry calculations.
- **Important symbol/value**: `32768`.
- **Dependencies**: Should be consistent with `size`, `ways_of_associativity`, `coherency_line_size`, `physical_line_partition`.
- **Integration role**: Enables derived capacity sanity checks in parser/tests.
- **Risks**: Inconsistent geometry can reveal or mask parser tolerance behavior.
- **Study notes**: Compute expected size formula in tests: sets × ways × line_size × partition.

### FILE: `.../cpu34/cache/index3/physical_line_partition`
- **Purpose**: Fixture value for physical line partitioning factor.
- **Important symbol/value**: `1`.
- **Dependencies**: Part of cache size geometry tuple.
- **Integration role**: Used when reconstructing/validating cache capacity metadata.
- **Risks**: Non-1 values may be edge cases; parser might ignore this field.
- **Study notes**: Check whether libvirt consumes this directly or only for consistency checks.

### FILE: `.../cpu34/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing list for this L3 cache.
- **Important symbol/value**: `0,2,4,...,46` (even CPUs across a socket/domain).
- **Dependencies**: Must align with `shared_cpu_map`.
- **Integration role**: Encodes cache-sharing topology for capabilities XML.
- **Risks**: List/map divergence can expose parser precedence or conflict handling.
- **Study notes**: Verify cpuset parser behavior for sparse/even-only CPU patterns.

### FILE: `.../cpu34/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask-form CPU sharing map fixture.
- **Important symbol/value**: `5555,55555555` (hex-style cpumask chunks indicating alternating CPUs).
- **Dependencies**: Alternate representation of `shared_cpu_list`.
- **Integration role**: Tests cpumap parsing path and consistency with list form.
- **Risks**: Endianness/chunk-order parsing bugs are common in cpumask handling.
- **Study notes**: Confirm normalization logic when both list and map are available.

### FILE: `.../cpu34/cache/index3/size`
- **Purpose**: Cache capacity fixture.
- **Important symbol/value**: `30720K` (30 MiB-class L3 cache).
- **Dependencies**: Should match geometry from sets/ways/line size/partition.
- **Integration role**: Appears in generated capabilities cache descriptors.
- **Risks**: `K` suffix parsing (KiB vs KB) can introduce subtle mismatches.
- **Study notes**: Validate parser unit conversion and exact output unit in XML.

### FILE: `.../cpu34/cache/index3/type`
- **Purpose**: Cache type classification fixture.
- **Important symbol/value**: `Unified`.
- **Dependencies**: Interpreted with `level` to represent unified L3.
- **Integration role**: Affects cache type field in capabilities output.
- **Risks**: Case-sensitivity or enum mapping issues (`Unified` vs internal token).
- **Study notes**: Check accepted type vocabulary in parser and XML schema mapping.

### FILE: `.../cpu34/cache/index3/uevent`
- **Purpose**: Placeholder for sysfs uevent content in fixture tree.
- **Important symbol/value**: empty file.
- **Dependencies**: Usually optional; presence may mimic real sysfs layout.
- **Integration role**: Ensures parser tolerates empty/non-informational sysfs nodes.
- **Risks**: If code assumes non-empty reads, could trigger parse errors.
- **Study notes**: Confirm libvirt ignores this file for capability extraction.

### FILE: `.../cpu34/cache/index3/ways_of_associativity`
- **Purpose**: Associativity fixture for cache geometry.
- **Important symbol/value**: `15` (15-way associative).
- **Dependencies**: Combined with sets/line size/partition; should reconcile with `size`.
- **Integration role**: Contributes to detailed cache description in test conversions.
- **Risks**: Unusual non-power-of-two way count may uncover assumptions/bugs.
- **Study notes**: Good edge value to verify parser does not enforce power-of-two associativity.


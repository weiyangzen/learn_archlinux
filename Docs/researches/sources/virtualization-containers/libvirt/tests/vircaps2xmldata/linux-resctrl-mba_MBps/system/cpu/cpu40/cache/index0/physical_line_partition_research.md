# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index0/physical_line_partition

Source group: `group-030774-12649d6b6db0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu40/cache/index0/coherency_line_size`
- **Purpose**: Captures cache line size for CPU40 `index0` cache object in the sysfs fixture.
- **Key config/symbols**: `64` (bytes), standard coherence granularity.
- **Dependencies**: Interpreted with `size`, `number_of_sets`, and `ways_of_associativity` to validate cache geometry consistency.
- **Integration role**: Input to libvirt capability parsing tests (`vircaps2xml`) that emulate host cache/resctrl-relevant topology.
- **Risks / study notes**: Unit is implicit (bytes). Parsers must not assume KiB here.

### FILE: `.../cpu40/cache/index0/id`
- **Purpose**: Cache instance identifier for this cache entry.
- **Key config/symbols**: `1` (cache ID).
- **Dependencies**: Meaningful only relative to other cache IDs in the same fixture.
- **Integration role**: Helps test stable cache-object mapping in generated capabilities output.
- **Risks / study notes**: ID uniqueness scope can be platform/kernel dependent; avoid overfitting assumptions in tests.

### FILE: `.../cpu40/cache/index0/level`
- **Purpose**: Declares cache hierarchy level.
- **Key config/symbols**: `1` (L1 cache).
- **Dependencies**: Must align with `type=Data` and small `size` profile expected for L1D.
- **Integration role**: Drives hierarchy reporting in capabilities XML.
- **Risks / study notes**: Treat as numeric hierarchy, not string label.

### FILE: `.../cpu40/cache/index0/number_of_sets`
- **Purpose**: Number of cache sets for this cache.
- **Key config/symbols**: `64`.
- **Dependencies**: Combines with `coherency_line_size` and `ways_of_associativity` to match `size`.
- **Integration role**: Supports geometry correctness in parser/test logic.
- **Risks / study notes**: Good internal check: `64 * 64 * 12 = 49152` bytes (`48K`).

### FILE: `.../cpu40/cache/index0/physical_line_partition`
- **Purpose**: Physical line partition factor of the cache.
- **Key config/symbols**: `1` (no extra partition scaling).
- **Dependencies**: Part of Linux cacheinfo schema; relevant when computing effective line organization.
- **Integration role**: Completes cache attribute set consumed by capability synthesis.
- **Risks / study notes**: Often constant; parsers should still read it explicitly.

### FILE: `.../cpu40/cache/index0/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Key config/symbols**: `16,40` (cache shared by CPUs 16 and 40).
- **Dependencies**: Should correspond to `shared_cpu_map`.
- **Integration role**: Encodes SMT/core sharing topology used by capability and placement logic tests.
- **Risks / study notes**: List formatting can vary (ranges, commas); parser robustness is important.

### FILE: `.../cpu40/cache/index0/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Key config/symbols**: `0100,00010000`.
- **Dependencies**: Alternate representation of `shared_cpu_list`.
- **Integration role**: Verifies parser handling of cpumask format from sysfs snapshots.
- **Risks / study notes**: Endianness/chunk ordering pitfalls are common when decoding cpumasks.

### FILE: `.../cpu40/cache/index0/size`
- **Purpose**: Cache capacity value for this entry.
- **Key config/symbols**: `48K`.
- **Dependencies**: Should match derived geometry from sets/ways/line size.
- **Integration role**: Used in capability output and topology validation.
- **Risks / study notes**: `K` is textual sysfs unit; code must normalize correctly (typically KiB-style interpretation in this context).

### FILE: `.../cpu40/cache/index0/type`
- **Purpose**: Cache functional type.
- **Key config/symbols**: `Data` (L1D, not instruction/unified).
- **Dependencies**: Interpreted with `level=1` and sharing fields.
- **Integration role**: Affects how cache appears in capabilities XML and host model description.
- **Risks / study notes**: String enum parsing should be strict but forward-compatible with known kernel values.

### FILE: `.../cpu40/cache/index0/uevent`
- **Purpose**: Placeholder for uevent metadata in sysfs cache entry.
- **Key config/symbols**: Empty content.
- **Dependencies**: None in this fixture.
- **Integration role**: Ensures test data includes files that may legally be empty.
- **Risks / study notes**: Parser should tolerate empty files without treating as missing/corrupt.

### FILE: `.../cpu40/cache/index0/ways_of_associativity`
- **Purpose**: Cache associativity (ways) for this cache.
- **Key config/symbols**: `12` (12-way associative).
- **Dependencies**: Used with sets and line size to derive total size.
- **Integration role**: Key geometry input for cache description in capabilities generation tests.
- **Risks / study notes**: Non-power-of-two associativity exists (as here); avoid assumptions of 2^n ways.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index0/shared_cpu_list

Source group: `group-030950-2c994893d69b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index0/id`
- **Purpose**: Test-fixture leaf representing sysfs cache identifier for CPU7 `index0`.
- **Key value**: `9` (cache ID token used to correlate shared cache instances).
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `shared_cpu_*`, `size`).
- **Integration role**: Helps `vircaps2xml` test logic group/recognize cache objects when building host capabilities XML.
- **Risks**: If ID numbering is inconsistent with `shared_cpu_list/map`, tests may encode invalid cache-topology assumptions.
- **Study notes**: In Linux cacheinfo, `id` is not a cache “level”; it is an instance identifier.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index0/level`
- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Key value**: `1` (L1 cache).
- **Dependencies**: Must align with `type=Data` and `size=32K` for a plausible L1D fixture.
- **Integration role**: Drives capability output fields that distinguish L1/L2/L3 topology.
- **Risks**: Wrong level would skew generated XML and invalidate scheduler/resctrl-related interpretation.
- **Study notes**: `index0` is typically one cache leaf (often L1D) among several per CPU.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index0/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Key value**: `7` (only CPU7 shares this cache in fixture).
- **Dependencies**: Should match bitmask in `shared_cpu_map` (`080`).
- **Integration role**: Used by topology parsing to infer cache sharing domains.
- **Risks**: Divergence from `shared_cpu_map` creates ambiguous/invalid test input.
- **Study notes**: Single-CPU sharing is consistent with private L1 data cache behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index0/shared_cpu_map`
- **Purpose**: Hex CPU mask form of sharing topology.
- **Key value**: `080` (bit corresponding to CPU7 set in this fixture format).
- **Dependencies**: Semantic twin of `shared_cpu_list`; parser may consume either/both.
- **Integration role**: Supports mask-based topology parsing paths in libvirt test coverage.
- **Risks**: Formatting differences (padding, endianness expectations, width) can break brittle parsers/tests.
- **Study notes**: Keep list/map synchronized when editing fixtures to avoid false-negative test failures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index0/size`
- **Purpose**: Declares cache capacity for this cache leaf.
- **Key value**: `32K`.
- **Dependencies**: Interpreted with `level=1` and `type=Data` as an L1D-sized cache entry.
- **Integration role**: Feeds size fields in generated capabilities XML and related validation.
- **Risks**: Unit parsing (`K`) must be handled correctly; malformed units can cause parse errors or wrong numeric conversion.
- **Study notes**: Sysfs uses compact unit suffixes; tests should ensure stable parsing across locales/implementations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index0/type`
- **Purpose**: Classifies cache leaf kind.
- **Key value**: `Data` (data cache, not instruction/unified).
- **Dependencies**: Should be coherent with `level=1` and per-CPU sharing fields.
- **Integration role**: Affects emitted cache-type metadata in capabilities output.
- **Risks**: Enum/string handling is case-sensitive in some parsers; unexpected values may be dropped or misclassified.
- **Study notes**: Typical Linux values are `Data`, `Instruction`, and `Unified`; this fixture exercises the `Data` path.


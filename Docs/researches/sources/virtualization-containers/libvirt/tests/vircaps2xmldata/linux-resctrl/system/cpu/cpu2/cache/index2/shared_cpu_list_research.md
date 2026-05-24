# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index2/shared_cpu_list

Source group: `group-030922-b4775c37e86a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index2/id`
- **Purpose**: Test-fixture leaf representing cache ID for `cpu2/cache/index2` in a mocked Linux sysfs tree.
- **Important symbol/config**: Value `2` (numeric cache identifier as exposed by kernel cacheinfo).
- **Dependencies**: Consumed together with sibling cache attributes (`level`, `type`, `size`, sharing fields) by libvirt test code that reads sysfs-like files.
- **Integration role**: Helps validate cache topology parsing in `vircaps2xml`/resctrl capability generation for CPU 2.
- **Risks**: ID semantics can vary by platform/kernel; fixture may overfit one topology style.
- **Study notes**: Check consistency with other `cpu*/cache/index*/id` fixtures to confirm intended uniqueness/sharing model.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index2/level`
- **Purpose**: Encodes cache hierarchy level for this fixture entry.
- **Important symbol/config**: Value `2` (L2 cache).
- **Dependencies**: Interpreted with `type=Unified` and `size=256K` to build cache descriptors.
- **Integration role**: Drives expected XML capability output for cache-level classification.
- **Risks**: If other fixture files imply conflicting hierarchy, tests could pass/fail for the wrong reason.
- **Study notes**: Verify index-to-level mapping pattern across `index0/index1/index2` for realism.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index2/shared_cpu_list`
- **Purpose**: Declares CPUs sharing this cache in list form.
- **Important symbol/config**: Value `2` (only CPU 2 listed).
- **Dependencies**: Should align with `shared_cpu_map` bitmask representation.
- **Integration role**: Used to validate parser behavior for cache-sharing topology in capabilities generation.
- **Risks**: Single-CPU sharing may not exercise multi-core sharing logic; limited coverage.
- **Study notes**: Cross-check list/map coherence across all CPUs in fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index2/shared_cpu_map`
- **Purpose**: Declares cache-sharing CPUs in kernel-style hex bitmap form.
- **Important symbol/config**: Value `004` (bit for CPU 2 set).
- **Dependencies**: Must be consistent with `shared_cpu_list=2`; parser may normalize leading zeros.
- **Integration role**: Ensures bitmap parsing path is tested, not only list parsing.
- **Risks**: Formatting assumptions (zero-padding, lowercase/uppercase hex) can cause parser edge cases not covered here.
- **Study notes**: Useful spot to test robustness by comparing with fixtures using multi-bit maps.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index2/size`
- **Purpose**: Provides cache capacity string for this cache index.
- **Important symbol/config**: Value `256K`.
- **Dependencies**: Parsed with unit handling logic; tied to same cache record as `level/type/id`.
- **Integration role**: Verifies size parsing and representation in generated capability XML.
- **Risks**: Only `K` unit shown; may not cover `M`/`G` or unusual formatting.
- **Study notes**: Compare with other fixture sizes to see whether parser tests include unit diversity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index2/type`
- **Purpose**: Encodes cache type for this topology node.
- **Important symbol/config**: Value `Unified`.
- **Dependencies**: Combined with `level=2` and sharing metadata to classify cache behavior.
- **Integration role**: Affects expected cache type fields in libvirt capability output.
- **Risks**: Fixture does not exercise `Data`/`Instruction` split-cache cases.
- **Study notes**: Review sibling indices/CPUs for type variation to estimate type-parsing coverage.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index2/shared_cpu_list

Source group: `group-029899-e9520f62d6ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index2/id`
- **Purpose**: Fixture value for Linux sysfs cache ID for `cpu7` `index2`.
- **Important symbols/configuration**: Value `3` indicates cache identifier used to correlate shared cache instances across CPUs.
- **Dependencies**: Consumed with sibling cache metadata files (`level`, `type`, `size`, `shared_cpu_list/map`) in the same directory.
- **Integration role**: Helps libvirt test logic reconstruct/cache-topology grouping when converting host caps data to XML.
- **Risks**: If ID mapping is inconsistent with shared CPU fields, tests may validate incorrect cache-sharing behavior.
- **Study notes**: In sysfs cache topology, `id` is key for deduplicating shared caches across threads/cores.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index2/level`
- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Important symbols/configuration**: Value `2` (L2 cache).
- **Dependencies**: Interpreted together with `type=Unified` and `size=256K`.
- **Integration role**: Lets test fixture model correct per-level cache reporting in generated capability XML.
- **Risks**: Wrong level value would shift cache into the wrong hierarchy tier and break topology expectations.
- **Study notes**: Index numbers (`index2`) are kernel ordering artifacts; semantic level comes from this file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing set for this cache.
- **Important symbols/configuration**: Value `6-7` means CPUs 6 and 7 share this cache.
- **Dependencies**: Should align with `shared_cpu_map` (`c0`) and cache `id`.
- **Integration role**: Used by tests to verify libvirt can parse cache-sharing domains from sysfs-style input.
- **Risks**: Mismatch with bitmap/map representation can hide parser bugs or create false negatives.
- **Study notes**: Useful cross-check target against map encoding during parser validation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index2/shared_cpu_map`
- **Purpose**: Bitmap form of cache-sharing CPUs.
- **Important symbols/configuration**: Value `c0` corresponds to bits for CPUs 6 and 7.
- **Dependencies**: Must be consistent with `shared_cpu_list=6-7`.
- **Integration role**: Exercises code paths that parse CPU masks instead of range lists.
- **Risks**: Endianness/bit-order misunderstandings can produce subtle topology errors in capabilities output.
- **Study notes**: This file is a compact representation; test suites often compare both list and mask parsing results.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index2/size`
- **Purpose**: Cache capacity fixture for this cache object.
- **Important symbols/configuration**: Value `256K`.
- **Dependencies**: Interpreted with `level=2` and `type=Unified`.
- **Integration role**: Ensures libvirt capability conversion preserves cache size units/values in XML.
- **Risks**: Unit parsing bugs (`K` vs bytes) can cause wrong numeric values in generated output.
- **Study notes**: Keep an eye on normalization rules in parser code (string-size to canonical numeric format).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index2/type`
- **Purpose**: Declares cache functional type.
- **Important symbols/configuration**: Value `Unified` (combined instruction+data cache).
- **Dependencies**: Combined with level/size/share metadata for complete cache descriptor.
- **Integration role**: Validates type mapping from Linux sysfs text into libvirt internal model/XML fields.
- **Risks**: Incorrect enum/string mapping can misclassify cache and affect downstream scheduling/topology logic.
- **Study notes**: Compare handling of `Unified` with other possible sysfs types (`Data`, `Instruction`) in adjacent fixtures/tests.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index2/shared_cpu_list

Source group: `group-029879-cb40283d8e8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index2/id`
- **Purpose**: Fixture value for Linux cache sysfs `id` for CPU3 cache `index2`.
- **Important symbol/config**: `1` (cache ID).
- **Dependencies**: Consumed by libvirt test logic that reads mocked sysfs cache topology.
- **Integration role**: Helps verify `vircaps2xml` cache grouping/identity behavior when converting host cache data to capabilities XML.
- **Risks**: Parser assumptions about numeric format; mismatch with sibling files could produce incorrect cache-sharing model.
- **Study notes**: Compare with other CPUs/indexes in this fixture tree to confirm whether `id=1` is shared consistently for this cache domain.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index2/level`
- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/config**: `2` (L2 cache).
- **Dependencies**: Interpreted together with `type`, `size`, and sharing metadata.
- **Integration role**: Drives expected XML cache level emission and topology semantics in tests.
- **Risks**: If level is misread or mismatched, output may classify cache incorrectly (e.g., L1/L3 confusion).
- **Study notes**: Validate expected XML includes this entry as level-2 for CPU3/index2.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU set sharing this cache.
- **Important symbol/config**: `2-3` (CPUs 2 and 3 share it).
- **Dependencies**: Must align with `shared_cpu_map`.
- **Integration role**: Used to verify libvirt parses cpulist ranges and associates shared cache correctly.
- **Risks**: Range parsing bugs (`N-M` handling), off-by-one interpretation, inconsistency with bitmask file.
- **Study notes**: Cross-check against `shared_cpu_map=0c` to ensure both encodings represent CPUs 2 and 3.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index2/shared_cpu_map`
- **Purpose**: Hex bitmask representation of CPUs sharing the cache.
- **Important symbol/config**: `0c` (binary `1100`, CPUs 2 and 3).
- **Dependencies**: Alternative encoding of sharing info; should match `shared_cpu_list`.
- **Integration role**: Exercises parser path for cpumap/bitmask-based sharing data.
- **Risks**: Endianness/bit-order interpretation mistakes; hex normalization issues (`0c` vs `c`).
- **Study notes**: Useful for testing consistency checks between list and map inputs if parser supports both.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index2/size`
- **Purpose**: Cache capacity fixture for this cache entry.
- **Important symbol/config**: `256K`.
- **Dependencies**: Parsed with unit suffix handling (`K`).
- **Integration role**: Verifies libvirt converts sysfs cache-size strings into structured XML/cache attributes.
- **Risks**: Unit parsing bugs (K/M handling, integer conversion), potential locale/format assumptions.
- **Study notes**: Check whether expected output normalizes to bytes or preserves readable units.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index2/type`
- **Purpose**: Cache type classification for this entry.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Combined with `level` to characterize cache semantics.
- **Integration role**: Ensures XML generation reflects unified cache (vs `Data`/`Instruction`) at L2.
- **Risks**: Case-sensitivity or enum-mapping errors could misclassify type.
- **Study notes**: Validate expected capabilities XML maps this to the correct internal cache-type enum/string.


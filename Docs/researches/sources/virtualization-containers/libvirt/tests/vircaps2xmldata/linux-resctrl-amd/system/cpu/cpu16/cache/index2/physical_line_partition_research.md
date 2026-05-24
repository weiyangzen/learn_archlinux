# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/physical_line_partition

Source group: `group-030112-f76c9970532b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache attribute `coherency_line_size` for `cpu16/cache/index2`.
- **Important config/symbol:** `64` (bytes per cache line).
- **Dependencies:** Consumed with other `index2/*` cache files in libvirt test input parsing.
- **Integration role:** Helps libvirt reconstruct cache geometry/capabilities for vircaps-to-XML conversion tests.
- **Risks/study notes:** Must stay consistent with set/way/size fields; line size mismatches can invalidate derived cache size checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/id`
- **Purpose:** Fixture for sysfs cache identifier.
- **Important config/symbol:** `32`.
- **Dependencies:** Interpreted alongside cache level/type/shared CPU metadata.
- **Integration role:** Supports stable cache-instance identification during topology modeling.
- **Risks/study notes:** ID semantics are kernel/platform-defined; tests should avoid assuming global uniqueness beyond fixture scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for this cache index.
- **Important config/symbol:** `2` (L2).
- **Dependencies:** Used with `type`, `size`, and sharing info to classify cache node.
- **Integration role:** Critical for correct XML cache-level emission.
- **Risks/study notes:** Wrong level would misclassify topology even if size math still looks valid.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/number_of_sets`
- **Purpose:** Fixture for cache set count.
- **Important config/symbol:** `2048`.
- **Dependencies:** Combined with line size, associativity, and partition to determine total capacity.
- **Integration role:** Enables geometry validation in parsers/converters.
- **Risks/study notes:** Should satisfy `line_size * sets * ways * partition == size`; here it does with current data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/physical_line_partition`
- **Purpose:** Fixture for physical line partition count.
- **Important config/symbol:** `1`.
- **Dependencies:** Multiplier in cache-capacity derivation.
- **Integration role:** Keeps cache geometry complete for sysfs-faithful test data.
- **Risks/study notes:** Non-1 values are uncommon in many environments; parser should still handle them generally.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important config/symbol:** `16,48`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Drives cache-sharing topology in capability XML.
- **Risks/study notes:** List/map divergence is a common fixture error source; keep both synchronized.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important config/symbol:** `00010000,00010000`.
- **Dependencies:** Kernel cpumap formatting conventions; should correspond to `shared_cpu_list`.
- **Integration role:** Exercises parser handling of cpumap representation, not just list form.
- **Risks/study notes:** Cpumap endianness/chunk interpretation bugs are easy to introduce; this fixture helps catch them.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/size`
- **Purpose:** Reported cache capacity.
- **Important config/symbol:** `1024K`.
- **Dependencies:** Should match geometry fields (`64 * 2048 * 8 * 1 = 1,048,576 bytes`).
- **Integration role:** Used directly in cache description output and indirectly for consistency checks.
- **Risks/study notes:** Unit parsing (`K`) must be handled correctly; binary-vs-decimal assumptions can break comparisons.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/type`
- **Purpose:** Cache functional type attribute.
- **Important config/symbol:** `Unified`.
- **Dependencies:** Interpreted with `level` to model cache behavior.
- **Integration role:** Affects emitted cache type semantics in libvirt capabilities XML.
- **Risks/study notes:** Parsers must preserve exact expected enum/string mapping from sysfs values.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs `uevent` file content in fixture tree.
- **Important config/symbol:** Empty content.
- **Dependencies:** None for cache geometry; may be traversed by generic file walkers.
- **Integration role:** Ensures tests tolerate present-but-empty sysfs files.
- **Risks/study notes:** Code should not treat empty `uevent` as parse failure unless explicitly required.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index2/ways_of_associativity`
- **Purpose:** Associativity value for this cache.
- **Important config/symbol:** `8` (8-way).
- **Dependencies:** Used with sets/line/partition for capacity geometry.
- **Integration role:** Contributes to complete L2 cache description in vircaps test conversion path.
- **Risks/study notes:** Must remain numerically consistent with `size`; parser should also handle special kernel values in other fixtures.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/physical_line_partition

Source group: `group-030119-4e6a9acbd258`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/coherency_line_size`
- **Purpose:** Fixture value mirroring Linux sysfs cache-line size for CPU17 cache `index2`.
- **Important config/symbol:** `64` (bytes per cache line).
- **Dependencies:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Used by `vircaps2xmldata` tests to validate cache topology parsing/serialization.
- **Risks:** Unit confusion (bytes vs KiB) can break derived-size checks.
- **Study note:** With other fields, this supports a 1 MiB cache calculation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/id`
- **Purpose:** Captures kernel-exposed cache ID for this cache instance.
- **Important config/symbol:** `33`.
- **Dependencies:** Meaningful only in relation to other CPUs/cache entries in the fixture.
- **Integration role:** Lets tests verify stable cache identity mapping.
- **Risks:** IDs are platform/kernel-dependent; over-assuming global meaning is unsafe.
- **Study note:** Treat as opaque identifier, not an arithmetic index.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config/symbol:** `2` (L2).
- **Dependencies:** Interacts with `type`, `size`, and sharing fields to model L2 behavior.
- **Integration role:** Drives capability XML generation for cache level metadata.
- **Risks:** Mislabeling level causes incorrect host topology exposure.
- **Study note:** `index2` here corresponds to an L2 entry in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/number_of_sets`
- **Purpose:** Records cache set count.
- **Important config/symbol:** `2048`.
- **Dependencies:** Combined with line size, partitions, and associativity for total size.
- **Integration role:** Enables consistency checks in parser logic.
- **Risks:** Parsing as string without numeric normalization can hide mismatches.
- **Study note:** `64 * 2048 * 1 * 8 = 1,048,576` bytes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/physical_line_partition`
- **Purpose:** Captures physical line partition count.
- **Important config/symbol:** `1`.
- **Dependencies:** Part of cache size formula.
- **Integration role:** Completes cache geometry data in test fixture.
- **Risks:** Rarely non-1 on many systems; code may accidentally hardcode assumptions.
- **Study note:** Here it is neutral (does not scale size).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important config/symbol:** `17,49`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Tests CPU-to-cache sharing topology export.
- **Risks:** Divergence from bitmap form can indicate fixture corruption.
- **Study note:** Indicates this L2 is shared by exactly two logical CPUs in this model.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask representation of shared CPUs.
- **Important config/symbol:** `00020000,00020000`.
- **Dependencies:** Must be interpreted with kernel bitmap formatting rules; corresponds to `shared_cpu_list`.
- **Integration role:** Verifies parser handles both list and map forms.
- **Risks:** Endianness/word-order misreads are a common parsing bug source.
- **Study note:** Keep bitmap parsing logic tested against known list equivalence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/size`
- **Purpose:** Declares cache capacity string.
- **Important config/symbol:** `1024K`.
- **Dependencies:** Should match computed geometry fields.
- **Integration role:** Serialized into capabilities output and compared in tests.
- **Risks:** `K` suffix parsing differences (`1000` vs `1024`) can cause off-by-factor errors.
- **Study note:** Geometry fields imply 1024 KiB, consistent with this value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/type`
- **Purpose:** Identifies cache content type.
- **Important config/symbol:** `Unified`.
- **Dependencies:** Interpreted with cache level to describe L2 organization.
- **Integration role:** Ensures XML output reports correct cache type semantics.
- **Risks:** Incorrect enum mapping (Instruction/Data/Unified) alters guest-visible capabilities.
- **Study note:** Unified L2 is typical for many AMD topologies.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs `uevent` contents.
- **Important config/symbol:** empty file.
- **Dependencies:** Usually optional for cache topology parsing.
- **Integration role:** Tests robustness when ancillary sysfs nodes are empty.
- **Risks:** Code assuming non-empty text may fail unexpectedly.
- **Study note:** Good negative/edge-case fixture element.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index2/ways_of_associativity`
- **Purpose:** Stores associativity (ways) for the cache.
- **Important config/symbol:** `8`.
- **Dependencies:** Part of size/geometry consistency with sets and line size.
- **Integration role:** Used in capability extraction to reflect cache structure.
- **Risks:** Treating as “fully associative” sentinel in generic code can mis-handle numeric values.
- **Study note:** Together with other geometry fields, validates the 1 MiB L2 definition.


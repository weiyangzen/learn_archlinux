# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/physical_line_partition

Source group: `group-030580-bb889f1909fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache line size for `cpu15/cache/index2`.
- **Important symbol/config:** `64` (bytes).
- **Dependencies:** Interpreted with `number_of_sets`, `physical_line_partition`, and `ways_of_associativity` to validate cache geometry.
- **Integration role:** Input to libvirt capability parsing tests (`vircaps2xml` path) that mirror host cache topology.
- **Risks:** Unit assumptions (bytes) must match parser expectations; wrong unit handling would skew derived cache size.
- **Study notes:** This matches common x86 cache line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/id`
- **Purpose:** Fixture cache identifier from sysfs.
- **Important symbol/config:** `66` (kernel-provided cache ID, platform-specific).
- **Dependencies:** Related to how parser groups/shared caches across CPUs.
- **Integration role:** Helps preserve deterministic cache identity in generated capabilities XML.
- **Risks:** ID semantics are kernel/topology dependent; tests should avoid over-assuming global stability beyond fixture scope.
- **Study notes:** Treat as opaque identifier, not hierarchical index.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/level`
- **Purpose:** Fixture cache level marker.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies:** Must align with `type`, `size`, and sharing fields for coherent topology modeling.
- **Integration role:** Drives cache-level reporting in capabilities output.
- **Risks:** Mislabeling level would produce incorrect topology semantics in XML and downstream scheduling logic.
- **Study notes:** `index2` is not guaranteed to mean L2; `level` is authoritative.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/number_of_sets`
- **Purpose:** Fixture set count for cache geometry.
- **Important symbol/config:** `2048` sets.
- **Dependencies:** Combined with line size/associativity/partition for size consistency checks.
- **Integration role:** Parser can use it for derived cache metrics validation.
- **Risks:** Parsing as string vs integer, or overflow/format issues in strict validators.
- **Study notes:** With other geometry values, resolves exactly to 2 MiB.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/physical_line_partition`
- **Purpose:** Fixture partition factor in cache size equation.
- **Important symbol/config:** `1`.
- **Dependencies:** Multiplies with line size, sets, ways.
- **Integration role:** Maintains fidelity with kernel sysfs cache model.
- **Risks:** Often ignored because frequently `1`; dropping it in parser logic could break non-1 platforms.
- **Study notes:** Keep handling generic even when fixture value is trivial.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important symbol/config:** `15,39`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Captures cache sharing/topology (likely SMT siblings sharing this L2 in fixture model).
- **Risks:** Parser must correctly handle comma-delimited CPU ranges/lists.
- **Study notes:** Cross-check with map confirms two CPUs are linked.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `0080,00008000`.
- **Dependencies:** Must be semantically equivalent to `shared_cpu_list` (`15` and `39`).
- **Integration role:** Exercises bitmask parsing path in topology detection.
- **Risks:** Endianness/chunk-order parsing bugs are common in CPU map handling.
- **Study notes:** Good fixture to verify list/map equivalence logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/size`
- **Purpose:** Kernel-reported cache capacity string.
- **Important symbol/config:** `2048K`.
- **Dependencies:** Should match computed geometry from other files.
- **Integration role:** Direct value likely emitted into capabilities XML or checked against derived values.
- **Risks:** String-unit parsing (`K`) vs binary/decimal interpretation mismatches.
- **Study notes:** `2048K` aligns with computed 2 MiB (`64*2048*1*16`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/type`
- **Purpose:** Cache functional type descriptor.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interacts with `level` to classify cache role (instruction/data/unified).
- **Integration role:** Influences XML representation of cache capabilities and potential policy decisions.
- **Risks:** Case-sensitive enum parsing issues if parser expects exact tokens.
- **Study notes:** Unified L2 is common; parser should still support separate I/D types.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent content.
- **Important symbol/config:** Empty file.
- **Dependencies:** None apparent for cache topology parsing.
- **Integration role:** Ensures test fixture includes realistic directory structure even when file is empty.
- **Risks:** Code that assumes non-empty uevent data may fail on legitimate empty content.
- **Study notes:** Useful edge case for robust file-reading logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity value for geometry/topology.
- **Important symbol/config:** `16` ways.
- **Dependencies:** Participates in derived size equation with line size/sets/partition.
- **Integration role:** Supports accurate cache characterization in capability conversion tests.
- **Risks:** Parser must handle numeric conversion and potential special values on other systems.
- **Study notes:** Here it validates a 16-way, 2 MiB L2 profile for CPUs 15/39.


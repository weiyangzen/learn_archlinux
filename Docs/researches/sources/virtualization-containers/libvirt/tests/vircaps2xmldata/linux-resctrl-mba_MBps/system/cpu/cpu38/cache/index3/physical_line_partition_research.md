# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/physical_line_partition

Source group: `group-030756-55957cd3d0ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/coherency_line_size`
- **Purpose:** Encodes cache line size for `cpu38` L3 cache entry.
- **Important value:** `64` (bytes), a key unit for cache geometry calculations.
- **Dependencies:** Linux sysfs cache topology conventions (`.../cache/index*/coherency_line_size`).
- **Integration role:** Used by libvirt test data parsing to reconstruct CPU cache capabilities in XML.
- **Risks / study notes:** If line size is inconsistent with other geometry fields, derived cache sizing logic can drift.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/id`
- **Purpose:** Cache identifier for this cache instance.
- **Important value:** `0`.
- **Dependencies:** Kernel-provided cache indexing/ID semantics.
- **Integration role:** Helps distinguish/cache-group entries when building topology.
- **Risks / study notes:** ID meaning is platform-specific; tests should avoid over-interpreting it beyond identity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/level`
- **Purpose:** Specifies cache hierarchy level.
- **Important value:** `3` (L3 cache).
- **Dependencies:** Sysfs `level` file semantics.
- **Integration role:** Drives capability output that differentiates L1/L2/L3 behavior and sharing scope.
- **Risks / study notes:** Wrong level would misclassify cache and break topology correctness.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/number_of_sets`
- **Purpose:** Cache geometry parameter (set count).
- **Important value:** `32768`.
- **Dependencies:** Combined with line size and associativity to infer total size.
- **Integration role:** Supports consistency of parsed cache metrics in generated XML.
- **Risks / study notes:** Must stay coherent with `size`, `ways_of_associativity`, and partitioning.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/physical_line_partition`
- **Purpose:** Physical line partition factor in cache geometry.
- **Important value:** `1`.
- **Dependencies:** Part of standard sysfs cache attribute set.
- **Integration role:** Included in size/shape interpretation for cache capability modeling.
- **Risks / study notes:** Non-1 values can materially change derived effective geometry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important value:** `0,2,4,...,46` (even CPUs only in this fixture).
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Critical for modeling cache sharing domains in topology export.
- **Risks / study notes:** Any mismatch vs map/list parser expectations can produce wrong NUMA/cache grouping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `5555,55555555` (hex mask format).
- **Dependencies:** Kernel cpumask encoding; parser must interpret comma-separated mask chunks correctly.
- **Integration role:** Machine-friendly source for shared-cache membership in capability extraction.
- **Risks / study notes:** Mask parsing bugs are easy here; should be cross-checked against `shared_cpu_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/size`
- **Purpose:** Declared total cache size.
- **Important value:** `30720K` (~30 MiB).
- **Dependencies:** Should match geometry fields.
- **Integration role:** Exported into capability XML as cache capacity.
- **Risks / study notes:** Here it is internally consistent: `32768 sets * 64B * 15 ways * 1 = 30 MiB`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/type`
- **Purpose:** Cache functional type.
- **Important value:** `Unified`.
- **Dependencies:** Standard sysfs cache typing (`Data`, `Instruction`, `Unified`).
- **Integration role:** Affects how libvirt reports cache characteristics to consumers.
- **Risks / study notes:** Mis-typing would alter expected XML and semantic interpretation by downstream tools.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata for this sysfs node.
- **Important value:** empty content.
- **Dependencies:** Optional file in sysfs trees.
- **Integration role:** Usually irrelevant for capability math; present for fixture completeness.
- **Risks / study notes:** Parsers should tolerate empty content without failing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important value:** `15` ways.
- **Dependencies:** Used with sets/line size/partition to validate capacity.
- **Integration role:** Core geometry input for cache capability reconstruction.
- **Risks / study notes:** Non-power-of-two associativity is valid on some hardware; tests should not assume powers of two.


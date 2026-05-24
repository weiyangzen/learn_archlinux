# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/physical_line_partition

Source group: `group-030769-2fe3d5ffa6d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache line size of `cpu4` `cache/index2`.
- **Important value:** `64` bytes.
- **Dependencies:** Read by libvirt capability parsing logic that mirrors `/sys/devices/system/cpu/.../cache/...`.
- **Integration role:** Contributes to derived cache geometry and guest/host CPU topology reporting.
- **Risks:** Unit ambiguity would break calculations, but `64` is standard and consistent with other geometry fields.
- **Study notes:** Pairs with `number_of_sets`, `ways_of_associativity`, and `size` for consistency checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/id`
- **Purpose:** Cache ID fixture for this cache object.
- **Important value:** `4`.
- **Dependencies:** Consumers may use `id` to correlate shared caches across CPUs.
- **Integration role:** Distinguishes this cache instance from others in the synthetic sysfs tree.
- **Risks:** ID semantics can vary by kernel/platform; tests should avoid over-assuming global uniqueness.
- **Study notes:** Should be interpreted alongside `shared_cpu_list/map`, not in isolation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `2` (L2).
- **Dependencies:** Used by topology/capability formatters to label cache level correctly.
- **Integration role:** Ensures test path models an L2 cache entry at `index2`.
- **Risks:** Mislabeling level would produce incorrect capability XML and scheduling assumptions.
- **Study notes:** Validate level/type alignment (`L2` + `Unified`) in parser expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/number_of_sets`
- **Purpose:** Cache geometry field for set count.
- **Important value:** `2048`.
- **Dependencies:** Combined with line size and associativity for size validation.
- **Integration role:** Supports realistic cache descriptor generation in test conversion flow.
- **Risks:** Inconsistent geometry can expose parser bugs or cause false negatives.
- **Study notes:** `2048 sets * 16 ways * 64B = 2,097,152B` (matches `2048K`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/physical_line_partition`
- **Purpose:** Sysfs cache partitioning parameter fixture.
- **Important value:** `1`.
- **Dependencies:** Part of standard cache geometry metadata read from sysfs.
- **Integration role:** Indicates no extra sub-line partitioning in this cache model.
- **Risks:** Often ignored by higher layers; accidental parser assumptions may miss non-1 cases.
- **Study notes:** Keep as baseline/simple case in fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Important value:** `4,28`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Encodes cache-sharing topology (likely SMT siblings sharing L2 on this platform model).
- **Risks:** Mismatch with map or CPU numbering format can break topology assertions.
- **Study notes:** Cross-check with bitmask form for parser robustness tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important value:** `0000,10000010`.
- **Dependencies:** Kernel-style cpumap parsing in libvirt test path.
- **Integration role:** Machine-readable topology source corresponding to `shared_cpu_list`.
- **Risks:** Endianness/word-splitting interpretation errors are common in cpumask handling.
- **Study notes:** `0x10000010` corresponds to CPUs 4 and 28, matching `shared_cpu_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/size`
- **Purpose:** Advertised cache capacity.
- **Important value:** `2048K`.
- **Dependencies:** Compared against derived geometry fields by sanity checks.
- **Integration role:** Feeds capability XML cache-size output in tests.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can introduce subtle mismatches.
- **Study notes:** Numerically consistent with sets/ways/line-size product (2 MiB total).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies:** Used to label instruction/data behavior in exported capabilities.
- **Integration role:** Signals combined instruction+data cache at this level.
- **Risks:** Wrong type impacts scheduling/tuning logic that distinguishes I/D/Unified caches.
- **Study notes:** Consistent with typical modern L2 organization.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs `uevent` node in fixture tree.
- **Important value:** empty content.
- **Dependencies:** Presence may matter more than content for directory completeness.
- **Integration role:** Keeps fixture structurally faithful to real sysfs cache directories.
- **Risks:** If parser unexpectedly requires non-empty data, this fixture catches that assumption.
- **Study notes:** Treat as non-semantic in this dataset unless explicitly consumed.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity metadata.
- **Important value:** `16`.
- **Dependencies:** Used with sets and line size for capacity consistency.
- **Integration role:** Defines cache structure expected in generated capability output.
- **Risks:** Parser may mishandle special values on some systems (e.g., fully associative markers), though `16` is straightforward.
- **Study notes:** Completes the geometry tuple validating the `2048K` size.


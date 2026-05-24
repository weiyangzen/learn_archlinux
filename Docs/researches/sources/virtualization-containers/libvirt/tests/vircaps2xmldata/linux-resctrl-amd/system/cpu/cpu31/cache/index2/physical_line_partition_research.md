# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/physical_line_partition

Source group: `group-030231-ec05c03e067b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for `cpu31` cache `index2`.
- **Important value:** `64` bytes.
- **Dependencies/Integration role:** Used with sets/ways/partitions to reconstruct cache geometry in libvirt capability parsing tests.
- **Risks:** Unit confusion (bytes vs bits) would break computed cache-size validation.
- **Study notes:** Matches common x86_64 line size expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/id`
- **Purpose:** Stable kernel-exposed identifier for this cache instance.
- **Important value:** `43`.
- **Dependencies/Integration role:** Helps preserve per-cache identity when mapping sysfs cache entries during test fixture ingestion.
- **Risks:** Treating this as globally stable across machines can be wrong; it is fixture-specific.
- **Study notes:** Best treated as opaque metadata, not semantic cache level/type info.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/level`
- **Purpose:** Indicates hierarchy level of this cache.
- **Important value:** `2` (L2).
- **Dependencies/Integration role:** Core selector for capability XML output (L1/L2/L3 placement logic).
- **Risks:** Misread level causes incorrect topology/capabilities representation.
- **Study notes:** Consistent with other geometry values that look like per-core-pair L2.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/number_of_sets`
- **Purpose:** Cache geometry parameter.
- **Important value:** `2048` sets.
- **Dependencies/Integration role:** Combined with line size, partitions, and associativity for total size derivation.
- **Risks:** Parser integer handling errors can skew size computation.
- **Study notes:** Participates in exact 1 MiB reconstruction with other fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/physical_line_partition`
- **Purpose:** Cache geometry partition multiplier.
- **Important value:** `1`.
- **Dependencies/Integration role:** Multiplier in cache size formula.
- **Risks:** Ignoring this field is usually harmless here (`1`) but unsafe generically.
- **Study notes:** Formula term present even when neutral.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important value:** `31,63`.
- **Dependencies/Integration role:** Defines cache-sharing topology used in capabilities/topology tests.
- **Risks:** Incorrect parsing of CSV ranges/lists can mis-assign shared caches.
- **Study notes:** Indicates this L2 is shared by exactly two logical CPUs in fixture data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `80000000,80000000`.
- **Dependencies/Integration role:** Machine-parsable equivalent of `shared_cpu_list`; useful for cross-checking parser correctness.
- **Risks:** Endianness/word-order mistakes in cpumask parsing are a common bug source.
- **Study notes:** Corresponds to bits for CPU `31` and `63`, matching `shared_cpu_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/size`
- **Purpose:** Kernel-reported cache capacity.
- **Important value:** `1024K`.
- **Dependencies/Integration role:** Direct size consumed by capability XML generation and compared against derived geometry.
- **Risks:** Decimal-vs-binary `K` interpretation can cause off-by-factor reporting.
- **Study notes:** Geometry check: `64 * 2048 * 1 * 8 = 1,048,576 bytes` = `1024K` (binary KiB-style).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/type`
- **Purpose:** Cache functional type classification.
- **Important value:** `Unified`.
- **Dependencies/Integration role:** Drives XML attributes for instruction/data/unified cache typing.
- **Risks:** Misclassification changes guest-visible capability description.
- **Study notes:** Fits L2 unified behavior in many AMD/x86 layouts.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/uevent`
- **Purpose:** Optional uevent metadata file in sysfs cache node.
- **Important value:** empty content.
- **Dependencies/Integration role:** Presence/emptiness handling test: parser should tolerate empty file.
- **Risks:** Code that assumes non-empty key/value lines may fail or emit noise.
- **Study notes:** Useful edge case for robust file-reading paths.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index2/ways_of_associativity`
- **Purpose:** Associativity geometry parameter.
- **Important value:** `8` ways.
- **Dependencies/Integration role:** Combined with sets/line size/partition to compute total cache size and characterize cache behavior.
- **Risks:** Treating `0`/special values incorrectly in generic parsers; here it is a normal numeric case.
- **Study notes:** Consistent with the reported `1024K` when combined with other geometry fields.


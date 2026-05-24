# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/physical_line_partition

Source group: `group-030105-44d6f42cdfe3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size at `cpu15/cache/index2`.
- **Important symbol/config:** `64` (bytes), standard cache coherence granularity.
- **Dependencies:** Must be interpreted with `number_of_sets`, `ways_of_associativity`, and `size` for consistency checks.
- **Integration role:** Used by libvirt capability parsing tests to model cache geometry inputs.
- **Risks:** Parser bugs if code assumes non-empty units or different numeric bases.
- **Study notes:** `64` aligns with typical x86 cache-line expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Important symbol/config:** `11`.
- **Dependencies:** Related to cache topology indexing (`index2`) but not necessarily equal to index number.
- **Integration role:** Lets tests verify libvirt handles cache IDs independently from directory naming.
- **Risks:** Incorrect assumptions that `id == index` can cause topology mislabeling.
- **Study notes:** Good case for validating identity-vs-position handling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `2` (L2).
- **Dependencies:** Must match semantic expectations from `type`, `size`, and sharing fields.
- **Integration role:** Drives XML capability output fields for cache level classification.
- **Risks:** Hardcoded L1/L3 assumptions in parser logic.
- **Study notes:** Confirms this fixture exercises non-L1/non-L3 path.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/number_of_sets`
- **Purpose:** Cache geometry: number of indexable sets.
- **Important symbol/config:** `2048`.
- **Dependencies:** Combines with line size and associativity to derive capacity.
- **Integration role:** Used in geometry-to-size validation paths.
- **Risks:** Integer parsing or overflow issues in derived-size computation.
- **Study notes:** With other values here, computes exactly 1 MiB.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/physical_line_partition`
- **Purpose:** Physical line partition factor.
- **Important symbol/config:** `1`.
- **Dependencies:** Multiplier in effective cache capacity formula.
- **Integration role:** Ensures parser supports partition field even when neutral.
- **Risks:** Ignoring this field can break correctness on non-`1` fixtures/hardware.
- **Study notes:** Neutral value simplifies cross-checks while retaining field coverage.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important symbol/config:** `15,47`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Tests topology sharing relationships in capability generation.
- **Risks:** Parser may mishandle comma lists, ranges, or sparse siblings.
- **Study notes:** Indicates this L2 is shared by two logical CPUs (likely SMT siblings).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask representation of CPUs sharing this cache.
- **Important symbol/config:** `00008000,00008000`.
- **Dependencies:** Must be semantically equivalent to `shared_cpu_list` (`15,47`).
- **Integration role:** Exercises bitmask parsing path, not just list parsing path.
- **Risks:** Endianness/chunk-order interpretation bugs when decoding multiword masks.
- **Study notes:** Useful fixture for validating map/list consistency logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/size`
- **Purpose:** Reported cache capacity string.
- **Important symbol/config:** `1024K`.
- **Dependencies:** Should match derived geometry from sets/line/ways/partition.
- **Integration role:** Tests unit-suffixed size parsing and XML emission.
- **Risks:** K-vs-KiB interpretation drift; string parsing edge cases.
- **Study notes:** Cross-check: `2048 * 64 * 8 * 1 = 1,048,576 bytes` = `1024K` (consistent).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/type`
- **Purpose:** Cache functional type classification.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interacts with `level` and consumer logic that distinguishes instruction/data/unified caches.
- **Integration role:** Ensures libvirt emits correct cache type metadata in capabilities XML.
- **Risks:** Case-sensitive string handling or unsupported enum mapping.
- **Study notes:** Important for avoiding incorrect split-cache assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent content.
- **Important symbol/config:** Empty file.
- **Dependencies:** None functionally for cache geometry; mainly parser robustness.
- **Integration role:** Verifies code tolerates missing/empty auxiliary sysfs data.
- **Risks:** Null/empty-string handling bugs if code assumes populated uevent text.
- **Study notes:** Negative/edge fixture value; should not affect capability output.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity degree.
- **Important symbol/config:** `8`.
- **Dependencies:** Used with sets and line size for capacity derivation.
- **Integration role:** Part of core cache geometry consumed by vircaps conversion tests.
- **Risks:** Misparsing on unusual values (e.g., fully associative markers on other systems).
- **Study notes:** Here it yields a conventional 8-way 1 MiB L2 profile.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/physical_line_partition

Source group: `group-030804-b837dfa3d115`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size of CPU44 cache `index2`.
- **Important symbol/config:** `64` bytes.
- **Dependencies:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` for capacity math.
- **Integration role:** Used by libvirt test input parsing (`vircaps2xml` path) to model cache geometry.
- **Risks:** Unit assumptions (bytes) must remain consistent; parser bugs can mis-handle numeric text.
- **Study note:** `64` is typical x86 cache line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/id`
- **Purpose:** Cache identifier for this cache index entry.
- **Important symbol/config:** `5`.
- **Dependencies:** Must be interpreted in context of this CPU’s cache index directory.
- **Integration role:** Helps preserve stable cache identity in generated capabilities data.
- **Risks:** Treating `id` as globally unique across all CPUs can be wrong.
- **Study note:** In sysfs, `id` is kernel-provided and platform-dependent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `2` (L2).
- **Dependencies:** Should align with `size`, `type`, and sharing metadata.
- **Integration role:** Drives how libvirt represents cache topology in capabilities XML.
- **Risks:** Mislabeling level changes topology semantics and placement/scheduling logic.
- **Study note:** L2 being shared by two CPUs here is consistent with SMT/core-pair designs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/number_of_sets`
- **Purpose:** Cache geometry parameter (set count).
- **Important symbol/config:** `2048`.
- **Dependencies:** Combined with line size, associativity, partitioning for total size.
- **Integration role:** Enables deterministic reconstruction of cache capacity/shape by parser/tests.
- **Risks:** Integer parsing or overflow mistakes in tooling.
- **Study note:** Cross-check: `2048 * 16 * 64 * 1 = 2,097,152` bytes (`2048K`), matching `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/physical_line_partition`
- **Purpose:** Partition factor in cache size formula.
- **Important symbol/config:** `1`.
- **Dependencies:** Used with sets/ways/line size.
- **Integration role:** Confirms no extra partition multiplier beyond normal lines.
- **Risks:** Some codepaths may ignore this field assuming always `1`.
- **Study note:** Value `1` makes size derivation straightforward.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important symbol/config:** `20,44`.
- **Dependencies:** Should match `shared_cpu_map`.
- **Integration role:** Used by topology parsing to map shared caches to CPU siblings/peers.
- **Risks:** List parsing edge cases (ranges, commas, whitespace) across platforms.
- **Study note:** Indicates this L2 is shared by CPUs 20 and 44.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask representation of CPUs sharing this cache.
- **Important symbol/config:** `1000,00100000`.
- **Dependencies:** Must be consistent with `shared_cpu_list`.
- **Integration role:** Machine-oriented topology source; parser may prefer mask over list.
- **Risks:** Bit ordering/chunk ordering interpretation is easy to get wrong; portability issue.
- **Study note:** Validate parser behavior against both map and list to prevent mismatches.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/size`
- **Purpose:** Reported cache capacity string.
- **Important symbol/config:** `2048K`.
- **Dependencies:** Should match derived size from geometry files.
- **Integration role:** Directly feeds capability output fields and test expectations.
- **Risks:** Unit suffix handling (`K` vs KiB interpretation) can cause subtle diffs.
- **Study note:** Here it is internally consistent with the geometry-derived 2 MiB total.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/type`
- **Purpose:** Cache usage classification.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interacts with level and capacity when building cache descriptors.
- **Integration role:** Affects emitted cache type in capability XML (vs Data/Instruction split).
- **Risks:** Enum/string normalization bugs (case sensitivity, unexpected values).
- **Study note:** Unified L2 is common and expected for many modern CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important symbol/config:** Empty content.
- **Dependencies:** None in this fixture content.
- **Integration role:** Ensures parser tolerates empty optional sysfs files.
- **Risks:** Code that assumes non-empty `uevent` may fail or mis-parse.
- **Study note:** Empty file is a useful negative/edge-case test input.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important symbol/config:** `16`.
- **Dependencies:** Part of size/geometry equation with sets and line size.
- **Integration role:** Influences modeled cache shape in capabilities conversion tests.
- **Risks:** Some architectures expose non-power-of-two or special values; parser should stay generic.
- **Study note:** `16-way` aligns with the reported 2 MiB L2 configuration in this fixture.


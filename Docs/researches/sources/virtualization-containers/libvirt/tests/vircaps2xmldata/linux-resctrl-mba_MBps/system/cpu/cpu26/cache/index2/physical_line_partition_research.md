# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/physical_line_partition

Source group: `group-030664-44ebeba9770a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size at `cpu26/cache/index2`.
- **Important config/symbol:** `64` bytes.
- **Dependencies/integration:** Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to represent total cache geometry for libvirt capability parsing tests.
- **Risks:** If mismatched with other geometry files, derived cache size checks can fail.
- **Study notes:** Here, 64B is typical and consistent with x86 cache modeling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/id`
- **Purpose:** Fixture cache identifier for this cache index entry.
- **Important config/symbol:** `6`.
- **Dependencies/integration:** Parsed as cache metadata alongside `level`/`type`; may be used for stable ordering or identity in generated capabilities XML.
- **Risks:** ID meaning is kernel/sysfs-defined; overinterpreting semantic meaning in tests can make fixtures brittle.
- **Study notes:** Treat as opaque metadata unless parser logic explicitly depends on numeric relationships.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for this index.
- **Important config/symbol:** `2` (L2).
- **Dependencies/integration:** Interpreted with `type=Unified` and `shared_cpu_*` to describe L2 sharing topology in capabilities conversion.
- **Risks:** Wrong level can misclassify cache topology and affect NUMA/scheduling-related capability output.
- **Study notes:** `index2` here maps to level 2, not necessarily a direct index→level rule globally.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/number_of_sets`
- **Purpose:** Cache geometry fixture: set count.
- **Important config/symbol:** `2048`.
- **Dependencies/integration:** Combined with line size, associativity, and partitions to compute cache size.
- **Risks:** Inconsistency with `size` file can expose parser or fixture drift.
- **Study notes:** `2048 * 64 * 16 * 1 = 2,097,152` bytes, matching `2048K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/physical_line_partition`
- **Purpose:** Cache geometry fixture: physical partitions per line.
- **Important config/symbol:** `1`.
- **Dependencies/integration:** Multiplier in cache size derivation formula.
- **Risks:** Non-1 values are less common; parser assumptions may fail if code implicitly expects `1`.
- **Study notes:** Value is internally consistent with reported total size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important config/symbol:** `2,26`.
- **Dependencies/integration:** Should align with `shared_cpu_map`; informs cache sharing topology in capability XML.
- **Risks:** List/map mismatch can create ambiguous topology interpretation in tests.
- **Study notes:** Indicates this L2 is shared by CPUs 2 and 26 in the fixture topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbol:** `0000,04000004`.
- **Dependencies/integration:** Machine-parsed counterpart to `shared_cpu_list`; parser may prefer map for deterministic decoding.
- **Risks:** Bit ordering/format differences across kernels can be a portability edge case.
- **Study notes:** Should represent the same CPUs as list (`2,26`), providing cross-check coverage.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/size`
- **Purpose:** Reported cache capacity string.
- **Important config/symbol:** `2048K`.
- **Dependencies/integration:** Compared against or derived from geometry fields during capability extraction validation.
- **Risks:** Unit parsing (`K`) must be handled correctly; decimal vs binary assumptions can cause subtle errors.
- **Study notes:** Geometry files compute exactly 2 MiB, consistent with this value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/type`
- **Purpose:** Cache functional type descriptor.
- **Important config/symbol:** `Unified`.
- **Dependencies/integration:** Combined with `level` to classify cache nodes in output XML.
- **Risks:** Incorrect type mapping can alter guest-visible host capability semantics.
- **Study notes:** Unified L2 aligns with many modern CPU designs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important config/symbol:** empty content.
- **Dependencies/integration:** Usually non-essential for cache topology conversion; presence tests handling of optional/empty files.
- **Risks:** Parsers that assume non-empty text may crash or mis-handle fixtures.
- **Study notes:** Empty file is a useful robustness case in test data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index2/ways_of_associativity`
- **Purpose:** Cache geometry fixture: associativity.
- **Important config/symbol:** `16` ways.
- **Dependencies/integration:** Core input for derived size and cache characterization.
- **Risks:** If parser treats non-numeric tokens (common in some sysfs cases like “0” or “fully associative”) poorly, tests may miss edge handling.
- **Study notes:** With other geometry fields, yields a consistent 2 MiB unified L2 definition.


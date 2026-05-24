# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/physical_line_partition

Source group: `group-030636-6afbc0ea4d14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/coherency_line_size`

- **Purpose:** Fixture value mirroring sysfs cache line size for `cpu22/index2`.
- **Important symbols/config:** `64` bytes cache line.
- **Dependencies:** Interpreted together with `size`, `number_of_sets`, and `ways_of_associativity`.
- **Integration role:** Helps libvirt test capability parsing/serialization of cache topology.
- **Risks:** Unit ambiguity if parser assumes non-byte units.
- **Study notes:** Typical x86 line size; good anchor for consistency checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/id`

- **Purpose:** Cache instance identifier in the fixture.
- **Important symbols/config:** `3` (cache ID).
- **Dependencies:** Correlates with shared cache domain files (`shared_cpu_list/map`).
- **Integration role:** Used to distinguish cache objects when building capabilities XML.
- **Risks:** ID semantics can differ by kernel/platform; tests must avoid overfitting meaning.
- **Study notes:** Treat as opaque identifier unless code explicitly interprets it.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/level`

- **Purpose:** Defines cache hierarchy level in fixture.
- **Important symbols/config:** `2` (L2).
- **Dependencies:** Interpreted with `type=Unified` and size/associativity geometry.
- **Integration role:** Drives capability output for cache level labeling.
- **Risks:** Misclassification if parser maps `index2` directly to level without reading this file.
- **Study notes:** Linux cache `index*` is not guaranteed to equal level.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/number_of_sets`

- **Purpose:** Cache geometry parameter.
- **Important symbols/config:** `2048` sets.
- **Dependencies:** With line size (`64`) and associativity (`16`) implies `2048K` total size.
- **Integration role:** Validates geometry parsing and potential derived checks in tests/tools.
- **Risks:** If parser computes size, integer/unit handling bugs may surface.
- **Study notes:** Formula: sets × ways × line size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/physical_line_partition`

- **Purpose:** Sysfs-reported physical line partition factor.
- **Important symbols/config:** `1`.
- **Dependencies:** Part of cache geometry metadata; usually combined with other cache attributes.
- **Integration role:** Ensures parser handles less-used cache fields.
- **Risks:** Often ignored in consumers; silent drop may reduce fidelity.
- **Study notes:** Value `1` is common; edge cases may use other values.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/shared_cpu_list`

- **Purpose:** Human-readable CPU sharing domain for this cache.
- **Important symbols/config:** `22,46`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Critical for topology grouping in generated capabilities.
- **Risks:** List parsing bugs (ranges, commas) can break cache-sharing detection.
- **Study notes:** Indicates this L2 is shared by exactly two logical CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/shared_cpu_map`

- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important symbols/config:** `4000,00400000`.
- **Dependencies:** Equivalent domain as `shared_cpu_list=22,46`.
- **Integration role:** Exercises mask parsing path in capability detection.
- **Risks:** Endianness/chunk-order assumptions can cause wrong CPU mapping.
- **Study notes:** Good cross-check target against list representation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/size`

- **Purpose:** Cache capacity string from sysfs fixture.
- **Important symbols/config:** `2048K`.
- **Dependencies:** Should match derived geometry from sets/ways/line size.
- **Integration role:** Input for capability XML cache size fields.
- **Risks:** Parsing suffixes (`K`, `M`) incorrectly can skew reported topology.
- **Study notes:** Here equals 2 MiB, consistent with other geometry files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/type`

- **Purpose:** Cache type classification.
- **Important symbols/config:** `Unified`.
- **Dependencies:** Combined with `level` to describe L2 unified cache.
- **Integration role:** Affects emitted cache type tags/attributes in capability output.
- **Risks:** Case-sensitive parsing or unexpected type strings may regress portability.
- **Study notes:** Common values are `Data`, `Instruction`, `Unified`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/uevent`

- **Purpose:** Placeholder for sysfs uevent metadata in fixture.
- **Important symbols/config:** Empty content.
- **Dependencies:** Typically optional; many parsers should ignore it.
- **Integration role:** Verifies test harness tolerates empty auxiliary files.
- **Risks:** Code that assumes non-empty reads may fail unexpectedly.
- **Study notes:** Good negative/empty-field robustness signal.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index2/ways_of_associativity`

- **Purpose:** Cache associativity metadata.
- **Important symbols/config:** `16` ways.
- **Dependencies:** With sets and line size, validates `size=2048K`.
- **Integration role:** Supports accurate cache characteristic export in capabilities XML.
- **Risks:** Special values (e.g., fully associative markers) may need distinct handling; this fixture uses normal numeric case.
- **Study notes:** Typical for modern L2; useful for parser numeric-path tests.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/physical_line_partition

Source group: `group-030768-3774c2e36f40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/coherency_line_size`
- **Purpose:** Fixture for Linux sysfs cache line size at `cpu4/cache/index1`.
- **Important value:** `64` (bytes per cache line).
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, `size`.
- **Integration role:** Input to libvirt capability-to-XML test data modeling cache geometry.
- **Risks:** Unit mistakes (bytes vs bits) would corrupt derived cache size checks.
- **Study notes:** With current sibling fields, geometry is internally consistent for a 32K cache.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Important value:** `4`.
- **Dependencies:** Mostly kernel/sysfs metadata; weak semantic meaning alone.
- **Integration role:** Preserves realistic per-cache metadata for parser fidelity.
- **Risks:** Over-interpreting `id` as stable cross-host identity can be wrong.
- **Study notes:** Treat as opaque test input unless parser explicitly uses it.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `1` (L1 cache).
- **Dependencies:** Must be read together with `type` (`Instruction`) to classify as L1I.
- **Integration role:** Drives capability classification in generated XML.
- **Risks:** Mislabeling level changes topology interpretation.
- **Study notes:** `level=1` + `type=Instruction` is a key pairing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/number_of_sets`
- **Purpose:** Sysfs cache geometry field.
- **Important value:** `64` sets.
- **Dependencies:** Combined with line size, associativity, and partition to validate `size`.
- **Integration role:** Enables realistic cache math in fixture-driven tests.
- **Risks:** Parser bugs in integer handling can break derived calculations.
- **Study notes:** `64 * 64 * 8 * 1 = 32768` bytes, matching `32K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/physical_line_partition`
- **Purpose:** Partition factor for physical cache line accounting.
- **Important value:** `1`.
- **Dependencies:** Multiplier in cache size derivation.
- **Integration role:** Completes geometry tuple expected by sysfs consumers.
- **Risks:** Often assumed constant; non-1 values could expose parser assumptions.
- **Study notes:** Here it is neutral (`1`), simplifying size verification.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing mask for this cache.
- **Important value:** `4,28`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Encodes cache sharing topology used by capability probes.
- **Risks:** List/map mismatch can indicate broken fixture or parser conversion.
- **Study notes:** Suggests this L1I is shared between sibling threads (likely SMT pair).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0000,10000010`.
- **Dependencies:** Must align semantically with `shared_cpu_list` (`4,28`).
- **Integration role:** Tests parser handling of kernel-style cpumap formatting.
- **Risks:** Endianness/bit-order parsing errors are common in cpumap decoding.
- **Study notes:** Good candidate for cross-check tests against parsed CPU list output.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/size`
- **Purpose:** Reported cache capacity string from sysfs.
- **Important value:** `32K`.
- **Dependencies:** Should match geometry-derived bytes from other files.
- **Integration role:** Direct value likely emitted into capability XML or validation paths.
- **Risks:** String-unit parsing (`K`, `M`) can be error-prone.
- **Study notes:** Consistent with `sets * ways * line_size * partition = 32 KiB`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/type`
- **Purpose:** Cache type classification.
- **Important value:** `Instruction`.
- **Dependencies:** Interacts with `level` to label this as L1 instruction cache.
- **Integration role:** Affects how libvirt represents cache roles in capabilities.
- **Risks:** String matching/case sensitivity can cause misclassification.
- **Study notes:** Confirms `index1` here is I-cache, not data/unified cache.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs tree.
- **Important value:** Empty content.
- **Dependencies:** Usually optional for capability extraction.
- **Integration role:** Keeps fixture tree structurally faithful to sysfs layout.
- **Risks:** Consumers assuming non-empty uevent data may fail unexpectedly.
- **Study notes:** Empty file is useful to test robustness against absent metadata.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index1/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important value:** `8` (8-way set associative).
- **Dependencies:** Used with sets/line size/partition for size consistency.
- **Integration role:** Part of hardware topology realism in test fixtures.
- **Risks:** Incorrect parsing as string/non-numeric can break downstream math.
- **Study notes:** Final geometry component confirming 32K L1I profile.


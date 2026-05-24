# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/physical_line_partition

Source group: `group-030495-ea52cf209b9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/coherency_line_size)
- **Purpose:** Fixture for Linux sysfs L1D cache line size on `cpu9/index0`.
- **Value / config:** `64` bytes (standard x86 cache line width).
- **Dependencies:** Interpreted with `size`, `ways_of_associativity`, `number_of_sets` during cache topology parsing.
- **Integration role:** Helps `vircaps2xml` tests validate cache capability serialization for AMD + resctrl fixture.
- **Risks:** If inconsistent with other cache geometry fields, tests can encode unrealistic hardware.
- **Study notes:** Cross-check formula: `line_size * sets * ways ≈ cache size`.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/id)
- **Purpose:** Stable cache object identifier from sysfs fixture.
- **Value / config:** `25`.
- **Dependencies:** Used alongside `level`/`type` to distinguish cache instances.
- **Integration role:** Supports deterministic cache-node mapping in capability extraction tests.
- **Risks:** ID semantics can vary across kernels/platforms; hardcoded fixture must stay internally consistent.
- **Study notes:** Treat as opaque identifier, not an arithmetic field.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/level)
- **Purpose:** Cache hierarchy level for this cache index.
- **Value / config:** `1` (L1).
- **Dependencies:** Coupled with `type=Data` to represent L1D specifically.
- **Integration role:** Ensures generated caps correctly place this cache in hierarchy.
- **Risks:** Wrong level can misrepresent topology and invalidate expected XML.
- **Study notes:** Verify neighboring indexes (not provided here) likely represent L1I/L2/L3.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/number_of_sets)
- **Purpose:** Sysfs cache geometry: number of sets.
- **Value / config:** `64`.
- **Dependencies:** Geometry tuple with `coherency_line_size` and `ways_of_associativity`.
- **Integration role:** Enables parsers/tests to compute/validate effective cache capacity.
- **Risks:** Mismatch with `size` introduces impossible cache parameters.
- **Study notes:** Here `64 * 64 * 8 = 32768` bytes, matching `32K`.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/physical_line_partition)
- **Purpose:** Physical partition count per cache line.
- **Value / config:** `1` (no sub-partitioning).
- **Dependencies:** Part of kernel cache metadata set; generally read with geometry fields.
- **Integration role:** Preserves fidelity of sysfs snapshot for conversion tests.
- **Risks:** Rarely used field; parsers may ignore or mishandle if unexpected values appear.
- **Study notes:** Good sentinel for “normal” cache configuration in fixtures.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/shared_cpu_list)
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Value / config:** `9,41`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Indicates cache sharing topology (likely SMT siblings sharing L1D).
- **Risks:** Inconsistency with map string can break parser assumptions/tests.
- **Study notes:** Useful for validating thread/core relationship encoding.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/shared_cpu_map)
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Value / config:** `00000200,00000200`.
- **Dependencies:** Binary equivalent of `shared_cpu_list`.
- **Integration role:** Exercises bitmask parsing path in capability discovery.
- **Risks:** Endianness/segment interpretation bugs can mis-map CPUs.
- **Study notes:** Keep paired validation with `shared_cpu_list` in fixture checks.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/size)
- **Purpose:** Reported cache capacity string.
- **Value / config:** `32K`.
- **Dependencies:** Should match computed size from sets/ways/line size.
- **Integration role:** Direct input for XML capability cache size fields.
- **Risks:** Unit parsing (`K` vs KiB handling) can cause subtle conversion errors.
- **Study notes:** Confirm parser normalizes units consistently across fixtures.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/type)
- **Purpose:** Cache functional type classification.
- **Value / config:** `Data`.
- **Dependencies:** Combined with `level` to denote L1 data cache.
- **Integration role:** Influences capability XML attributes and cache categorization logic.
- **Risks:** Wrong type can swap instruction/data semantics in generated caps.
- **Study notes:** Expect sibling index entry for `Instruction` on many CPUs.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/uevent)
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Value / config:** Empty content.
- **Dependencies:** Typically optional in parsers.
- **Integration role:** Confirms test path tolerates empty/non-essential sysfs files.
- **Risks:** Code that assumes non-empty `uevent` could fail on realistic snapshots.
- **Study notes:** Good negative-case fixture element for robustness.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu9/cache/index0/ways_of_associativity)
- **Purpose:** Cache associativity metadata.
- **Value / config:** `8` (8-way set associative).
- **Dependencies:** Core geometry field with `number_of_sets` and line size.
- **Integration role:** Helps capability logic represent realistic cache characteristics.
- **Risks:** Out-of-sync geometry yields contradictory fixture data.
- **Study notes:** Together with other fields, reconstructs exactly `32 KiB` L1D.


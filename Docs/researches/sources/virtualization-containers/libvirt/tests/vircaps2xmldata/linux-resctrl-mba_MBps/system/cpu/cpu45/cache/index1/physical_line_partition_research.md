# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index1/physical_line_partition

Source group: `group-030810-c8c85fff6630`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
- **Purpose:** Sysfs cache attribute for CPU45 `index1`; reports cache line size used for coherence.
- **Key value:** `64` (bytes), typical x86 line size.
- **Dependencies:** Kernel cache topology export under `/sys/devices/system/cpu/.../cache`.
- **Integration role:** Test fixture input for libvirt capability parsing; contributes to generated cache descriptors.
- **Risks:** Unit ambiguity if parser assumes non-byte units; mismatches would affect modeled cache geometry.
- **Study notes:** Cross-check with `size`, `number_of_sets`, and `ways_of_associativity` for internal consistency.

### `id`
- **Purpose:** Cache instance identifier for this cache index.
- **Key value:** `69`.
- **Dependencies:** Kernel-assigned cache ID semantics (not guaranteed stable across hardware/boots).
- **Integration role:** Helps distinguish shared cache instances in topology reconstruction.
- **Risks:** Treating `id` as globally stable can create brittle tests outside fixed fixtures.
- **Study notes:** Interpret as fixture-local identity, not portable hardware identity.

### `level`
- **Purpose:** Cache hierarchy level for CPU45 `index1`.
- **Key value:** `1` (L1).
- **Dependencies:** Kernel CPU cache reporting.
- **Integration role:** Drives libvirt cache-level capability output (L1 vs L2/L3).
- **Risks:** Wrong level classification would misrepresent guest-visible host capabilities.
- **Study notes:** Correlates with `type=Instruction` and `size=32K`, consistent with L1I.

### `number_of_sets`
- **Purpose:** Number of cache sets for this cache.
- **Key value:** `64`.
- **Dependencies:** Hardware topology exposed by kernel.
- **Integration role:** With line size and associativity, defines cache structure in parsed capabilities.
- **Risks:** Parser arithmetic errors can produce incorrect derived cache size/shape.
- **Study notes:** `64 sets * 8 ways * 64B * 1 partition = 32768B` aligns with `32K`.

### `physical_line_partition`
- **Purpose:** Physical line partition count per set/way unit.
- **Key value:** `1`.
- **Dependencies:** Kernel sysfs cache attributes.
- **Integration role:** Part of full cache geometry tuple used by capability conversion.
- **Risks:** Ignoring this field is usually harmless when `1`, but wrong when non-1 on other platforms.
- **Study notes:** Keep in formulas even if value is commonly constant.

### `shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Key value:** `21,45`.
- **Dependencies:** CPU sibling/topology mapping from kernel.
- **Integration role:** Encodes cache sharing domain, relevant to SMT/core relationships in capability data.
- **Risks:** Parsing list syntax incorrectly (`ranges`, commas) can break topology grouping.
- **Study notes:** Indicates this L1I is shared between two logical CPUs (likely SMT siblings).

### `shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Key value:** `2000,00200000`.
- **Dependencies:** Kernel cpumask formatting conventions.
- **Integration role:** Machine-oriented equivalent of `shared_cpu_list`; useful for strict parser tests.
- **Risks:** Endianness/chunk-order misunderstandings can map wrong CPUs.
- **Study notes:** Validate parser consistency between map and list representations.

### `size`
- **Purpose:** Reported cache capacity.
- **Key value:** `32K`.
- **Dependencies:** Kernel-formatted size strings (`K` suffix).
- **Integration role:** User-facing cache size in generated capabilities.
- **Risks:** Unit parsing bugs (`K` vs KiB assumptions) can skew capability output.
- **Study notes:** Matches geometry derived from sets/ways/line size.

### `type`
- **Purpose:** Cache function type.
- **Key value:** `Instruction`.
- **Dependencies:** Kernel cache type enumeration.
- **Integration role:** Distinguishes I-cache from Data/Unified caches in libvirt XML capabilities.
- **Risks:** Mislabeling affects scheduler/placement decisions that rely on topology fidelity.
- **Study notes:** Combined with `level=1` strongly suggests L1I entry (`index1`).

### `uevent`
- **Purpose:** Optional uevent metadata file for this sysfs node.
- **Key value:** empty.
- **Dependencies:** Sysfs behavior; some nodes expose no uevent content.
- **Integration role:** Likely ignored by libvirt parser in this fixture.
- **Risks:** Parsers that require non-empty content may fail unnecessarily.
- **Study notes:** Empty file is a valid test condition for robustness.

### `ways_of_associativity`
- **Purpose:** Cache associativity (number of ways).
- **Key value:** `8`.
- **Dependencies:** Hardware/cache reporting via kernel.
- **Integration role:** Completes cache geometry used in capability translation.
- **Risks:** If parsed as string without numeric normalization, derived checks may fail.
- **Study notes:** Works with other fields to produce exact `32K` cache size; good consistency anchor.


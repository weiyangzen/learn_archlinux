# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index1/shared_cpu_list

Source group: `group-030909-1b18f0ff3d96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index1/id`

- **Purpose:** Test fixture for sysfs cache identifier (`cache/index1/id`) for `cpu10`.
- **Important value:** `12` (cache ID used by kernel topology export).
- **Dependencies:** Read by libvirt capability parsing tests that consume synthetic `/sys/devices/system/cpu/...` data.
- **Integration role:** Helps validate that libvirt preserves/parses cache identity fields when generating capability XML under `vircaps2xml` + `linux-resctrl`.
- **Risks:** Cache IDs are platform/kernel-specific; overfitting parser expectations to a fixed numeric pattern can make tests misleading.
- **Study notes:** Treat ID as opaque label, not ordering/level/type.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index1/level`

- **Purpose:** Fixture for cache hierarchy level.
- **Important value:** `1` (L1 cache).
- **Dependencies:** Interpreted together with `type`, `size`, and sharing files for full cache topology.
- **Integration role:** Confirms XML generation maps sysfs level correctly (e.g., L1 vs L2/L3 distinctions).
- **Risks:** If parser assumes level implies data/instruction/unified, it can misclassify; level must be combined with `type`.
- **Study notes:** `index1` here is L1 Instruction cache in this fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index1/shared_cpu_list`

- **Purpose:** Fixture describing CPUs sharing this cache via list format.
- **Important value:** `10` (only CPU 10 shares it).
- **Dependencies:** Cross-checks with `shared_cpu_map` bitmask representation.
- **Integration role:** Ensures libvirt handles singleton sharing sets (private cache) and list parsing format.
- **Risks:** Parser bugs around ranges/lists may not be exposed by singleton-only sample.
- **Study notes:** This indicates per-core/private L1I behavior in the test topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index1/shared_cpu_map`

- **Purpose:** Bitmask-form sharing metadata for the same cache.
- **Important value:** `400` (hex cpumask; bit for CPU 10 set).
- **Dependencies:** Should semantically match `shared_cpu_list=10`.
- **Integration role:** Validates parser handling of cpumask string format in addition to list format.
- **Risks:** Hex/base interpretation errors (`400` decimal vs hex-string semantics) can silently corrupt topology mapping.
- **Study notes:** Useful consistency check: map and list should represent identical CPU set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index1/size`

- **Purpose:** Fixture for cache capacity field.
- **Important value:** `32K`.
- **Dependencies:** Combined with `level/type` to represent L1I cache characteristics.
- **Integration role:** Tests unit-suffixed size parsing and XML normalization/output.
- **Risks:** Unit parsing edge cases (`K` vs `KB`, casing, whitespace) can break portability if parser is strict.
- **Study notes:** Classic L1I size value; good baseline but does not exercise non-KiB or larger-unit paths.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index1/type`

- **Purpose:** Fixture for cache functional type.
- **Important value:** `Instruction`.
- **Dependencies:** Must be interpreted with `level=1` and sharing info for correct topology semantics.
- **Integration role:** Confirms libvirt emits/handles instruction-cache entries distinctly from `Data`/`Unified`.
- **Risks:** Case-sensitive comparisons or enum mapping mismatches can mislabel cache type.
- **Study notes:** This file is the key discriminator showing `index1` is L1I, not L1D.


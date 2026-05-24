# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/physical_line_partition

Source group: `group-030132-c9d24aac4066`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/coherency_line_size`
- **Purpose:** Captures L1I cache line size for CPU19 in the sysfs fixture used by `vircaps2xmldata` tests.
- **Key config/symbol:** `64` (bytes).
- **Dependencies/integration:** Interpreted together with `size`, `number_of_sets`, `ways_of_associativity` to model cache geometry in capability XML generation.
- **Risks/study notes:** Unit assumptions matter (bytes vs text). Mismatch with other geometry fields can indicate fixture drift.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/id`
- **Purpose:** Provides kernel cache ID for this cache instance.
- **Key config/symbol:** `35`.
- **Dependencies/integration:** May be used for stable identification across CPUs/caches in parser logic.
- **Risks/study notes:** ID is platform/kernel-enumeration dependent; tests should avoid overfitting to absolute ID semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Key config/symbol:** `1` (L1).
- **Dependencies/integration:** Combined with `type=Instruction` to identify this as L1I.
- **Risks/study notes:** Incorrect level would misclassify cache in generated capabilities and topology summaries.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/number_of_sets`
- **Purpose:** Records cache set count.
- **Key config/symbol:** `64`.
- **Dependencies/integration:** Works with line size and associativity for derived capacity checks.
- **Risks/study notes:** If parser derives size, inconsistency against `size=32K` is a validation target.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/physical_line_partition`
- **Purpose:** Captures partitioning factor of physical cache lines.
- **Key config/symbol:** `1` (no additional partitioning).
- **Dependencies/integration:** Part of Linux cacheinfo schema; generally consumed as a numeric attribute.
- **Risks/study notes:** Often constant on many systems; easy to ignore, but parser should still accept/read it robustly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Key config/symbol:** `19,51`.
- **Dependencies/integration:** Cross-checks with `shared_cpu_map`; indicates cache shared between SMT siblings (likely same core threads).
- **Risks/study notes:** List parsing must handle ranges/CSV formats in general; this sample is simple CSV.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPU set.
- **Key config/symbol:** `00080000,00080000`.
- **Dependencies/integration:** Alternate representation of `shared_cpu_list`; useful for low-level topology validation.
- **Risks/study notes:** Endianness/chunk-order interpretation is error-prone; tests should verify map/list consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/size`
- **Purpose:** Exposes cache capacity string.
- **Key config/symbol:** `32K`.
- **Dependencies/integration:** Parsed with unit suffix; should align with sets × ways × line size.
- **Risks/study notes:** String-unit parsing (`K`, `M`) is a common bug source; numeric normalization should be tested.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/type`
- **Purpose:** Defines cache function category.
- **Key config/symbol:** `Instruction`.
- **Dependencies/integration:** With `level=1`, identifies L1 instruction cache in capability output.
- **Risks/study notes:** Enum handling should tolerate kernel-provided canonical strings (`Data`, `Instruction`, `Unified`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Key config/symbol:** empty file.
- **Dependencies/integration:** Usually non-critical for cache topology extraction; presence mirrors real sysfs structure.
- **Risks/study notes:** Parsers/tests must handle empty optional files without failure.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index1/ways_of_associativity`
- **Purpose:** Stores cache associativity.
- **Key config/symbol:** `8`.
- **Dependencies/integration:** Core geometry input with sets and line size; supports consistency checks against reported `size`.
- **Risks/study notes:** Associativity may be special values on some platforms (e.g., fully associative markers); parser should not assume only small positive integers.


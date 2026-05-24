# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/physical_line_partition

Source group: `group-030076-312d0f1331dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/coherency_line_size`
- **Purpose:** Captures sysfs cache line size for `cpu11/cache/index1` in the libvirt test fixture.
- **Key config/symbol:** `64` bytes per line.
- **Dependencies/integration:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` to validate cache geometry in capability conversion tests.
- **Risks/study notes:** Unit assumptions matter (bytes, not bits). Cross-check: `64 * 64 * 8 * 1 = 32768` bytes, matching `32K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/id`
- **Purpose:** Provides kernel cache identifier for this cache index instance.
- **Key config/symbol:** `27` (opaque cache ID).
- **Dependencies/integration:** Useful for distinguishing cache objects when multiple indices/levels exist.
- **Risks/study notes:** ID is platform/kernel-instance specific; tests should avoid overgeneralizing semantic meaning from numeric value alone.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/level`
- **Purpose:** Indicates cache hierarchy level.
- **Key config/symbol:** `1` (L1).
- **Dependencies/integration:** Combined with `type=Instruction` to classify this as L1 instruction cache.
- **Risks/study notes:** Parser must not infer data/unified cache from level alone; type file is required.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/number_of_sets`
- **Purpose:** Captures set count for cache geometry.
- **Key config/symbol:** `64` sets.
- **Dependencies/integration:** Used with line size and associativity to verify reported `size`.
- **Risks/study notes:** Geometry mismatch checks are valuable; this value is critical for consistency validation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/physical_line_partition`
- **Purpose:** Records physical line partition factor from sysfs.
- **Key config/symbol:** `1`.
- **Dependencies/integration:** Participates in cache size formula (`line * sets * ways * partition`).
- **Risks/study notes:** Often constant, but parser should still treat it as data-driven, not hardcoded.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/shared_cpu_list`
- **Purpose:** Declares CPUs sharing this cache.
- **Key config/symbol:** `11,43`.
- **Dependencies/integration:** Drives topology/capability modeling for shared cache relationships.
- **Risks/study notes:** Indicates sibling sharing (likely SMT pair). Parsing must support comma lists and non-contiguous CPU IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs.
- **Key config/symbol:** `00000800,00000800`.
- **Dependencies/integration:** Alternative encoding of `shared_cpu_list`; useful for parser paths that consume maps.
- **Risks/study notes:** Endianness/chunk-order parsing bugs are common. Here map aligns with CPUs 11 and 43 (bit 11 in each 32-bit block).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/size`
- **Purpose:** Human-readable cache capacity.
- **Key config/symbol:** `32K`.
- **Dependencies/integration:** Sanity target for derived geometry from line/set/way/partition files.
- **Risks/study notes:** Suffix parsing (`K`) must be correct and consistent with byte-based computed size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/type`
- **Purpose:** Specifies cache functional type.
- **Key config/symbol:** `Instruction`.
- **Dependencies/integration:** Along with `level`, determines this object is L1I, affecting capability XML classification.
- **Risks/study notes:** String normalization/case handling may matter in parsers; avoid assuming only `Data/Instruction/Unified` unless enforced upstream.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Key config/symbol:** Empty content.
- **Dependencies/integration:** Tests parser behavior when optional sysfs files are present but blank.
- **Risks/study notes:** Must handle empty file gracefully (no crash, no false metadata inference).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index1/ways_of_associativity`
- **Purpose:** Captures cache associativity.
- **Key config/symbol:** `8` ways.
- **Dependencies/integration:** Core input to cache geometry and capacity consistency checks.
- **Risks/study notes:** Associativity interpretation should remain numeric and architecture-agnostic; combined values here are internally consistent with `32K`.


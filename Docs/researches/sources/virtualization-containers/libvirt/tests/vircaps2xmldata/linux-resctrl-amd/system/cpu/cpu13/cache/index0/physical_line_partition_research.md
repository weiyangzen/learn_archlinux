# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/physical_line_partition

Source group: `group-030089-49e958f8273a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/coherency_line_size`
- **Purpose:** Encodes cache line size for `cpu13` cache `index0` in the sysfs test fixture.
- **Key config/symbol:** `64` (bytes).
- **Dependencies/integration:** Used with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry checks in capability parsing.
- **Risks/study notes:** If changed independently, cache-size consistency can break (`sets * ways * line_size`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/id`
- **Purpose:** Stable cache instance identifier in Linux cache topology view.
- **Key config/symbol:** `9`.
- **Dependencies/integration:** Correlates cache objects across CPUs when parser groups shared caches.
- **Risks/study notes:** ID semantics are kernel/topology-derived; tests should not over-assume global ordering beyond fixture expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/level`
- **Purpose:** Specifies cache hierarchy level.
- **Key config/symbol:** `1` (L1).
- **Dependencies/integration:** Combined with `type=Data` to classify this as L1D.
- **Risks/study notes:** Incorrect level would misclassify cache in generated capabilities XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/number_of_sets`
- **Purpose:** Cache geometry parameter.
- **Key config/symbol:** `64` sets.
- **Dependencies/integration:** With line size/associativity/partition, reconstructs capacity.
- **Risks/study notes:** Must stay consistent with `size=32K` (`64*8*64*1 = 32768` bytes).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/physical_line_partition`
- **Purpose:** Physical line partition factor for cache size math.
- **Key config/symbol:** `1`.
- **Dependencies/integration:** Multiplier in capacity formula.
- **Risks/study notes:** Non-1 values are uncommon; parser logic should still handle them generically.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing relationship for this cache.
- **Key config/symbol:** `13,45`.
- **Dependencies/integration:** Used to infer sibling/thread sharing topology.
- **Risks/study notes:** Indicates this L1D is shared by CPUs 13 and 45 (likely SMT pair); parser must handle comma-list parsing correctly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of sharing relationship.
- **Key config/symbol:** `00002000,00002000`.
- **Dependencies/integration:** Alternate representation of `shared_cpu_list`; both should agree.
- **Risks/study notes:** Multiword mask format is easy to parse incorrectly (endianness/segment order assumptions).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/size`
- **Purpose:** Canonical cache capacity string.
- **Key config/symbol:** `32K`.
- **Dependencies/integration:** Cross-validates computed size from geometry fields.
- **Risks/study notes:** String-unit parsing (`K`) must be normalized consistently in tests/code.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/type`
- **Purpose:** Cache functional type classification.
- **Key config/symbol:** `Data`.
- **Dependencies/integration:** Paired with `level` to produce L1D representation in capabilities output.
- **Risks/study notes:** Type vocabulary is kernel-defined (`Data`, `Instruction`, `Unified`); parser should not hardcode only one case.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata file.
- **Key config/symbol:** Empty content.
- **Dependencies/integration:** Presence may satisfy directory shape expectations; content not used here.
- **Risks/study notes:** Code must tolerate empty `uevent` files without treating as error.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index0/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Key config/symbol:** `8` ways.
- **Dependencies/integration:** Part of cache geometry and size validation.
- **Risks/study notes:** Together with sets/line/partition confirms `32K`; drift across these files causes fixture incoherence.


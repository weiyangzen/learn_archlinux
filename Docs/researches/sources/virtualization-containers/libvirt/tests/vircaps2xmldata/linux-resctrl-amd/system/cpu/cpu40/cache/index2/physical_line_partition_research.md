# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/physical_line_partition

Source group: `group-030301-59d5c04150f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for `cpu40` `cache/index2`.
- **Key config:** `64` (bytes), the coherence granularity used in cache math/alignment.
- **Dependencies/integration:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` when libvirt test code reconstructs cache topology.
- **Risks/study notes:** Unit is implicit (bytes); parser/test logic must avoid unit confusion.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/id`
- **Purpose:** Stable cache identifier for this cache instance.
- **Key config:** `24`.
- **Dependencies/integration:** Useful for differentiating cache objects across CPUs while building capabilities XML.
- **Risks/study notes:** Semantics are kernel/sysfs-defined; treat as identifier, not ordered rank.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Key config:** `2` (L2).
- **Dependencies/integration:** Combined with `type=Unified` and sharing fields to model per-level topology in test output.
- **Risks/study notes:** Incorrect level would misclassify cache in generated capabilities.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/number_of_sets`
- **Purpose:** Provides set count for cache geometry.
- **Key config:** `2048`.
- **Dependencies/integration:** Works with line size and associativity; expected size check: `64 * 2048 * 8 * 1 = 1,048,576` bytes.
- **Risks/study notes:** Good internal consistency with `size=1024K`; useful validation point for parser tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/physical_line_partition`
- **Purpose:** Indicates physical partitions per line.
- **Key config:** `1`.
- **Dependencies/integration:** Part of cache size/organization formula in sysfs-style topology interpretation.
- **Risks/study notes:** Often constant; parser should still read it explicitly, not hardcode.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Key config:** `8,40`.
- **Dependencies/integration:** Defines which logical CPUs share this L2; consumed when libvirt maps shared cache domains.
- **Risks/study notes:** Parsing must handle comma lists; topology assumptions (e.g., SMT pairing) should come from data, not guesswork.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPU scope.
- **Key config:** `00000100,00000100`.
- **Dependencies/integration:** Machine-oriented equivalent of `shared_cpu_list`; should resolve to CPUs 8 and 40.
- **Risks/study notes:** Endianness/chunk-width interpretation can break mapping; cross-check with `shared_cpu_list` is important.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/size`
- **Purpose:** Advertised capacity for this cache instance.
- **Key config:** `1024K` (1 MiB).
- **Dependencies/integration:** Compared against derived geometry fields during capability generation/validation.
- **Risks/study notes:** Unit suffix parsing (`K`) must be robust and consistent across tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/type`
- **Purpose:** Cache function classification.
- **Key config:** `Unified`.
- **Dependencies/integration:** Affects how cache is represented in capabilities (vs Instruction/Data split caches).
- **Risks/study notes:** String matching should be case/format aware if parser supports multiple kernel variants.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Key config:** Empty content.
- **Dependencies/integration:** Generally non-critical for cache topology extraction in this fixture.
- **Risks/study notes:** Reader must tolerate empty files without treating as missing/corrupt fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index2/ways_of_associativity`
- **Purpose:** Associativity degree for cache organization.
- **Key config:** `8` (8-way).
- **Dependencies/integration:** Combined with sets/line size/partition to derive total size; aligns with `1024K`.
- **Risks/study notes:** Numeric parsing must handle plain integers; consistency checks help catch fixture drift.


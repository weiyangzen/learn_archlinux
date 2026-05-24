# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/physical_line_partition

Source group: `group-030678-f60c72ca4a13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache attribute `coherency_line_size` for CPU28 cache `index2`.
- **Key config/symbol:** `64` (bytes), a typical cache line size used by parsers/formatters.
- **Dependencies & integration:** Consumed by libvirt test input replaying `/sys/devices/system/cpu/.../cache/...` data during `vircaps2xml` capability generation.
- **Risks/study notes:** Unit confusion (bytes vs KB) can break expected XML; keep consistent with other cache math fields.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/id`
- **Purpose:** Fixture cache identifier for this cache instance.
- **Key config/symbol:** `4` (cache ID as exposed by kernel sysfs).
- **Dependencies & integration:** Used with `level/type/shared_cpu_*` to correlate which CPUs share the same cache.
- **Risks/study notes:** ID semantics are platform-dependent; tests should treat it as opaque data, not globally ordered meaning.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/level`
- **Purpose:** Declares cache hierarchy depth for this entry.
- **Key config/symbol:** `2` (L2 cache).
- **Dependencies & integration:** Combined with `type`, `size`, and sharing info to build cache topology in capabilities XML.
- **Risks/study notes:** Mislabeling level causes topology regressions (e.g., L2/L3 confusion in generated output).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/number_of_sets`
- **Purpose:** Provides cache geometry detail from sysfs.
- **Key config/symbol:** `2048` sets.
- **Dependencies & integration:** Interpreted alongside `ways_of_associativity`, `coherency_line_size`, and `physical_line_partition`.
- **Risks/study notes:** Cross-field inconsistency can indicate broken fixture realism; geometry checks are useful when validating parser behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/physical_line_partition`
- **Purpose:** Cache partitioning factor for physical line.
- **Key config/symbol:** `1` (no extra partition multiplier).
- **Dependencies & integration:** Part of cache-size/geometry metadata set consumed by capability extraction logic.
- **Risks/study notes:** Rarely non-1 on common systems; parser should still handle other integers defensively.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Key config/symbol:** `4,28` indicates CPUs 4 and 28 share this cache.
- **Dependencies & integration:** Must align with `shared_cpu_map`; used for topology and sibling relationships in generated capability data.
- **Risks/study notes:** List/map mismatch is a high-value validation target in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Key config/symbol:** `0000,10000010` (kernel-style cpumap string).
- **Dependencies & integration:** Alternate representation of `shared_cpu_list`; parser correctness depends on map decoding rules.
- **Risks/study notes:** Endianness/bit-order interpretation bugs are common; verify map-to-list consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/size`
- **Purpose:** Declares total cache capacity string.
- **Key config/symbol:** `2048K` (2 MiB nominal L2).
- **Dependencies & integration:** Emitted into capability/cache reporting; may be compared with derived geometry.
- **Risks/study notes:** String units (`K`) are textual sysfs format; conversion assumptions can introduce off-by-1024 errors.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/type`
- **Purpose:** Cache classification for this index.
- **Key config/symbol:** `Unified` (instruction+data shared cache type).
- **Dependencies & integration:** Along with `level`, determines cache node kind represented in XML.
- **Risks/study notes:** Type vocabulary is kernel-defined; parsers should avoid hardcoding only one capitalization/form.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture.
- **Key config/symbol:** Empty content.
- **Dependencies & integration:** Indicates this test scenario does not require `uevent` data for cache capability conversion.
- **Risks/study notes:** Code should tolerate empty/missing optional files without failing topology extraction.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity metadata.
- **Key config/symbol:** `16` ways.
- **Dependencies & integration:** Completes geometry tuple with sets/line size/partition; relevant for detailed capability reporting.
- **Risks/study notes:** Should be parsed as numeric-or-special string in generic code paths; this fixture uses a straightforward integer case.


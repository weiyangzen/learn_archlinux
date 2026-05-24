# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/physical_line_partition

Source group: `group-030658-47928cdbf0f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for cache line size in sysfs-like CPU cache topology data.
- **Key config/symbol:** `64` (bytes), standard coherence granularity.
- **Dependencies/Integration:** Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate computed cache size during `vircaps2xmldata` parsing.
- **Risks/Study notes:** Parsers must treat as integer bytes; unit assumptions (bytes vs KiB) are a common failure point.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/id`
- **Purpose:** Identifies the cache instance within this CPU’s cache index entry.
- **Key config/symbol:** `1`.
- **Dependencies/Integration:** Correlates cache objects that may be shared across CPUs in topology normalization.
- **Risks/Study notes:** `id` scope is platform-dependent; do not assume global uniqueness beyond kernel/sysfs semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this entry.
- **Key config/symbol:** `3` (L3 cache).
- **Dependencies/Integration:** Drives libvirt capability modeling of LLC/shared cache behavior, relevant to resctrl/MBA test expectations.
- **Risks/Study notes:** Mis-parsing level changes scheduling/topology interpretation significantly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/number_of_sets`
- **Purpose:** Provides cache geometry: set count.
- **Key config/symbol:** `32768`.
- **Dependencies/Integration:** Combined with line size and associativity to cross-check `size`.
- **Risks/Study notes:** Large integer handling and exact arithmetic matter for deterministic fixture verification.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/physical_line_partition`
- **Purpose:** Reports physical partitions per line (cache geometry factor).
- **Key config/symbol:** `1`.
- **Dependencies/Integration:** Included in size derivation formula used by consumers of sysfs cache metadata.
- **Risks/Study notes:** Often constant `1`; code can accidentally ignore it and still pass many systems, masking portability bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Key config/symbol:** `1,3,5,...,47` (24 logical CPUs, odd IDs).
- **Dependencies/Integration:** Used for topology grouping and shared-cache domain construction in capability XML conversion.
- **Risks/Study notes:** List parsing (ranges vs explicit lists) must be robust; odd-only pattern suggests specific SMT/core numbering assumptions in fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs for the same cache domain.
- **Key config/symbol:** `aaaa,aaaaaaaa` (hex cpumask segments).
- **Dependencies/Integration:** Must align semantically with `shared_cpu_list`; some code paths prefer mask format over list format.
- **Risks/Study notes:** Endianness/segment-order parsing is error-prone; mismatch with list should be treated as fixture/data integrity issue.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/size`
- **Purpose:** Declared total cache size for this index.
- **Key config/symbol:** `30720K` (30 MiB class LLC).
- **Dependencies/Integration:** Consistency check target against geometry fields.  
  `32768 * 15 * 64 * 1 = 31,457,280 bytes = 30 * 1024 * 1024`, matching `30720K`.
- **Risks/Study notes:** Unit suffix parsing (`K`) must follow kernel/sysfs conventions, not decimal KB assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/type`
- **Purpose:** Cache content type classification.
- **Key config/symbol:** `Unified`.
- **Dependencies/Integration:** Affects how libvirt describes cache capabilities (instruction/data split vs unified).
- **Risks/Study notes:** Treat as enum-like string; case/whitespace normalization should be explicit.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Key config/symbol:** Empty content.
- **Dependencies/Integration:** Usually optional for cache parsing; included to mirror real sysfs tree completeness.
- **Risks/Study notes:** Consumers must tolerate empty files without failing or misclassifying missing data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity width.
- **Key config/symbol:** `15` ways.
- **Dependencies/Integration:** Critical geometry input for derived size and LLC characterization.
- **Risks/Study notes:** Non-power-of-two associativity appears here; parsers must not assume powers of two.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index3/physical_line_partition

Source group: `group-030812-591cbcbdd18d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.../cpu45/cache/index3/coherency_line_size`
- **Purpose:** Test fixture value for cache line size in sysfs (`coherency_line_size`).
- **Key value:** `64` bytes, typical line granularity used by cache/topology logic.
- **Integration role:** Consumed by libvirt capability parsing (`vircaps2xml`) when building host cache descriptors.
- **Risks/study notes:** Parsers must treat as integer bytes; unit mistakes (bytes vs bits) would corrupt derived cache metadata.

### `.../cpu45/cache/index3/id`
- **Purpose:** Cache instance identifier for this `index3` entry.
- **Key value:** `1`.
- **Integration role:** Helps disambiguate/cache-group entries when multiple caches of same level exist.
- **Risks/study notes:** ID is local/sysfs-provided, not necessarily globally stable across machines/boots; tests should avoid over-generalizing semantic meaning.

### `.../cpu45/cache/index3/level`
- **Purpose:** Cache hierarchy level indicator.
- **Key value:** `3` (L3 cache).
- **Integration role:** Critical for mapping into XML/cache capability structures by level.
- **Risks/study notes:** Hardcoding expectations for L3-only behavior can break on architectures with different hierarchy shapes.

### `.../cpu45/cache/index3/number_of_sets`
- **Purpose:** Cache geometry input (set count).
- **Key value:** `32768`.
- **Integration role:** Used with line size and associativity to validate/derive effective cache capacity.
- **Risks/study notes:** Must parse as large integer; overflow/32-bit assumptions can cause incorrect size math in generic tooling.

### `.../cpu45/cache/index3/physical_line_partition`
- **Purpose:** Physical partitioning factor for lines.
- **Key value:** `1`.
- **Integration role:** Part of cache geometry fields exposed by Linux sysfs and may be carried into capability reasoning.
- **Risks/study notes:** Often constant on x86; parsers should still preserve field for portability rather than ignoring it.

### `.../cpu45/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Key value:** `1,3,5,...,47` (odd-numbered logical CPUs).
- **Integration role:** Defines cache-sharing domain for topology/capability output.
- **Risks/study notes:** List parser must handle ranges and comma formats generally; this fixture uses explicit enumeration only.

### `.../cpu45/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Key value:** `aaaa,aaaaaaaa`.
- **Integration role:** Alternate representation of shared domain; should correspond to `shared_cpu_list`.
- **Risks/study notes:** Endianness/chunk-order interpretation is easy to get wrong; tests should verify consistency against list form.

### `.../cpu45/cache/index3/size`
- **Purpose:** Reported cache capacity string.
- **Key value:** `30720K` (30 MiB nominal sysfs-style text).
- **Integration role:** Directly surfaced in host capability generation and cache reporting.
- **Risks/study notes:** Needs robust unit parsing (`K` suffix text); avoid assuming pure numeric input.

### `.../cpu45/cache/index3/type`
- **Purpose:** Cache usage type descriptor.
- **Key value:** `Unified`.
- **Integration role:** Distinguishes unified vs instruction/data caches in generated capabilities.
- **Risks/study notes:** String comparisons should be case-safe/strict per expected kernel output variants.

### `.../cpu45/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent content.
- **Key value:** empty file.
- **Integration role:** Confirms parser behavior when optional/non-essential cache sysfs entries are blank.
- **Risks/study notes:** Code must not fail on empty content; this is a negative/robustness fixture.

### `.../cpu45/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity field.
- **Key value:** `15`.
- **Integration role:** Combined with sets and line size for cache geometry interpretation.
- **Risks/study notes:** Geometry cross-check: `32768 * 64 * 15 = 31,457,280` bytes (`30720K`), so this fixture is internally consistent and useful for parser validation.


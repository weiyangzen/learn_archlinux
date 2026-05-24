# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index3/physical_line_partition

Source group: `group-030539-6f71c1e5726e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu1/cache/index3/coherency_line_size`
- **Purpose:** Captures L3 cache line size from sysfs fixture data.
- **Important value:** `64` (bytes per cache line).
- **Dependencies:** Interpreted together with `number_of_sets` and `ways_of_associativity` when deriving cache geometry.
- **Integration role:** Used by libvirt capability parsing tests to validate cache topology extraction.
- **Risks / study notes:** Unit is implicit (bytes in Linux sysfs); parsers must not assume KiB.

### FILE: `.../cpu1/cache/index3/id`
- **Purpose:** Cache instance identifier for this CPU’s `index3` entry.
- **Important value:** `1`.
- **Dependencies:** Correlates with per-cache sharing files (`shared_cpu_list`, `shared_cpu_map`).
- **Integration role:** Helps distinguish shared cache domains across CPUs in generated capabilities XML.
- **Risks / study notes:** `id` scope is platform/sysfs-local; should not be treated as globally stable across machines.

### FILE: `.../cpu1/cache/index3/level`
- **Purpose:** Indicates cache hierarchy level.
- **Important value:** `3` (L3 cache).
- **Dependencies:** Interpreted with `type` and `size` to classify cache node.
- **Integration role:** Drives libvirt test expectations for L3 representation.
- **Risks / study notes:** Parser should accept numeric string and validate expected hierarchy range.

### FILE: `.../cpu1/cache/index3/number_of_sets`
- **Purpose:** Stores cache set count for geometry.
- **Important value:** `32768`.
- **Dependencies:** Combined with line size and associativity for total-size consistency checks.
- **Integration role:** Supports precise capability modeling rather than only textual `size`.
- **Risks / study notes:** Large integer parsing required; overflow risk in narrow integer types.

### FILE: `.../cpu1/cache/index3/physical_line_partition`
- **Purpose:** Reports physical line partitioning factor.
- **Important value:** `1`.
- **Dependencies:** Part of Linux cacheinfo geometry tuple.
- **Integration role:** Included in fixture completeness for parsers that consume all cacheinfo fields.
- **Risks / study notes:** Often constant on common CPUs; easy to ignore accidentally in schema mapping.

### FILE: `.../cpu1/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important value:** `1,3,5,...,47` (24 logical CPUs).
- **Dependencies:** Should match `shared_cpu_map` bitmask semantics.
- **Integration role:** Validates libvirt handling of cache-sharing topology for capability XML.
- **Risks / study notes:** Non-contiguous/odd-only pattern suggests topology nuance; parsers must handle list parsing robustly.

### FILE: `.../cpu1/cache/index3/shared_cpu_map`
- **Purpose:** Hex bitmap form of CPUs sharing this cache.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies:** Alternate encoding of `shared_cpu_list`.
- **Integration role:** Tests whether parser can read kernel cpumask-style maps, not just lists.
- **Risks / study notes:** Endianness/segment interpretation pitfalls; cross-check against list is useful.

### FILE: `.../cpu1/cache/index3/size`
- **Purpose:** Textual cache capacity field.
- **Important value:** `30720K` (30 MiB).
- **Dependencies:** Should be consistent with `sets * line_size * ways` (32768 * 64 * 15 = 30 MiB).
- **Integration role:** Primary value likely surfaced in capabilities output.
- **Risks / study notes:** `K` is kernel-style KiB here; unit normalization is a common parser bug source.

### FILE: `.../cpu1/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies:** Interpreted with `level` to describe L3 unified cache.
- **Integration role:** Affects emitted cache type attributes in capability XML.
- **Risks / study notes:** Parser should treat as enum-like string; case/whitespace handling matters.

### FILE: `.../cpu1/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Important value:** empty content.
- **Dependencies:** None in this fixture.
- **Integration role:** Ensures tests tolerate present-but-empty sysfs files.
- **Risks / study notes:** Empty-file handling must not produce parse errors or null dereferences.

### FILE: `.../cpu1/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important value:** `15` ways.
- **Dependencies:** Used with sets and line size for geometry and size validation.
- **Integration role:** Contributes to accurate synthetic host cache modeling in test data.
- **Risks / study notes:** Non-power-of-two associativity can surprise simplistic assumptions; keep arithmetic generic.


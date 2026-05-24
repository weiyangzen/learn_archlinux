# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/physical_line_partition

Source group: `group-030679-c5eb12bd3587`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/coherency_line_size`
- **Purpose:** Captures cache line granularity for `cpu28` cache `index3` in the test sysfs fixture.
- **Important value:** `64` (bytes), a standard x86 cache line size.
- **Dependencies/Integration:** Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate/derive cache capacity during capability-to-XML conversion.
- **Risks/Study notes:** Unit is implicit (bytes). Parsers must not treat it as KiB.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/id`
- **Purpose:** Cache instance identifier within this CPU’s cache index entry.
- **Important value:** `0`.
- **Dependencies/Integration:** May be used to correlate shared cache objects across CPUs when building topology.
- **Risks/Study notes:** `id` semantics can vary across kernels/platforms; avoid assuming global uniqueness beyond fixture expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `3` (L3).
- **Dependencies/Integration:** Drives placement into `<cache level='3'>`-style capability output and resctrl-related topology reasoning.
- **Risks/Study notes:** Must remain numeric; string/enum coercion bugs can break ordering/serialization.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/number_of_sets`
- **Purpose:** Provides set count for this cache.
- **Important value:** `32768`.
- **Dependencies/Integration:** Combined with line size and associativity for consistency checks and cache geometry representation.
- **Risks/Study notes:** Large integer parsing required; overflow/32-bit assumptions are potential pitfalls in older code paths.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/physical_line_partition`
- **Purpose:** Indicates physical partitions per line.
- **Important value:** `1`.
- **Dependencies/Integration:** Factor in cache size equation and low-level cache metadata export.
- **Risks/Study notes:** Often constant; easy for code to ignore, but omission can cause incorrect derived capacity on non-default systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3.
- **Important value:** `0,2,4,...,46` (24 logical CPUs, even IDs).
- **Dependencies/Integration:** Critical for building cache-sharing topology in libvirt capabilities and resctrl domain mapping.
- **Risks/Study notes:** Parser must handle comma-separated ranges/lists robustly; odd/even-only membership hints SMT/socket layout but should not be over-inferred.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of the shared CPU set.
- **Important value:** `5555,55555555` (hex-grouped mask representation in sysfs style).
- **Dependencies/Integration:** Alternate source to `shared_cpu_list`; code may validate both forms for consistency.
- **Risks/Study notes:** Format is easy to misparse (comma-separated hex chunks, endianness/bit ordering concerns).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/size`
- **Purpose:** Reported total cache capacity.
- **Important value:** `30720K` (~30 MiB).
- **Dependencies/Integration:** Serialized into capabilities output; should match derived geometry.
- **Risks/Study notes:** Unit suffix parsing is required. Here it is internally consistent: `32768 * 15 * 64 * 1 = 31,457,280 bytes = 30,720 KiB`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/type`
- **Purpose:** Cache data/instruction classification.
- **Important value:** `Unified`.
- **Dependencies/Integration:** Affects XML cache type annotation and scheduling/topology interpretation.
- **Risks/Study notes:** Treat as enum-like string; case-sensitive parsing bugs can cause mismatches.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important value:** empty content.
- **Dependencies/Integration:** Usually non-critical for cache topology conversion; presence of empty file tests parser resilience.
- **Risks/Study notes:** Code must tolerate empty optional files without failing fixture ingestion.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index3/ways_of_associativity`
- **Purpose:** Associativity for this cache.
- **Important value:** `15` ways.
- **Dependencies/Integration:** Core cache-geometry input along with sets and line size; used for validation and capability reporting.
- **Risks/Study notes:** Non-power-of-two associativity is valid here; code must not assume powers of two.


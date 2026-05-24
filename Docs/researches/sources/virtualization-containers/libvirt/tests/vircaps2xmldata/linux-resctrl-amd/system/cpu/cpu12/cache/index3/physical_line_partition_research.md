# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/physical_line_partition

Source group: `group-030085-3a2baa400f89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute `coherency_line_size` on CPU12 `index3` cache.
- **Important config/symbol:** `64` (bytes per cache line).
- **Dependencies & integration role:** Consumed with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` by libvirt capability parsing tests.
- **Risks:** Unit mismatch bugs (bytes vs KB) in parser math.
- **Study notes:** Works with other fields to validate derived cache capacity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/id`
- **Purpose:** Cache identifier fixture.
- **Important config/symbol:** `2`.
- **Dependencies & integration role:** Used as stable cache instance metadata in sysfs-style parsing.
- **Risks:** Assumptions that IDs are globally unique or sequential may break on other platforms.
- **Study notes:** Treat as opaque identifier, not as level or index substitute.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this entry.
- **Important config/symbol:** `3` (L3 cache).
- **Dependencies & integration role:** Combined with `type` and sharing fields to build topology/capabilities XML.
- **Risks:** Hard-coding behavior by index path (`index3`) instead of this value can cause parser fragility.
- **Study notes:** Level is the semantic source of truth, not directory name.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/number_of_sets`
- **Purpose:** Supplies cache geometry component.
- **Important config/symbol:** `16384`.
- **Dependencies & integration role:** Used with line size and associativity to validate L3 capacity.
- **Risks:** Integer overflow risk in narrow types when multiplying geometry terms.
- **Study notes:** Here contributes to 16 MiB total when combined with other geometry fields.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/physical_line_partition`
- **Purpose:** Provides cache partition factor in geometry.
- **Important config/symbol:** `1`.
- **Dependencies & integration role:** Multiplier in capacity calculations.
- **Risks:** Parsers that ignore non-1 values may fail on architectures exposing partitioning.
- **Study notes:** Neutral factor in this AMD fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing topology for this cache.
- **Important config/symbol:** `12-15,44-47`.
- **Dependencies & integration role:** Cross-validates with `shared_cpu_map`; indicates which logical CPUs share this L3.
- **Risks:** Range parsing bugs; ordering/format assumptions.
- **Study notes:** Represents 8 logical CPUs sharing one L3 domain in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask-form CPU sharing topology.
- **Important config/symbol:** `0000f000,0000f000`.
- **Dependencies & integration role:** Machine-friendly counterpart to `shared_cpu_list`; parser may accept either/both.
- **Risks:** Endianness and segment-order interpretation errors in bitmap decoding.
- **Study notes:** Should map consistently to CPUs `12-15` and `44-47`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/size`
- **Purpose:** Reported total cache size string.
- **Important config/symbol:** `16384K`.
- **Dependencies & integration role:** Compared against geometry-derived size for consistency in tests.
- **Risks:** KB/KiB interpretation mismatch; string parsing edge cases (`K` suffix).
- **Study notes:** Matches `16384 sets * 64 line size * 16 ways * 1 = 16,777,216 bytes` (16 MiB).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important config/symbol:** `Unified`.
- **Dependencies & integration role:** Influences how capabilities describe cache function (vs `Data`/`Instruction`).
- **Risks:** Case-sensitive comparisons or enum mapping gaps.
- **Study notes:** Expected for L3 on many x86 systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture tree.
- **Important config/symbol:** empty file.
- **Dependencies & integration role:** Ensures parser/test path tolerates absent/empty nonessential metadata.
- **Risks:** Code that assumes non-empty files may error unexpectedly.
- **Study notes:** Useful negative/edge-case input.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important config/symbol:** `16`.
- **Dependencies & integration role:** Geometry input with sets and line size; part of capacity/topology interpretation.
- **Risks:** Treating associativity as optional may skew derived values.
- **Study notes:** Consistent with reported 16 MiB L3 in this fixture set.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/physical_line_partition

Source group: `group-030463-74696871f302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache metadata (`index3`) used in libvirt capability/resctrl test synthesis.
- **Important config:** `64` bytes cache line size.
- **Dependencies & integration:** Interpreted with `size`, `number_of_sets`, and `ways_of_associativity` to model cache geometry in generated caps XML.
- **Risks / study notes:** Geometry consistency checks should assume bytes (not bits); mismatched units can silently skew derived cache calculations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/id`
- **Purpose:** Stable cache identifier in the mock sysfs tree.
- **Important config:** `10` (cache ID).
- **Dependencies & integration:** Used to correlate shared cache instances across CPUs/siblings in topology parsing.
- **Risks / study notes:** ID uniqueness/scope assumptions (package-wide vs system-wide) are parser-sensitive; tests should not over-assume global uniqueness unless libvirt code does.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/level`
- **Purpose:** Declares hierarchy level of this cache node.
- **Important config:** `3` (L3).
- **Dependencies & integration:** Drives mapping of sysfs `index3` to L3 semantics in capability output.
- **Risks / study notes:** Level/index naming are related but not interchangeable; parser should trust file content, not path suffix alone.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/number_of_sets`
- **Purpose:** Cache geometry component for this L3 fixture.
- **Important config:** `16384` sets.
- **Dependencies & integration:** Combines with line size and associativity to validate/derive capacity.
- **Risks / study notes:** Potential integer overflow/precision issues in downstream arithmetic if types are too small in older code paths.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/physical_line_partition`
- **Purpose:** Exposes partitioning factor from sysfs cache API.
- **Important config:** `1` (no extra partitioning multiplier).
- **Dependencies & integration:** Part of full Linux cache geometry formula and parity with kernel-exported semantics.
- **Risks / study notes:** Some tooling ignores this field; if future fixtures use values >1, latent bugs may surface.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this L3 cache.
- **Important config:** `28-31,60-63`.
- **Dependencies & integration:** Must align with `shared_cpu_map`; used by topology/capability code to assign shared cache domains.
- **Risks / study notes:** Range parsing and sparse groups are common failure points; list/map divergence is a key fixture integrity risk.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important config:** `f0000000,f0000000`.
- **Dependencies & integration:** Machine-oriented companion to `shared_cpu_list`; parser may prefer one representation and cross-check with the other.
- **Risks / study notes:** Endianness/word-order interpretation errors are easy here; verify CPU-bit mapping logic against kernel sysfs conventions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/size`
- **Purpose:** Exported capacity value for this L3 cache fixture.
- **Important config:** `16384K` (16 MiB).
- **Dependencies & integration:** Compared with computed size from sets/ways/line size during validation or consumed directly in caps output.
- **Risks / study notes:** Suffix parsing (`K`) must be robust; binary-vs-decimal interpretation can cause subtle mismatches.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/type`
- **Purpose:** Cache function classification.
- **Important config:** `Unified`.
- **Dependencies & integration:** Influences how libvirt describes cache capabilities (data/instruction/unified taxonomy).
- **Risks / study notes:** Case-sensitive enum handling and unexpected kernel strings can break strict parsers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata in fixture.
- **Important config:** Empty content.
- **Dependencies & integration:** Verifies code paths tolerate absent/nonessential uevent data.
- **Risks / study notes:** Empty-file vs missing-file behavior may differ; tests should clarify expected handling for both.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index3/ways_of_associativity`
- **Purpose:** Associativity dimension of L3 cache geometry.
- **Important config:** `16` ways.
- **Dependencies & integration:** Together with sets and line size yields 16 MiB (`16384 * 16 * 64`), matching `size`.
- **Risks / study notes:** `0`/special kernel values in other systems may represent unknown or fully associative; this fixture uses a concrete numeric path.


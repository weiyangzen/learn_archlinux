# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/physical_line_partition

Source group: `group-030300-0fd7d7824fdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs `cache/index*/coherency_line_size` used by libvirt capability parsing tests.
- **Important value:** `64` bytes cache line.
- **Dependencies/Integration:** Interpreted with `size`, `number_of_sets`, and `ways_of_associativity` when reconstructing cache geometry in `vircaps2xmldata`.
- **Risks/Study notes:** Wrong line size would skew derived cache math and expected XML; verify consistency with AMD L1I norms.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/id`
- **Purpose:** Stable cache identifier from sysfs fixture.
- **Important value:** `24` (kernel-exposed cache ID).
- **Dependencies/Integration:** Used to distinguish cache instances across CPUs when building topology.
- **Risks/Study notes:** ID semantics are kernel/platform specific; avoid assuming globally meaningful ordering outside this fixture.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `1` => L1 cache.
- **Dependencies/Integration:** Combined with `type=Instruction` to classify as L1I in capability XML.
- **Risks/Study notes:** Mislabeling level changes topology interpretation and guest CPU feature exposure logic.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/number_of_sets`
- **Purpose:** Cache geometry input.
- **Important value:** `64` sets.
- **Dependencies/Integration:** With line size (`64`) and ways (`8`), implies `64*64*8 = 32768` bytes, matching `32K`.
- **Risks/Study notes:** Good internal consistency check target in tests.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/physical_line_partition`
- **Purpose:** Exposes partitioning factor in sysfs cache geometry.
- **Important value:** `1` (no extra partition multiplier).
- **Dependencies/Integration:** Included in size derivation formula used by some tools/parsers.
- **Risks/Study notes:** Often constant; parser should still read it, not hardcode assumptions.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important value:** `8,40` indicates shared by logical CPUs 8 and 40.
- **Dependencies/Integration:** Correlates with SMT sibling mapping and `shared_cpu_map`.
- **Risks/Study notes:** Parsing must handle ranges/lists generically; here it is a simple pair.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing scope.
- **Important value:** `00000100,00000100` (kernel bitmap chunks representing CPUs 8 and 40).
- **Dependencies/Integration:** Cross-check against `shared_cpu_list`; useful for topology parsing robustness.
- **Risks/Study notes:** Bitmap formatting/endian/chunk interpretation is error-prone; tests should validate both representations stay aligned.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/size`
- **Purpose:** Declared cache capacity string from sysfs.
- **Important value:** `32K`.
- **Dependencies/Integration:** Should match computed geometry from sets/ways/line size.
- **Risks/Study notes:** Unit-suffixed parsing (`K`) is a common parser edge case.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/type`
- **Purpose:** Cache function classification.
- **Important value:** `Instruction`.
- **Dependencies/Integration:** Together with `level=1`, defines this fixture as L1 instruction cache for capability output.
- **Risks/Study notes:** String enum handling must be strict enough for known values but resilient to kernel variants.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Important value:** Empty file.
- **Dependencies/Integration:** Usually ignored by cache capability parsing; presence mirrors real sysfs layout.
- **Risks/Study notes:** Parsers should tolerate empty optional files without warnings/failures.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index1/ways_of_associativity`
- **Purpose:** Associativity parameter for cache geometry.
- **Important value:** `8`-way.
- **Dependencies/Integration:** Used with sets and line size to validate/derive total cache size.
- **Risks/Study notes:** Another internal consistency anchor; mismatches indicate fixture corruption or parser bug.


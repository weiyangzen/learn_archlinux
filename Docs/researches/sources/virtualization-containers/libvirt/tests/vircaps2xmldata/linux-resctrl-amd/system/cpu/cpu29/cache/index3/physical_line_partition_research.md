# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/physical_line_partition

Source group: `group-030211-5e6763e0aa70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute `coherency_line_size` (cache line bytes) for `cpu29/index3`.
- **Important config/symbols:** `64` bytes.
- **Dependencies:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Used by libvirt `vircaps2xml` test data to emulate host cache topology.
- **Risks:** If inconsistent with other cache geometry files, capability parsing tests may validate impossible hardware.
- **Study notes:** 64B is a common L3 line size and matches expected x86 behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/id`
- **Purpose:** Fixture for cache instance identifier.
- **Important config/symbols:** `10`.
- **Dependencies:** Should align with how sibling CPUs reference the same shared LLC slice.
- **Integration role:** Helps parser distinguish/cache-group instances across CPUs.
- **Risks:** Non-unique or mismatched IDs can break dedup/grouping logic in capability generation.
- **Study notes:** Treat as topology metadata, not a performance parameter.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/level`
- **Purpose:** Cache hierarchy level fixture.
- **Important config/symbols:** `3` (L3).
- **Dependencies:** Must be coherent with `type=Unified` and large `size`.
- **Integration role:** Drives XML capability output for cache level labeling.
- **Risks:** Wrong level can misrepresent NUMA/cache planning in higher layers.
- **Study notes:** `index3` naming does not itself guarantee L3; this file is the authoritative level indicator.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/number_of_sets`
- **Purpose:** Fixture for cache set count.
- **Important config/symbols:** `16384`.
- **Dependencies:** Combined with line size, associativity, partitioning to derive capacity.
- **Integration role:** Supports realistic cache geometry in test host capabilities.
- **Risks:** Geometry mismatch versus `size` can expose parser assumptions or hide real bugs.
- **Study notes:** With current siblings, computed size matches `16384K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/physical_line_partition`
- **Purpose:** Fixture for physical line partition factor.
- **Important config/symbols:** `1`.
- **Dependencies:** Multiplies into total capacity formula.
- **Integration role:** Completes cache geometry model for parser inputs.
- **Risks:** Non-default values may be poorly handled if test coverage is narrow.
- **Study notes:** `1` means no extra partition multiplier beyond sets/ways/line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing mask for this cache.
- **Important config/symbols:** `28-31,60-63`.
- **Dependencies:** Should match `shared_cpu_map`.
- **Integration role:** Used to validate cache sharing topology exported by capability logic.
- **Risks:** Divergence from bitmap file can cause ambiguous fixture expectations.
- **Study notes:** Indicates LLC shared across 8 logical CPUs (likely SMT pairs across a core complex).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/shared_cpu_map`
- **Purpose:** Bitmap-form CPU sharing representation.
- **Important config/symbols:** `f0000000,f0000000`.
- **Dependencies:** Alternate encoding of `shared_cpu_list`; both should represent same CPU set.
- **Integration role:** Exercises parser paths that consume cpumap format.
- **Risks:** Endianness/word-order interpretation errors are a classic cpumap parsing pitfall.
- **Study notes:** Hex `f0000000` blocks correspond to contiguous high-bit CPU ranges, consistent with listed ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/size`
- **Purpose:** Total cache capacity fixture.
- **Important config/symbols:** `16384K` (16 MiB).
- **Dependencies:** Must match derived geometry from line size/sets/ways/partition.
- **Integration role:** Printed into capabilities and used for topology/resource reasoning.
- **Risks:** Unit parsing (`K`) and binary-vs-decimal interpretation can cause subtle mismatches.
- **Study notes:** 64 * 16384 * 16 * 1 = 16,777,216 bytes = 16 MiB, consistent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/type`
- **Purpose:** Cache type classification fixture.
- **Important config/symbols:** `Unified`.
- **Dependencies:** Should align with L3 `level` and expected AMD LLC behavior.
- **Integration role:** Affects capability XML semantics (instruction/data split vs unified).
- **Risks:** Incorrect type can distort scheduler/placement assumptions in consumers.
- **Study notes:** Unified at L3 is typical; useful as a baseline fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture tree.
- **Important config/symbols:** Empty file.
- **Dependencies:** None visible in provided data; may be ignored by parser.
- **Integration role:** Ensures fixture mirrors real sysfs layout even when attribute is empty.
- **Risks:** If code assumes non-empty uevent payload, this fixture may trigger edge-case handling.
- **Study notes:** Empty-value handling is worth keeping in regression coverage.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index3/ways_of_associativity`
- **Purpose:** Fixture for cache associativity (ways).
- **Important config/symbols:** `16`.
- **Dependencies:** Part of capacity/geometry consistency checks with sets/line size/size.
- **Integration role:** Contributes to realistic LLC description in test capabilities.
- **Risks:** Wrong associativity can pass superficial tests while violating derived-size invariants.
- **Study notes:** 16-way LLC aligns with the provided 16 MiB geometry.


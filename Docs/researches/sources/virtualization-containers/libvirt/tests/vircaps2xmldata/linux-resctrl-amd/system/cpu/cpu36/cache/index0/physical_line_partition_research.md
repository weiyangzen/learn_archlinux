# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/physical_line_partition

Source group: `group-030264-15bc647c0572`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/coherency_line_size`
- **Purpose:** Encodes cache line size for `cpu36` L1 data cache in a libvirt sysfs test fixture.
- **Important symbols/config:** `64` (bytes), matching common x86_64 cache line granularity.
- **Dependencies:** Consumed with sibling cache attributes (`size`, `ways_of_associativity`, `number_of_sets`) by test parsers.
- **Integration role:** Helps `vircaps2xml` logic reconstruct cache topology/capabilities from mocked `/sys`.
- **Risks:** Unit ambiguity if parser assumes non-byte units; mismatch with other cache geometry fields can imply inconsistent synthetic hardware.
- **Study notes:** Cross-check derived cache size: `64 (line) * 64 (sets) * 8 (ways) = 32768` bytes (`32K`), internally consistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/id`
- **Purpose:** Provides cache ID for this cache index entry.
- **Important symbols/config:** `16` (kernel-exposed cache identifier).
- **Dependencies:** Interpreted alongside `level`, `type`, and shared CPU metadata.
- **Integration role:** Enables parser behavior around unique/shared cache instance identification.
- **Risks:** ID semantics are platform/kernel-specific; tests should avoid over-assuming monotonic/global meaning.
- **Study notes:** Treat as opaque identifier in research unless parser explicitly maps meaning.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbols/config:** `1` meaning L1 cache.
- **Dependencies:** Must align with `type=Data` to represent L1D.
- **Integration role:** Drives XML capability output for cache hierarchy modeling.
- **Risks:** Wrong level causes incorrect guest/host capability description.
- **Study notes:** Combine with `index0` and `type` to understand kernel’s per-level/per-type enumeration pattern.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/number_of_sets`
- **Purpose:** Supplies cache set count.
- **Important symbols/config:** `64` sets.
- **Dependencies:** Geometry depends on `coherency_line_size` and `ways_of_associativity`.
- **Integration role:** Used in validation/derivation of total cache capacity.
- **Risks:** Parser bugs may ignore this and trust `size` only; inconsistency could expose error handling paths.
- **Study notes:** With current sibling values, geometry is coherent with `32K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/physical_line_partition`
- **Purpose:** Captures physical line partitioning factor.
- **Important symbols/config:** `1` indicates no extra partitioning multiplier.
- **Dependencies:** Related to cache geometry fields and kernel cacheinfo semantics.
- **Integration role:** Completes low-level cache descriptor in mocked sysfs tree.
- **Risks:** Often underused field; parsers may mishandle non-1 values if not tested elsewhere.
- **Study notes:** This fixture value is “baseline/simple case.”

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/shared_cpu_list`
- **Purpose:** Lists logical CPUs sharing this cache.
- **Important symbols/config:** `4,36` (pair of SMT siblings sharing L1D).
- **Dependencies:** Should match bitmask in `shared_cpu_map`.
- **Integration role:** Critical for topology and cache-sharing representation in capability output.
- **Risks:** List/map mismatch can reveal parser trust-order bugs; CPU numbering assumptions may break on different topologies.
- **Study notes:** Suggests `cpu36` is sibling-threaded with `cpu4`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPU set.
- **Important symbols/config:** `00000010,00000010` (kernel-formatted CPU map segments).
- **Dependencies:** Must correspond to `shared_cpu_list`.
- **Integration role:** Exercises parser support for map-style affinity metadata.
- **Risks:** Endianness/segment-order parsing mistakes are common; malformed interpretation can corrupt topology.
- **Study notes:** Keep as authoritative raw kernel-style encoding; compare parser-decoded CPUs against list form.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/size`
- **Purpose:** Declares cache capacity string.
- **Important symbols/config:** `32K`.
- **Dependencies:** Should align with computed geometry from line/set/way fields.
- **Integration role:** Likely emitted directly or normalized in capability XML.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can cause subtle discrepancies.
- **Study notes:** Here it matches computed 32768 bytes exactly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/type`
- **Purpose:** Identifies cache kind.
- **Important symbols/config:** `Data` (not Instruction/Unified).
- **Dependencies:** Interacts with `level=1` to define L1D.
- **Integration role:** Affects cache classification in generated capabilities.
- **Risks:** String matching is case/value sensitive; parser must handle kernel-provided vocabulary correctly.
- **Study notes:** Useful to confirm multi-index cache entries likely separate L1I/L2/etc.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/uevent`
- **Purpose:** Placeholder for uevent metadata in sysfs fixture.
- **Important symbols/config:** Empty content.
- **Dependencies:** None evident for cache parsing in this fixture.
- **Integration role:** Ensures file presence behavior can be tested even when no payload exists.
- **Risks:** Parsers that assume non-empty content may fail unexpectedly.
- **Study notes:** Empty `uevent` appears intentional; treat as optional/non-semantic for this test.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index0/ways_of_associativity`
- **Purpose:** Records cache associativity.
- **Important symbols/config:** `8` ways.
- **Dependencies:** Couples with `line_size` and `number_of_sets` for size derivation.
- **Integration role:** Contributes to detailed cache capability modeling and consistency checks.
- **Risks:** Non-power-of-two or fully-associative edge cases may need separate fixtures; this is a standard value.
- **Study notes:** Combined geometry confirms this fixture models a conventional 32KB 8-way L1 data cache shared by SMT pair.


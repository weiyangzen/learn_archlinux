# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/physical_line_partition

Source group: `group-030139-a1f099afcbfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size for `cpu2/cache/index1`.
- **Important config/symbols:** `64` (bytes), consistent with typical x86 L1 cache line size.
- **Dependencies:** Interpreted with sibling cache attributes (`size`, `number_of_sets`, `ways_of_associativity`) by libvirt test parsers.
- **Integration role:** Helps `vircaps2xml` test logic reconstruct cache geometry/capabilities from mocked sysfs.
- **Risks:** Unit ambiguity if parser mishandles bytes vs KiB fields; mismatch with other geometry fields would indicate inconsistent fixture.
- **Study notes:** Cross-check formula `sets * ways * line_size` against `size` for internal consistency.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/id`
- **Purpose:** Provides cache ID for this cache index fixture.
- **Important config/symbols:** `2` (numeric cache identifier).
- **Dependencies:** Meaning depends on Linux sysfs cache ID semantics and how libvirt groups shared caches.
- **Integration role:** Can be used to correlate cache instances across CPUs in capability synthesis.
- **Risks:** ID interpretation may be platform-specific; over-relying on it could cause fragile matching.
- **Study notes:** Compare with IDs in other `cpu*/cache/index*` fixtures to see grouping strategy.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/level`
- **Purpose:** Declares cache hierarchy level for this index entry.
- **Important config/symbols:** `1` (L1 cache).
- **Dependencies:** Combined with `type` to classify this as L1 instruction cache.
- **Integration role:** Affects emitted topology/capability XML ordering and cache classification.
- **Risks:** If index ordering and `level` diverge, parser assumptions may break.
- **Study notes:** Validate that sibling index files represent expected L1d/L1i/L2/L3 mapping.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/number_of_sets`
- **Purpose:** Supplies set count for cache geometry.
- **Important config/symbols:** `64` sets.
- **Dependencies:** Interacts with `ways_of_associativity` and `coherency_line_size` to define capacity.
- **Integration role:** Enables tests to verify parser computes/accepts realistic cache structure.
- **Risks:** Inconsistent geometry can silently skew derived size calculations if parser trusts one field over another.
- **Study notes:** With current fixture: `64 sets * 8 ways * 64 B = 32 KiB`, matching `size`.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/physical_line_partition`
- **Purpose:** Provides physical line partitioning factor.
- **Important config/symbols:** `1` (no additional partition split in this representation).
- **Dependencies:** Relevant in full cache geometry interpretation per Linux cacheinfo conventions.
- **Integration role:** Completes cache metadata set expected by parsers reading sysfs-like trees.
- **Risks:** Often overlooked field; parser omissions can reduce fidelity or fail strict comparison tests.
- **Study notes:** Keep as baseline/simple value in fixture; useful for checking parser default handling.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/shared_cpu_list`
- **Purpose:** Encodes CPUs sharing this cache instance.
- **Important config/symbols:** `2,34`.
- **Dependencies:** Must align with `shared_cpu_map` bitmap and overall CPU topology fixture.
- **Integration role:** Critical for determining cache sharing domains in capability output.
- **Risks:** Topology mismatch between list/map can cause inconsistent cache-sharing inference.
- **Study notes:** Pattern suggests two logical CPUs (likely SMT siblings) share this L1I cache entry in fixture model.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/shared_cpu_map`
- **Purpose:** Bitmap form of cache-sharing CPU set.
- **Important config/symbols:** `00000004,00000004` (bitmask chunks indicating CPUs 2 and 34).
- **Dependencies:** Should be semantically equivalent to `shared_cpu_list`.
- **Integration role:** Tests parser support for map-based CPU set parsing and cross-validation.
- **Risks:** Endianness/chunk-order parsing mistakes are common and can mis-map CPU membership.
- **Study notes:** Good fixture for validating dual-word CPU masks in >32 CPU layouts.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/size`
- **Purpose:** Human-readable cache capacity field.
- **Important config/symbols:** `32K` (32 KiB).
- **Dependencies:** Should match computed geometry from sets/ways/line size.
- **Integration role:** Used directly or as a sanity check when generating capabilities XML.
- **Risks:** Parser differences around `K` interpretation (1000 vs 1024) can introduce subtle discrepancies.
- **Study notes:** Here it is consistent with binary 32 KiB geometry.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/type`
- **Purpose:** Specifies cache type classification.
- **Important config/symbols:** `Instruction`.
- **Dependencies:** Coupled with `level=1` to represent L1I.
- **Integration role:** Influences cache role labeling in exported host capabilities.
- **Risks:** String matching can be brittle if parser expects exact kernel spellings/case.
- **Study notes:** Distinguish from `Data`/`Unified` entries in adjacent cache index fixtures.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs `uevent` node in fixture tree.
- **Important config/symbols:** Empty content.
- **Dependencies:** Exists mainly for filesystem shape fidelity; likely not semantically consumed.
- **Integration role:** Ensures tests run against realistic directory/file presence even when data is absent.
- **Risks:** Parsers that assume non-empty `uevent` could fail unexpectedly.
- **Study notes:** Useful edge case for empty-file handling in scan logic.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index1/ways_of_associativity`
- **Purpose:** Declares associativity (number of ways) for this cache.
- **Important config/symbols:** `8` ways.
- **Dependencies:** Combined with sets and line size to derive total capacity.
- **Integration role:** Participates in cache geometry representation in test-derived capabilities.
- **Risks:** Associativity parsing errors can distort derived cache metadata while still producing plausible output.
- **Study notes:** Current values form a coherent L1I profile: 8-way, 64 sets, 64-byte lines, 32 KiB total.


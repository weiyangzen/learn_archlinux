# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/physical_line_partition

Source group: `group-030106-11996b397d32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/coherency_line_size`
- **Purpose:** Test-fixture value mirroring Linux sysfs L3 cache line size for `cpu15/cache/index3`.
- **Important symbol/config:** `64` (bytes per cache line).
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Used by libvirt capability parsing tests (`vircaps2xml`) to model cache geometry.
- **Risks/study notes:** If inconsistent with other geometry fields, derived size checks fail.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/id`
- **Purpose:** Provides cache instance identifier from sysfs.
- **Important symbol/config:** `2` (cache ID).
- **Dependencies:** Compared with sibling CPUs’ cache IDs to detect shared LLC domains.
- **Integration role:** Helps test cache-topology grouping logic in capability generation.
- **Risks/study notes:** Wrong ID can mis-group CPUs into incorrect cache-sharing clusters.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `3` (L3 / LLC).
- **Dependencies:** Must align with directory `index3` semantics and cache `type`.
- **Integration role:** Drives XML emission for cache level classification.
- **Risks/study notes:** Level/type mismatch can cause malformed or misleading host cache capabilities.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/number_of_sets`
- **Purpose:** Encodes set count for this cache.
- **Important symbol/config:** `16384` sets.
- **Dependencies:** Combined with line size, partition, and associativity for total size validation.
- **Integration role:** Input to cache geometry reported by tests.
- **Risks/study notes:** Geometry drift breaks internal consistency with `size` (`16384K`).

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/physical_line_partition`
- **Purpose:** Sysfs cache partition multiplier.
- **Important symbol/config:** `1` (no extra partition multiplier effect).
- **Dependencies:** Part of size formula with sets/ways/line size.
- **Integration role:** Ensures parser handles full kernel cache-geometry field set.
- **Risks/study notes:** Non-1 values are edge cases; this fixture covers the common/simple case.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this L3 cache.
- **Important symbol/config:** `12-15,44-47`.
- **Dependencies:** Should match `shared_cpu_map` bitmask representation.
- **Integration role:** Validates parser handling of CPU range-list topology strings.
- **Risks/study notes:** Format parsing (ranges + comma groups) is a common failure surface.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of the same shared-cache CPU domain.
- **Important symbol/config:** `0000f000,0000f000`.
- **Dependencies:** Cross-checks with `shared_cpu_list` (`12-15` and `44-47`).
- **Integration role:** Exercises mask parsing path, not just textual list parsing.
- **Risks/study notes:** Endianness/word-splitting assumptions can cause incorrect CPU affinity mapping.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/size`
- **Purpose:** Declared cache capacity string from sysfs.
- **Important symbol/config:** `16384K` (16 MiB).
- **Dependencies:** Must equal derived geometry: `64 * 16384 * 1 * 16 = 16,777,216` bytes.
- **Integration role:** Used directly in generated host capability cache descriptors.
- **Risks/study notes:** Unit parsing (`K`) and binary/decimal interpretation can introduce subtle bugs.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Must pair coherently with `level=3` for LLC representation.
- **Integration role:** Affects XML cache type attributes and downstream capability consumers.
- **Risks/study notes:** Type enum handling should tolerate kernel-provided canonical strings only.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture tree.
- **Important symbol/config:** Empty content.
- **Dependencies:** Tests should not require non-empty data for cache capability extraction.
- **Integration role:** Confirms parser robustness when optional/unneeded sysfs files are blank.
- **Risks/study notes:** Over-strict readers may treat emptiness as an error.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity value.
- **Important symbol/config:** `16` ways.
- **Dependencies:** Final input in size/geometry consistency with sets and line size.
- **Integration role:** Validates associativity parsing and reporting in vircaps XML.
- **Risks/study notes:** Associativity special values (fully associative markers on some systems) are not covered by this fixture.


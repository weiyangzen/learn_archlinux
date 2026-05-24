# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/physical_line_partition

Source group: `group-030120-3ff4ab46d0cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/coherency_line_size`
- **Purpose:** Captures cache coherency line size for this cache index in the libvirt sysfs test fixture.
- **Important value:** `64` (bytes per cache line).
- **Dependencies/Integration:** Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry and derived size.
- **Risks:** Unit confusion (bytes vs KiB) or parser treating numeric text as non-integer.
- **Study notes:** `64 * 16384 * 16 * 1 = 16 MiB`, which matches `size=16384K`.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/id`
- **Purpose:** Provides kernel cache ID for this cache object.
- **Important value:** `8`.
- **Dependencies/Integration:** Correlates cache instances across CPUs that share the same physical cache.
- **Risks:** Assuming IDs are globally stable across hosts; they are topology-specific.
- **Study notes:** Best treated as fixture identity metadata, not a portable hardware fingerprint.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/level`
- **Purpose:** Encodes cache hierarchy level.
- **Important value:** `3` (L3).
- **Dependencies/Integration:** Drives logic that distinguishes LLC behavior from L1/L2 in capability conversion.
- **Risks:** Misclassification if parser maps levels incorrectly.
- **Study notes:** This file anchors the interpretation of `index3` as a level-3 cache entry.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/number_of_sets`
- **Purpose:** Stores cache set count for this cache.
- **Important value:** `16384`.
- **Dependencies/Integration:** Part of cache size/geometry consistency checks with line size and associativity.
- **Risks:** Integer-width issues in strict parsers on unusual large values.
- **Study notes:** Combined with other geometry fields, yields 16 MiB total capacity.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/physical_line_partition`
- **Purpose:** Represents physical line partition factor from sysfs cache metadata.
- **Important value:** `1`.
- **Dependencies/Integration:** Multiplier in canonical cache size formula.
- **Risks:** Some tooling ignores this field; that can break size reconciliation on non-`1` hardware.
- **Study notes:** Here it is neutral, so geometry is straightforward.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `16-19,48-51`.
- **Dependencies/Integration:** Topology-sharing input for libvirt capability generation and resctrl-related grouping.
- **Risks:** Range parsing bugs (`-`, `,`) can miscompute sharing domains.
- **Study notes:** Indicates this L3 is shared by eight logical CPUs (likely SMT pairs across cores).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPU membership.
- **Important value:** `000f0000,000f0000`.
- **Dependencies/Integration:** Should be semantically equivalent to `shared_cpu_list`; useful for cross-checking parser paths.
- **Risks:** Endianness/word-order mistakes when decoding comma-separated mask segments.
- **Study notes:** Expected to map to CPUs `16-19` and `48-51` in this fixture.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/size`
- **Purpose:** Exposes cache capacity string.
- **Important value:** `16384K` (16 MiB).
- **Dependencies/Integration:** Validation target for geometry-derived capacity and XML output fields.
- **Risks:** Parser must handle suffixed units (`K`) correctly.
- **Study notes:** Matches computed geometry exactly, reinforcing fixture consistency.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/type`
- **Purpose:** Declares cache type classification.
- **Important value:** `Unified`.
- **Dependencies/Integration:** Affects how cache is represented in capabilities (instruction/data split vs unified).
- **Risks:** Hard-coded enum mapping can fail if unexpected strings appear.
- **Study notes:** Consistent with typical L3 behavior on x86 server CPUs.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important value:** Empty content.
- **Dependencies/Integration:** Confirms tests tolerate optional/empty sysfs files.
- **Risks:** Code that assumes non-empty uevent payload may crash or mis-parse.
- **Study notes:** Important edge case coverage in fixture-driven parsing.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/cache/index3/ways_of_associativity`
- **Purpose:** Stores cache associativity (ways).
- **Important value:** `16`.
- **Dependencies/Integration:** Key geometry input alongside line size and set count.
- **Risks:** Misreading as decimal/string hybrid or not validating against `size`.
- **Study notes:** `16-way` with `16384` sets and `64`-byte lines is consistent with `16 MiB` LLC.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/physical_line_partition

Source group: `group-030091-bcb6427ad6b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size.
- **Important config/symbol:** `64` (bytes per cache line).
- **Dependencies/integration:** Consumed with `number_of_sets`, `ways_of_associativity`, `size` when libvirt test code reconstructs cache geometry.
- **Risks:** Unit assumptions (bytes) must match parser expectations.
- **Study note:** `64` is consistent with common x86 cache-line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Important config/symbol:** `9`.
- **Dependencies/integration:** Used as metadata; may be compared/sorted by tooling that enumerates cache entries.
- **Risks:** ID semantics are kernel-defined and not globally stable across hosts.
- **Study note:** Treat as opaque identifier, not a topology key by itself.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config/symbol:** `2` (L2).
- **Dependencies/integration:** Combined with `type` and `size` to emit capability XML describing cache tiers.
- **Risks:** Mislabeling level would misrepresent topology in generated capabilities.
- **Study note:** `index2` here maps to L2 in this fixture, not necessarily by index number universally.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/number_of_sets`
- **Purpose:** Cache geometry parameter.
- **Important config/symbol:** `2048` sets.
- **Dependencies/integration:** Used with line size, associativity, partitioning for derived capacity checks.
- **Risks:** Parser bugs around numeric parsing/overflow would surface here.
- **Study note:** `2048 * 8 * 64 * 1 = 1,048,576` bytes, matching `1024K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/physical_line_partition`
- **Purpose:** Sysfs cache partition factor fixture.
- **Important config/symbol:** `1`.
- **Dependencies/integration:** Multiplier in effective cache-size calculation from geometry fields.
- **Risks:** Often overlooked; non-`1` cases can expose logic gaps, but this fixture uses simplest case.
- **Study note:** Keeps computed size straightforward for regression validation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing topology for this cache.
- **Important config/symbol:** `13,45`.
- **Dependencies/integration:** Cross-checked with `shared_cpu_map`; informs whether cache is private vs shared in capability output.
- **Risks:** List/map mismatch can hide parser defects if only one field is trusted.
- **Study note:** Indicates this L2 is shared by two logical CPUs in the fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPU set.
- **Important config/symbol:** `00002000,00002000`.
- **Dependencies/integration:** Alternate representation of `shared_cpu_list`, used by code paths that parse cpumasks.
- **Risks:** Endianness/word-order parsing bugs are common with multiword masks.
- **Study note:** Appears consistent with CPUs 13 and 45 (bit 13 in two 32-bit segments).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/size`
- **Purpose:** Declared cache capacity string.
- **Important config/symbol:** `1024K`.
- **Dependencies/integration:** Compared against or derived from geometry fields in test logic.
- **Risks:** String-unit parsing (`K` vs KiB assumptions) can cause subtle mismatches.
- **Study note:** Numerically consistent with sets/ways/line/partition values in this group.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important config/symbol:** `Unified`.
- **Dependencies/integration:** Drives capability labeling (unified vs instruction/data split).
- **Risks:** Wrong type affects guest/host topology interpretation in tests.
- **Study note:** Expected for many L2 caches on AMD systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important config/symbol:** Empty content.
- **Dependencies/integration:** Verifies parser behavior with optional/blank files.
- **Risks:** Code that assumes non-empty uevent content may fail unexpectedly.
- **Study note:** Useful negative-case fixture; absence should be tolerated.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important config/symbol:** `8` ways.
- **Dependencies/integration:** Core input for geometry-derived size and cache characterization.
- **Risks:** Treating special values (e.g., fully associative markers) incorrectly is a known parser risk; not triggered here.
- **Study note:** Together with sets/line size gives a standard 1 MiB 8-way L2 profile.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/physical_line_partition

Source group: `group-030601-8702e61b22f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size (`/sys/devices/system/cpu/.../cache/index2/coherency_line_size`).
- **Important config/symbol:** `64` bytes.
- **Dependencies/integration:** Consumed by libvirt capability parsing tests (`vircaps2xml`) from this mocked sysfs tree.
- **Risks:** Unit mismatch bugs (bytes vs bits) would corrupt derived cache calculations.
- **Study notes:** Matches common x86 cache-line size and is consistent with other index2 geometry fields.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/id`
- **Purpose:** Cache instance identifier in fixture.
- **Important config/symbol:** `7`.
- **Dependencies/integration:** Parser may use it for stable cache object identity/order.
- **Risks:** Treating `id` as globally unique across all sockets/levels may be unsafe in generic logic.
- **Study notes:** Keep distinct from `index2` (directory index) and `level` (cache hierarchy level).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for this cache index.
- **Important config/symbol:** `2` (L2).
- **Dependencies/integration:** Used when emitting cache topology in capability XML.
- **Risks:** Mislabeling level causes wrong topology representation and scheduling assumptions.
- **Study notes:** `type=Unified` + `level=2` indicates a unified L2 cache.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/number_of_sets`
- **Purpose:** Cache geometry parameter in fixture.
- **Important config/symbol:** `2048` sets.
- **Dependencies/integration:** Combined with associativity and line size to validate/derive cache capacity.
- **Risks:** Parsing as string without numeric normalization can break arithmetic checks.
- **Study notes:** With current data: `2048 sets * 16 ways * 64 B = 2,097,152 B`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/physical_line_partition`
- **Purpose:** Exposes physical line partition count.
- **Important config/symbol:** `1`.
- **Dependencies/integration:** Part of Linux cache geometry interface; may factor into full size derivation.
- **Risks:** Ignoring this field is usually harmless here (`1`) but can be wrong on architectures where it differs.
- **Study notes:** Current value keeps effective line factor unchanged.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Important config/symbol:** `18,42`.
- **Dependencies/integration:** Important for sibling/core grouping in capabilities output.
- **Risks:** Parser must handle list/range formats consistently across fixtures.
- **Study notes:** Indicates this L2 is shared by exactly two logical CPUs in this mock topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbol:** `0400,00040000`.
- **Dependencies/integration:** Alternative to `shared_cpu_list`; parser may reconcile both.
- **Risks:** Chunk ordering/endianness interpretation is easy to get wrong.
- **Study notes:** This map is consistent with CPUs 18 and 42 when interpreted in kernel-style comma-separated 32-bit chunks (higher CPUs first).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/size`
- **Purpose:** Cache capacity string for this cache index.
- **Important config/symbol:** `2048K`.
- **Dependencies/integration:** Directly surfaced in capability XML or cross-checked against geometry fields.
- **Risks:** K-suffix parsing differences (KiB vs KB) can create off-by-2.4% mismatches.
- **Study notes:** Numerically matches derived size from sets/ways/line/partition (2 MiB).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/type`
- **Purpose:** Declares cache type classification.
- **Important config/symbol:** `Unified`.
- **Dependencies/integration:** Affects XML semantics (instruction/data split vs unified cache node).
- **Risks:** Enum/string mapping bugs (`Unified` casing/normalization) can break expected output.
- **Study notes:** Coherent with L2 behavior in many modern CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/uevent`
- **Purpose:** Placeholder for uevent metadata in sysfs-like tree.
- **Important config/symbol:** empty content.
- **Dependencies/integration:** Usually non-essential for cache capability extraction.
- **Risks:** Code that assumes non-empty `uevent` may fail on valid empty fixtures.
- **Study notes:** Empty file here likely intentionally tests parser robustness against absent optional metadata.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important config/symbol:** `16` ways.
- **Dependencies/integration:** Core input for cache geometry/capacity interpretation.
- **Risks:** Special kernel sentinel values (e.g., fully associative markers in some contexts) need handling; here it is a normal numeric value.
- **Study notes:** Together with sets and line size, this confirms a 2 MiB L2 fixture profile.


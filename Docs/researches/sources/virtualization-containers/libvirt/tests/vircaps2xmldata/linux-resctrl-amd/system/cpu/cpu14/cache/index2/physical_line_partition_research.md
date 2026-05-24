# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/physical_line_partition

Source group: `group-030098-12343546571b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for `cpu14` cache `index2`.
- **Important symbol/config:** `64` bytes line size.
- **Dependencies:** Linux sysfs cache topology (`/sys/devices/system/cpu/.../cache/index*/`).
- **Integration role:** Used by libvirt test data conversion (`vircaps2xml`) to model cache geometry.
- **Risks:** Wrong line size would skew computed cache capacity/associativity validation.
- **Study notes:** Consistent with common x86 L2 line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/id`
- **Purpose:** Stable cache ID for this cache instance.
- **Important symbol/config:** `10`.
- **Dependencies:** Kernel-exposed cache ID semantics.
- **Integration role:** Helps correlate shared cache instances across CPUs.
- **Risks:** ID meaning can vary by platform/kernel; avoid over-interpreting as global ordering.
- **Study notes:** Should be read with `shared_cpu_list/map`, not alone.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/level`
- **Purpose:** Cache hierarchy level metadata.
- **Important symbol/config:** `2` (L2).
- **Dependencies:** Kernel cache topology export.
- **Integration role:** Determines where this cache fits in capability XML hierarchy.
- **Risks:** Mislabeling level breaks topology rendering and cache tuning assumptions.
- **Study notes:** Matches expected L2 size/associativity values in companion files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/number_of_sets`
- **Purpose:** Set count in cache geometry.
- **Important symbol/config:** `2048` sets.
- **Dependencies:** Must align with line size, ways, and partitioning.
- **Integration role:** Participates in capacity derivation/validation.
- **Risks:** Inconsistent geometry fields can cause parser or test mismatch.
- **Study notes:** With other fields, yields exactly `1024K` (see `size`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/physical_line_partition`
- **Purpose:** Physical line partition factor in cache geometry.
- **Important symbol/config:** `1`.
- **Dependencies:** Geometry formula inputs.
- **Integration role:** Confirms no extra partition multiplier beyond baseline.
- **Risks:** Non-1 values are easy to mishandle if code assumes constant `1`.
- **Study notes:** Here it simplifies size math directly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Important symbol/config:** `14,46`.
- **Dependencies:** CPU topology/thread pairing layout.
- **Integration role:** Critical for mapping shared-cache domains in generated capabilities.
- **Risks:** Bad sharing data causes incorrect NUMA/cache scheduling guidance.
- **Study notes:** Indicates this L2 is shared by exactly two logical CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of `shared_cpu_list`.
- **Important symbol/config:** `00004000,00004000`.
- **Dependencies:** Kernel CPU mask formatting (comma-separated 32-bit chunks).
- **Integration role:** Machine-oriented verification of sharing relationship.
- **Risks:** Parser bugs around mask chunk ordering/endianness are common.
- **Study notes:** Bit 14 set in both chunks aligns with CPUs `14` and `46` (`46 = 32 + 14`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/size`
- **Purpose:** Reported cache capacity.
- **Important symbol/config:** `1024K`.
- **Dependencies:** Should match geometry fields.
- **Integration role:** Directly surfaced in capabilities output and validation fixtures.
- **Risks:** Unit parsing (`K`) must be consistent; mismatch with computed size can signal stale fixture data.
- **Study notes:** `2048 sets * 8 ways * 64B * 1 = 1,048,576B = 1024K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/type`
- **Purpose:** Cache content type classification.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Kernel cache type taxonomy (`Data`, `Instruction`, `Unified`).
- **Integration role:** Affects XML labeling and consumer interpretation of cache behavior.
- **Risks:** Wrong type can mislead workload placement/optimization logic.
- **Study notes:** Unified L2 is expected on many AMD x86 parts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/uevent`
- **Purpose:** Optional uevent metadata placeholder from sysfs.
- **Important symbol/config:** Empty content.
- **Dependencies:** Kernel may leave this empty for cache entries.
- **Integration role:** Tests parser tolerance for empty optional files.
- **Risks:** Code assuming non-empty strings may regress on real systems.
- **Study notes:** Good negative/edge-case fixture input.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index2/ways_of_associativity`
- **Purpose:** Associativity degree of the cache.
- **Important symbol/config:** `8` ways.
- **Dependencies:** Geometry consistency with sets/line size/size.
- **Integration role:** Used in cache capability representation and validation.
- **Risks:** Associativity parsing errors can corrupt derived cache model.
- **Study notes:** Together with sets and line size confirms a 1 MiB L2 cache profile.


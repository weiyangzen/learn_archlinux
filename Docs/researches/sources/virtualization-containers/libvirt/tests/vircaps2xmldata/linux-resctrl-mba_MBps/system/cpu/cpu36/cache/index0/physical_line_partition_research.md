# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/physical_line_partition

Source group: `group-030739-e033cc442b00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/coherency_line_size`
- **Purpose:** Captures L1 data cache coherency line size for `cpu36`/`index0` in a sysfs-style test fixture.
- **Important symbol/config:** Value is `64` (bytes), a core cache geometry parameter.
- **Dependencies:** Interpreted together with `size`, `ways_of_associativity`, and `number_of_sets`.
- **Integration role:** Feeds libvirt `vircaps2xml` test input so cache topology rendering/parsing matches kernel-exposed values.
- **Risks:** Unit ambiguity if parser assumes non-byte units; mismatch with other geometry fields can expose fixture inconsistency.
- **Study notes:** Check whether libvirt normalizes cache line size directly or only propagates it.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/id`
- **Purpose:** Provides kernel cache identifier for this cache index.
- **Important symbol/config:** Value `11`.
- **Dependencies:** Meaningful only in relation to other CPUs/cache indices that may share or repeat IDs.
- **Integration role:** Helps emulate realistic `/sys/devices/system/cpu/.../cache/index*/id` content in regression tests.
- **Risks:** ID semantics are platform-dependent; tests should avoid overfitting to exact numeric ID meaning.
- **Study notes:** Compare with sibling CPU fixtures to confirm sharing/domain behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** Value `1` => L1 cache.
- **Dependencies:** Combined with `type=Data` to classify this as L1D.
- **Integration role:** Drives capability XML fields that encode cache level/type.
- **Risks:** Incorrect level would skew topology reporting and downstream scheduling assumptions.
- **Study notes:** Validate parser path for L1 data vs L1 instruction split.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/number_of_sets`
- **Purpose:** Encodes cache set count.
- **Important symbol/config:** Value `64`.
- **Dependencies:** Forms cache size relation with line size and associativity.
- **Integration role:** Supplies low-level geometry realism in fixture data.
- **Risks:** If geometry math is validated, inconsistent values can break tests unexpectedly.
- **Study notes:** `64 sets * 12 ways * 64B line = 49152B (48K)`, consistent with `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/physical_line_partition`
- **Purpose:** Exposes physical line partitioning factor.
- **Important symbol/config:** Value `1`.
- **Dependencies:** Another geometry field from sysfs cache interface.
- **Integration role:** Maintains fidelity of kernel cache attribute snapshot for conversion tests.
- **Risks:** Often overlooked field; parser may ignore it or handle as optional.
- **Study notes:** Confirm whether libvirt consumes this field or merely tolerates its presence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing mask for this cache.
- **Important symbol/config:** `12,36` indicates CPUs 12 and 36 share this cache instance.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Important for representing cache-sharing domains (likely SMT siblings for L1D).
- **Risks:** Divergence from `shared_cpu_map` would indicate fixture corruption.
- **Study notes:** Useful anchor when studying libvirt’s topology grouping logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs.
- **Important symbol/config:** `0010,00001000` (kernel-style comma-separated hex groups).
- **Dependencies:** Alternate representation of `shared_cpu_list`.
- **Integration role:** Tests parser support for bitmap parsing, not just list parsing.
- **Risks:** Endianness/bit-order interpretation bugs are common in CPU mask handling.
- **Study notes:** Cross-check decoded map equals CPUs `12,36` in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/size`
- **Purpose:** Declares cache capacity.
- **Important symbol/config:** `48K`.
- **Dependencies:** Should be coherent with sets/ways/line size.
- **Integration role:** Propagates into capability output where cache size is reported.
- **Risks:** Unit suffix parsing (`K`) can vary (KiB vs KB assumptions) if code is strict.
- **Study notes:** Here arithmetic consistency strongly suggests intended 48 KiB equivalent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/type`
- **Purpose:** Classifies cache function.
- **Important symbol/config:** `Data`.
- **Dependencies:** With `level=1`, identifies L1 data cache (not instruction/unified).
- **Integration role:** Affects how cache entries are labeled in generated capabilities XML.
- **Risks:** String matching can be case/enum sensitive.
- **Study notes:** Verify accepted values in parser (`Data`, `Instruction`, `Unified`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Important symbol/config:** Empty content.
- **Dependencies:** None visible in this snapshot.
- **Integration role:** Ensures test harness handles optional/empty sysfs files without failure.
- **Risks:** Parsers that assume non-empty text may mis-handle blank files.
- **Study notes:** Good negative-path fixture element; confirm graceful ignore behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index0/ways_of_associativity`
- **Purpose:** Captures associativity (number of ways).
- **Important symbol/config:** Value `12`.
- **Dependencies:** Geometry tie-in with sets and line size; matches `48K` result.
- **Integration role:** Contributes to realistic cache characterization in libvirt capability test inputs.
- **Risks:** Non-power-of-two associativity can expose assumptions in simplistic parsers.
- **Study notes:** This value is key for validating derived-size consistency checks if present.


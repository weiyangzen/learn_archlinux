# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/physical_line_partition

Source group: `group-030588-a5d6befec0e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for L3 cache line size in a synthetic sysfs tree used by libvirt capability tests.
- **Important symbol/config:** `64` bytes, a standard cache-line width.
- **Dependencies:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Helps libvirt test code reconstruct cache geometry for `cpu16/index3`.
- **Risks:** If inconsistent with other geometry fields, derived cache size/topology checks may fail.
- **Study notes:** Validate `line_size * sets * ways * partitions` against `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/id`
- **Purpose:** Cache identifier fixture for this cache index.
- **Important symbol/config:** `0`.
- **Dependencies:** Used alongside `level`/`type` to distinguish cache instances.
- **Integration role:** Gives deterministic identity in test parsing output.
- **Risks:** Ambiguous meaning across kernels/platforms; tests should rely on full tuple, not `id` alone.
- **Study notes:** Check whether libvirt treats `id` as optional, informational, or grouping key.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `3` (LLC/L3).
- **Dependencies:** Interacts with `type`, sharing data, and resctrl-related capability interpretation.
- **Integration role:** Drives XML capability representation of cache level.
- **Risks:** Mislabeling level would skew host cache topology exported by tests.
- **Study notes:** Confirm expected mapping from sysfs level to libvirt caps XML nodes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/number_of_sets`
- **Purpose:** Defines one axis of cache geometry.
- **Important symbol/config:** `32768` sets.
- **Dependencies:** Multiplies with line size, partitions, and associativity.
- **Integration role:** Supports consistency checks and size derivation in parser behavior.
- **Risks:** Large numeric parsing/overflow edge cases if code uses narrow integer types.
- **Study notes:** With other fields, this resolves to `30720K`, matching `size` fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/physical_line_partition`
- **Purpose:** Cache geometry parameter (partition factor).
- **Important symbol/config:** `1`.
- **Dependencies:** Participates in cache-size formula.
- **Integration role:** Keeps fixture aligned with kernel cache sysfs schema.
- **Risks:** Non-1 values are rarer; test coverage may miss parser bugs for exotic hardware.
- **Study notes:** Here it is neutral but still important for formula completeness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing list for this L3 cache.
- **Important symbol/config:** `0,2,4,...,46` (even CPUs only, 24 logical CPUs).
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Encodes cache-sharing domain used when building topology/capability output.
- **Risks:** List/map mismatch can hide parser bugs or create false negatives in tests.
- **Study notes:** Pattern suggests one thread per core or one SMT sibling set sharing this LLC slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important symbol/config:** `5555,55555555` (hex nibble pattern typically marking alternating CPUs).
- **Dependencies:** Must represent the same CPU set as `shared_cpu_list`.
- **Integration role:** Exercises code paths that parse cpumask strings, not just lists.
- **Risks:** Endianness/chunk-order interpretation differences are a common parser pitfall.
- **Study notes:** Cross-check conversion logic between map and list in test expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/size`
- **Purpose:** Published cache capacity for this index.
- **Important symbol/config:** `30720K` (30 MiB).
- **Dependencies:** Should match computed geometry from sets/line size/associativity/partition.
- **Integration role:** Directly feeds XML-reported cache size in test output.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can introduce subtle mismatches.
- **Study notes:** Geometry check: `32768 * 64 * 15 * 1 = 31,457,280 bytes = 30 MiB = 30720K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/type`
- **Purpose:** Declares cache usage type.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interpreted with `level` to classify LLC behavior.
- **Integration role:** Impacts capability descriptors (unified vs instruction/data split).
- **Risks:** Wrong type changes semantics of reported cache topology.
- **Study notes:** Unified L3 is expected on many x86 server CPUs and fits this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture tree.
- **Important symbol/config:** Empty content.
- **Dependencies:** Usually none for capability parsing.
- **Integration role:** Completes directory realism without affecting primary cache logic.
- **Risks:** If parser unexpectedly requires non-empty `uevent`, this fixture may mask behavior differences from real systems.
- **Study notes:** Empty file likely intentional to keep focus on cache/resctrl-relevant attributes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index3/ways_of_associativity`
- **Purpose:** Associativity parameter for cache geometry.
- **Important symbol/config:** `15` ways.
- **Dependencies:** Critical input to derived size and potentially replacement-policy assumptions.
- **Integration role:** Works with sets/line size to produce the declared 30 MiB cache.
- **Risks:** Non-power-of-two way count is less typical and can expose parser assumptions.
- **Study notes:** This value is internally consistent with the provided `size`; good fixture for robustness.


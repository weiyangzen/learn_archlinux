# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/physical_line_partition

Source group: `group-030699-ef6e86adbc39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/coherency_line_size`
- **Purpose:** Fixture for Linux sysfs cache attribute `coherency_line_size` for CPU30 `cache/index2`.
- **Important value/config:** `64` (bytes), the cache line size used for coherence/accounting.
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Helps libvirt test logic reconstruct cache geometry when generating capabilities XML.
- **Risks:** If inconsistent with other geometry files, tests may model impossible cache topology.
- **Study notes:** `64` is consistent with common x86 L2/L3 line size assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/id`
- **Purpose:** Fixture for cache instance identifier.
- **Important value/config:** `10` (cache ID).
- **Dependencies:** Related to shared cache membership (`shared_cpu_list` / `shared_cpu_map`).
- **Integration role:** Lets parser correlate which CPUs point to the same physical cache.
- **Risks:** Duplicate/incorrect IDs across fixture CPUs can break cache-sharing inference.
- **Study notes:** Treat as opaque identifier; semantic meaning comes from cross-CPU comparison.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/level`
- **Purpose:** Fixture for cache hierarchy level.
- **Important value/config:** `2` (L2 cache).
- **Dependencies:** Must align with cache `type`, `size`, and index naming in fixture tree.
- **Integration role:** Drives XML fields that label cache level for capabilities consumers.
- **Risks:** Wrong level causes topology misreporting (e.g., L2/L3 confusion).
- **Study notes:** `index2` directory name does not itself guarantee level; file content is authoritative.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/number_of_sets`
- **Purpose:** Fixture for cache geometry (`sets`).
- **Important value/config:** `2048` sets.
- **Dependencies:** Used with line size, associativity, and partition count.
- **Integration role:** Supports derived size validation in parser/test expectations.
- **Risks:** Incoherent values can reveal parser bugs or produce false-negative tests.
- **Study notes:** Combined geometry gives 2 MiB: `2048 * 64 * 16 * 1`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/physical_line_partition`
- **Purpose:** Fixture for physical line partition factor.
- **Important value/config:** `1`.
- **Dependencies:** Multiplier in cache capacity formula.
- **Integration role:** Preserves realistic sysfs completeness for cache math.
- **Risks:** Non-1 values are rare; parser assumptions might fail if only `1` is tested.
- **Study notes:** Here it is neutral in size computation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important value/config:** `6,30`.
- **Dependencies:** Should match bitmask in `shared_cpu_map`.
- **Integration role:** Validates parser handling of sibling threads/cores sharing one cache.
- **Risks:** Divergence from `shared_cpu_map` can expose ambiguous parser precedence.
- **Study notes:** Indicates this cache is shared by exactly CPUs 6 and 30 in fixture topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/shared_cpu_map`
- **Purpose:** Bitmap form of cache-sharing CPU set.
- **Important value/config:** `0000,40000040`.
- **Dependencies:** Must represent same set as `shared_cpu_list`.
- **Integration role:** Exercises parser support for kernel-style CPU masks.
- **Risks:** Endianness/chunk-order parsing bugs are common around mask decoding.
- **Study notes:** Intended to encode CPUs 6 and 30; cross-check against list prevents decode mistakes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/size`
- **Purpose:** Fixture for reported cache capacity.
- **Important value/config:** `2048K`.
- **Dependencies:** Should match derived geometry from sets/ways/line size/partition.
- **Integration role:** Direct input to emitted cache size in capabilities XML.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can cause off-by-1024 errors.
- **Study notes:** Numerically consistent with other geometry fields (2 MiB).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/type`
- **Purpose:** Fixture for cache type classification.
- **Important value/config:** `Unified`.
- **Dependencies:** Interacts with `level` and consumer expectations for instruction/data split.
- **Integration role:** Determines XML cache type labels consumed by scheduling/topology logic.
- **Risks:** Type normalization/case-sensitivity bugs may surface if parser is strict.
- **Study notes:** Unified at L2 is plausible; not an instruction-only/data-only cache.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/uevent`
- **Purpose:** Placeholder sysfs `uevent` file in fixture.
- **Important value/config:** Empty content.
- **Dependencies:** Usually optional for cache capability extraction.
- **Integration role:** Tests that parser ignores irrelevant/empty metadata files safely.
- **Risks:** Code that assumes non-empty file could fail or log noise.
- **Study notes:** Useful edge case for robust file-reading behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index2/ways_of_associativity`
- **Purpose:** Fixture for cache associativity.
- **Important value/config:** `16` ways.
- **Dependencies:** Core geometry input with sets and line size.
- **Integration role:** Affects reconstructed topology and sanity checks in vircaps conversion tests.
- **Risks:** If parser treats as string without numeric conversion, derived checks can silently skip.
- **Study notes:** Together with other fields confirms 2 MiB unified L2 shared by CPUs 6/30.


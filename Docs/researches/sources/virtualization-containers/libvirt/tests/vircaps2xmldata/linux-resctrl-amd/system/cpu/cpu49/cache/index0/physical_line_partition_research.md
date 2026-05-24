# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index0/physical_line_partition

Source group: `group-030362-73f4f918b176`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu49/cache/index0/coherency_line_size`
- **Purpose:** Captures L1 cache line size for logical CPU 49 from Linux sysfs cache metadata.
- **Important config/symbols:** Value `64` (bytes per cache line).
- **Dependencies:** Kernel-exported `/sys/devices/system/cpu/.../cache/index0/coherency_line_size`; consumed by libvirt `vircaps2xml` test fixture parsing.
- **Integration role:** Helps test expected cache geometry in generated host capabilities XML.
- **Risks:** If host/kernel reports different line size, fixture-based tests can fail despite correct parser behavior on other systems.
- **Study notes:** `64B` is typical for x86_64 L1D; aligns with other geometry fields in this fixture.

### FILE: `.../cpu49/cache/index0/id`
- **Purpose:** Provides kernel cache ID for this cache instance.
- **Important config/symbols:** Value `33`.
- **Dependencies:** Linux cacheinfo sysfs `id` support (kernel-dependent availability/semantics).
- **Integration role:** Allows test data to preserve cache object identity/grouping across CPUs.
- **Risks:** Cache ID numbering is platform/kernel specific; over-assuming stable numbering across environments is brittle.
- **Study notes:** Treat as opaque identifier, not ordinal rank.

### FILE: `.../cpu49/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config/symbols:** Value `1` (L1 cache).
- **Dependencies:** Kernel cache topology discovery.
- **Integration role:** Used by capability generation logic to label cache level correctly in XML.
- **Risks:** Misread level handling can misclassify cache nodes (L1/L2/L3) in output.
- **Study notes:** Combined with `type=Data` implies L1D entry.

### FILE: `.../cpu49/cache/index0/number_of_sets`
- **Purpose:** Records number of cache sets.
- **Important config/symbols:** Value `64`.
- **Dependencies:** Sysfs cache geometry export.
- **Integration role:** Participates in reconstructing cache capacity/shape for validation.
- **Risks:** Parsing as string-only without numeric validation could hide malformed fixture data.
- **Study notes:** With line size `64` and ways `8`, yields 32KiB when multiplied with partition.

### FILE: `.../cpu49/cache/index0/physical_line_partition`
- **Purpose:** Indicates physical line partitions per set.
- **Important config/symbols:** Value `1`.
- **Dependencies:** Linux cacheinfo field availability.
- **Integration role:** Part of full cache size derivation formula used by topology-aware tooling/tests.
- **Risks:** Often constant and ignored; dropping it can break correctness on uncommon architectures.
- **Study notes:** Here it is neutral (`1`), so size math is unaffected.

### FILE: `.../cpu49/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important config/symbols:** Value `17,49`.
- **Dependencies:** Kernel CPU topology and sibling mapping.
- **Integration role:** Verifies cache-sharing relationships captured by libvirt capabilities logic.
- **Risks:** CPU numbering/topology changes across kernels or SMT configs can invalidate fixture assumptions.
- **Study notes:** Suggests this L1D is shared by two threads (likely SMT siblings).

### FILE: `.../cpu49/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbols:** Value `00020000,00020000`.
- **Dependencies:** Kernel cpumap formatting conventions.
- **Integration role:** Machine-parsable companion to `shared_cpu_list` in topology parsing paths.
- **Risks:** Endianness/chunk-order parsing bugs are common when converting cpumaps.
- **Study notes:** Should correspond to the same CPU set as `17,49`; useful cross-check in tests.

### FILE: `.../cpu49/cache/index0/size`
- **Purpose:** Exposes cache capacity as kernel-formatted string.
- **Important config/symbols:** Value `32K`.
- **Dependencies:** Sysfs cache size formatting (`K` suffix).
- **Integration role:** Directly mapped/normalized into capabilities XML cache size fields.
- **Risks:** Unit parsing (K vs KiB assumptions) can cause subtle mismatches in expected XML.
- **Study notes:** Consistent with geometry: `64 sets * 8 ways * 64B * 1 = 32768B`.

### FILE: `.../cpu49/cache/index0/type`
- **Purpose:** States cache kind.
- **Important config/symbols:** Value `Data`.
- **Dependencies:** Kernel cache type classification (`Data`, `Instruction`, `Unified`).
- **Integration role:** Drives cache-type labeling in generated capabilities.
- **Risks:** Incorrect enum mapping can collapse distinct I-cache/D-cache entries.
- **Study notes:** For `level=1`, this is the L1D node.

### FILE: `.../cpu49/cache/index0/uevent`
- **Purpose:** Placeholder for device uevent metadata in sysfs snapshot.
- **Important config/symbols:** Empty content.
- **Dependencies:** Kernel may leave this empty for cacheinfo nodes.
- **Integration role:** Confirms parser/test behavior when optional sysfs files are present but blank.
- **Risks:** Code that assumes non-empty `key=value` lines may fail or over-log warnings.
- **Study notes:** Useful negative-case fixture input; should be handled as optional/no-op.

### FILE: `.../cpu49/cache/index0/ways_of_associativity`
- **Purpose:** Declares cache associativity.
- **Important config/symbols:** Value `8` (8-way associative).
- **Dependencies:** Kernel cacheinfo reporting.
- **Integration role:** Combined with sets/line size to validate cache geometry in XML generation tests.
- **Risks:** Some platforms report fully-associative sentinel values; parser must not hardcode finite-way assumptions.
- **Study notes:** Matches expected 32KiB L1D geometry in this fixture set.


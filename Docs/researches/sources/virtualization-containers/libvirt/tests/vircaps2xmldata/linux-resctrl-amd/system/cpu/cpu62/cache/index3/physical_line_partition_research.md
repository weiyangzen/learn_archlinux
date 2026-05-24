# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/physical_line_partition

Source group: `group-030470-85ccbb849d2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/coherency_line_size`
- **Purpose:** Captures sysfs cache line size for `cpu62` cache `index3`.
- **Important symbol/config:** `64` bytes line size.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` to validate cache geometry consistency.
- **Integration role:** Feeds libvirt test fixture data used by `vircaps2xml` capability parsing.
- **Risks:** If line size mismatches other geometry fields, tests may mask parser bugs or create false failures.
- **Study notes:** Typical modern x86 line size; useful as a baseline for cache math checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/id`
- **Purpose:** Stores kernel-exposed cache ID for this cache object.
- **Important symbol/config:** `10`.
- **Dependencies:** Related to cache grouping across CPUs; should align with `shared_cpu_list`/`shared_cpu_map`.
- **Integration role:** Helps test whether libvirt preserves/cache-identifies shared LLC instances.
- **Risks:** ID semantics are kernel-defined and not always stable across systems; fixture portability depends on snapshot fidelity.
- **Study notes:** Treat as opaque identifier, not an ordinal cache level marker.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/level`
- **Purpose:** Indicates cache hierarchy level.
- **Important symbol/config:** `3` (L3).
- **Dependencies:** Must be read with `type` (`Unified`) and size/associativity files for full characterization.
- **Integration role:** Drives XML capability representation of cache tiers.
- **Risks:** Wrong level value would distort topology and resource-control interpretation.
- **Study notes:** `index3` being level 3 is plausible but parser should trust file content, not index naming.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/number_of_sets`
- **Purpose:** Records cache set count.
- **Important symbol/config:** `16384` sets.
- **Dependencies:** Combined with line size and associativity to derive total capacity.
- **Integration role:** Enables geometry validation in capability extraction paths.
- **Risks:** Geometry inconsistencies can break strict validators or hide integer/units bugs.
- **Study notes:** With given peers, computes to 16 MiB (`16384 * 64 * 16` bytes), matching `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/physical_line_partition`
- **Purpose:** Captures physical line partitioning parameter.
- **Important symbol/config:** `1`.
- **Dependencies:** Interpreted with other cache geometry fields; often constant on x86.
- **Integration role:** Preserves full sysfs cache metadata in fixture.
- **Risks:** Low-visibility field; parser regressions may go unnoticed without explicit assertions.
- **Study notes:** Value `1` implies no additional partitioning multiplier in capacity math.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important symbol/config:** `28-31,60-63` (8 logical CPUs).
- **Dependencies:** Should correspond to `shared_cpu_map` bitmask.
- **Integration role:** Critical for testing cache-sharing topology emitted by libvirt.
- **Risks:** List/map divergence can expose parser normalization bugs; topology errors affect NUMA/scheduling decisions upstream.
- **Study notes:** Indicates this L3 is shared by a specific CPU cluster, not globally.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important symbol/config:** `f0000000,f0000000`.
- **Dependencies:** Machine-readable counterpart of `shared_cpu_list`.
- **Integration role:** Exercises parser handling of multi-word CPU masks.
- **Risks:** Endianness/word-order interpretation bugs are common with mask parsing.
- **Study notes:** Mask shape matches CPUs 28-31 and 60-63 across two 32-bit segments.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/size`
- **Purpose:** Exposes total cache capacity string from sysfs.
- **Important symbol/config:** `16384K` (16 MiB).
- **Dependencies:** Should be consistent with sets, line size, and ways.
- **Integration role:** Direct input to capability XML cache size fields.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can cause off-by-1024 or display mismatches.
- **Study notes:** Cross-check confirms internal consistency with geometry files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/type`
- **Purpose:** Declares cache functional type.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interacts with `level` to classify L3 behavior in exported capabilities.
- **Integration role:** Ensures libvirt test covers unified-cache representation.
- **Risks:** Misclassification (Instruction/Data/Unified) would alter guest tuning expectations.
- **Study notes:** Unified is expected for many L3 designs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs snapshot.
- **Important symbol/config:** Empty content.
- **Dependencies:** Mainly file-presence dependency for faithful sysfs tree emulation.
- **Integration role:** Tests that parsers tolerate empty optional metadata files.
- **Risks:** Code that assumes non-empty `uevent` may fail on realistic snapshots.
- **Study notes:** Emptiness here is itself useful test coverage.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index3/ways_of_associativity`
- **Purpose:** Stores associativity (ways) of the cache.
- **Important symbol/config:** `16` ways.
- **Dependencies:** Core term in cache-size derivation with sets and line size.
- **Integration role:** Validates that capability extraction captures LLC associativity correctly.
- **Risks:** Wrong associativity can silently skew inferred cache geometry and tuning logic.
- **Study notes:** With peer fields, forms a coherent 16 MiB L3 profile for this shared CPU group.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/physical_line_partition

Source group: `group-030103-21ab12c2abfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/coherency_line_size`
- **Purpose:** Captures L1 cache line size for CPU15 in the sysfs fixture.
- **Important config/symbols:** `64` bytes line size.
- **Dependencies:** Parsed with other cache geometry fields (`number_of_sets`, `ways_of_associativity`, `size`).
- **Integration role:** Helps `vircaps2xml` test validate cache topology serialization.
- **Risks:** Unit assumptions (bytes) must stay consistent across parsers.
- **Study notes:** Cross-check geometry math against reported `size` (`32K`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/id`
- **Purpose:** Provides kernel cache ID for this cache instance.
- **Important config/symbols:** `11`.
- **Dependencies:** Consumer logic may use ID for dedup/grouping shared caches.
- **Integration role:** Distinguishes this cache object from other cache indices/levels.
- **Risks:** ID meaning is kernel-defined; tests should avoid overfitting semantic meaning beyond identity.
- **Study notes:** Compare with sibling CPU cache IDs in same fixture to confirm sharing model.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config/symbols:** `1` (L1).
- **Dependencies:** Interpreted alongside `type` (`Data`) to classify as L1D.
- **Integration role:** Drives capability output hierarchy in generated XML.
- **Risks:** Misread level can misplace cache in topology.
- **Study notes:** Validate level/type pairing across `index*` entries.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/number_of_sets`
- **Purpose:** Stores number of cache sets.
- **Important config/symbols:** `64`.
- **Dependencies:** Used with line size, associativity, partition to derive total size.
- **Integration role:** Supports correctness checks for cache geometry in tests.
- **Risks:** Parser must treat as integer and not string with suffixes.
- **Study notes:** Formula check: `64 sets * 8 ways * 64B * 1 = 32KiB`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/physical_line_partition`
- **Purpose:** Indicates physical line partition factor.
- **Important config/symbols:** `1`.
- **Dependencies:** Multiplier in cache size computation.
- **Integration role:** Completes geometry fields expected from Linux sysfs cache interface.
- **Risks:** Often constant; easy for code to ignore, but needed for generic correctness.
- **Study notes:** Keep included even when value is `1` to avoid hidden assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important config/symbols:** `15,47`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Encodes cache sharing (likely SMT pair) for topology/capability export.
- **Risks:** List parsing edge cases (ranges, commas) in generic parser.
- **Study notes:** Verify bidirectional consistency: CPU15 entry should match CPU47 counterpart.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbols:** `00008000,00008000`.
- **Dependencies:** Kernel cpumap formatting/parser behavior; should match `shared_cpu_list`.
- **Integration role:** Low-level representation used by some tooling to reconstruct sharing.
- **Risks:** Endianness/chunk-order interpretation bugs can misidentify peers.
- **Study notes:** Confirm map resolves to CPUs 15 and 47 as listed.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/size`
- **Purpose:** Kernel-reported cache capacity string.
- **Important config/symbols:** `32K`.
- **Dependencies:** Unit parsing (`K`) and consistency with computed geometry.
- **Integration role:** User-facing cache size value likely propagated into capability XML.
- **Risks:** Suffix parsing bugs (`K` vs KiB interpretation).
- **Study notes:** Keep both computed and reported size checks to catch fixture/parser regressions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/type`
- **Purpose:** Cache functional type.
- **Important config/symbols:** `Data`.
- **Dependencies:** Combined with `level` to classify cache as L1 data cache.
- **Integration role:** Determines XML attributes/labels for cache type.
- **Risks:** Case-sensitive parsing or enum mismatch (`Data`/`Instruction`/`Unified`).
- **Study notes:** Ensure parser keeps kernel string mapping stable.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/uevent`
- **Purpose:** Placeholder for sysfs uevent payload.
- **Important config/symbols:** Empty content.
- **Dependencies:** Reader must tolerate empty files.
- **Integration role:** Confirms test fixture includes full sysfs shape even when optional data absent.
- **Risks:** Code that assumes non-empty text may fail.
- **Study notes:** Add/keep tests for empty-string handling in file ingestion path.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/cache/index0/ways_of_associativity`
- **Purpose:** Associativity of the cache.
- **Important config/symbols:** `8` ways.
- **Dependencies:** Used with sets, line size, partition to derive total capacity.
- **Integration role:** Core cache geometry input for topology correctness.
- **Risks:** Special values used by some kernels/architectures (not present here) can complicate generic parsing.
- **Study notes:** Current values are internally consistent with `32K` L1D profile.


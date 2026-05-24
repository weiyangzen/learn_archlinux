# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/physical_line_partition

Source group: `group-030223-0300699e640c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/coherency_line_size`
- **Purpose:** Encodes L1 cache line size for `cpu30` cache `index1`.
- **Important symbol/config:** `64` bytes per line.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- **Integration role:** Input fixture for libvirt capability parsing (`vircaps2xml`) from sysfs-like data.
- **Risks:** Unit ambiguity if parser assumes bits/words; must be bytes.
- **Study notes:** With other fields, this supports a 32 KiB L1I model.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/id`
- **Purpose:** Cache identifier for this cache instance.
- **Important symbol/config:** `42`.
- **Dependencies:** Usually consumed as opaque ID; may correlate with sibling CPUs sharing this cache.
- **Integration role:** Helps parser keep cache objects distinct/reusable across topology.
- **Risks:** Over-interpreting `id` semantics can cause unstable tests across kernels/platforms.
- **Study notes:** Treat as metadata, not performance-defining geometry.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `1` (L1).
- **Dependencies:** Must align with `type=Instruction` and expected L1I sizing.
- **Integration role:** Drives XML hierarchy emission and cache classification.
- **Risks:** Misread as zero-based level would break topology rendering.
- **Study notes:** Confirms this entry is per-core front-end cache, not LLC data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/number_of_sets`
- **Purpose:** Provides set count in this cache.
- **Important symbol/config:** `64` sets.
- **Dependencies:** Combines with line size and associativity to validate `size`.
- **Integration role:** Used for detailed cache parameter reporting in capabilities.
- **Risks:** Parser might treat as string without numeric validation.
- **Study notes:** `64 sets * 8 ways * 64B = 32768B`, matching `32K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/physical_line_partition`
- **Purpose:** Number of physical partitions per line.
- **Important symbol/config:** `1`.
- **Dependencies:** Part of total-size math in Linux cache schema.
- **Integration role:** Completes cache geometry fields expected by capability converters.
- **Risks:** Ignoring this can break exotic CPUs where value >1.
- **Study notes:** Here it is neutral (no partition multiplier effect).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing mask/list for this cache.
- **Important symbol/config:** `30,62`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Indicates this L1I is shared by SMT siblings (logical CPUs 30 and 62).
- **Risks:** List parsing edge cases (ranges vs commas) can mis-map sharing groups.
- **Study notes:** Strong hint this topology has 2 threads per core.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `40000000,40000000`.
- **Dependencies:** Must match `shared_cpu_list`; parser may prefer one representation.
- **Integration role:** Low-level affinity representation for cache-sharing topology.
- **Risks:** Endianness/word-order interpretation bugs are common in cpumap parsing.
- **Study notes:** Encodes the same 2-CPU sharing relationship as the list field.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/size`
- **Purpose:** Total cache capacity string.
- **Important symbol/config:** `32K`.
- **Dependencies:** Should equal `line_size * sets * ways * partitions`.
- **Integration role:** User-visible cache size in generated capabilities XML.
- **Risks:** `K` parsing (decimal vs KiB) can introduce subtle mismatches.
- **Study notes:** Geometry checks out exactly as 32 KiB.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/type`
- **Purpose:** Cache function/type declaration.
- **Important symbol/config:** `Instruction`.
- **Dependencies:** Interacts with `level=1`; distinguishes L1I from L1D.
- **Integration role:** Affects XML cache type labeling and scheduler/placement metadata.
- **Risks:** Case-sensitive string handling may break if parser expects normalized enums.
- **Study notes:** Confirms `index1` here is instruction-side cache.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/uevent`
- **Purpose:** Placeholder for uevent metadata in sysfs cache directory.
- **Important symbol/config:** Empty content.
- **Dependencies:** Usually optional; parser should tolerate blank/missing data.
- **Integration role:** Presence mirrors real sysfs layout for fixture fidelity.
- **Risks:** Non-robust readers may fail on empty file content.
- **Study notes:** Good negative-case signal for parser resilience.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index1/ways_of_associativity`
- **Purpose:** Cache associativity value.
- **Important symbol/config:** `8` ways.
- **Dependencies:** Works with sets/line size/partition to derive total size.
- **Integration role:** Completes cache geometry emitted by libvirt capability conversion.
- **Risks:** Some systems use special values (e.g., fully associative markers); parser should handle non-standard cases.
- **Study notes:** Standard 8-way L1I configuration; consistent with reported `32K`.


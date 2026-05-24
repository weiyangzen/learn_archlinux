# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index2/physical_line_partition

Source group: `group-030126-202b47e6d293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.../cpu18/cache/index2/coherency_line_size`
- **Purpose:** Captures sysfs cache line size for CPU18’s `index2` cache in this libvirt test fixture.
- **Important value:** `64` bytes (cache-line granularity).
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Feeds `vircaps2xml` capability modeling of cache geometry for AMD resctrl test data.
- **Risks / study notes:** Unit is implicit (bytes). Parser must not assume suffixes here.

### `.../cpu18/cache/index2/id`
- **Purpose:** Records kernel cache ID for this cache instance.
- **Important value:** `34`.
- **Dependencies:** Meaningful only with per-CPU/per-index topology files (`shared_cpu_list/map`, `level`, `type`).
- **Integration role:** Helps distinguish cache objects that may be shared across logical CPUs.
- **Risks / study notes:** ID is platform/kernel-specific and not globally stable across machines.

### `.../cpu18/cache/index2/level`
- **Purpose:** Defines cache hierarchy level.
- **Important value:** `2` (L2).
- **Dependencies:** Correlates with `size`, `type`, and sharing metadata.
- **Integration role:** Ensures generated capabilities reflect correct cache tier.
- **Risks / study notes:** Tests relying on fixed level semantics can break if fixture updated from different hardware layout.

### `.../cpu18/cache/index2/number_of_sets`
- **Purpose:** Stores cache set count.
- **Important value:** `2048`.
- **Dependencies:** Combines with `coherency_line_size` and `ways_of_associativity` to derive capacity.
- **Integration role:** Part of detailed cache geometry consumed by conversion/parsing logic.
- **Risks / study notes:** Numeric-only parsing expected; overflow/typing bugs possible if treated as small int in weak code paths.

### `.../cpu18/cache/index2/physical_line_partition`
- **Purpose:** Captures physical line partition factor from sysfs.
- **Important value:** `1`.
- **Dependencies:** Used in full cache-size derivation formula.
- **Integration role:** Completes cache geometry fidelity in test snapshot.
- **Risks / study notes:** Often `1`; code may accidentally hardcode and miss non-1 systems.

### `.../cpu18/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `18,50`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Represents cache-sharing topology for capability generation.
- **Risks / study notes:** List parsing must handle ranges/commas generally; here it is a simple pair.

### `.../cpu18/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `00040000,00040000`.
- **Dependencies:** Cross-check with `shared_cpu_list` and system CPU numbering conventions.
- **Integration role:** Alternative topology encoding used by some parsers/tools.
- **Risks / study notes:** Endianness/chunk-order interpretation is easy to mishandle.

### `.../cpu18/cache/index2/size`
- **Purpose:** Declares cache capacity string.
- **Important value:** `1024K` (1 MiB).
- **Dependencies:** Should be consistent with geometry: `2048 sets * 64 B * 8 ways * 1 = 1,048,576 B`.
- **Integration role:** Direct capacity field used in generated capability output.
- **Risks / study notes:** Includes suffix (`K`), so parser must support unitized strings.

### `.../cpu18/cache/index2/type`
- **Purpose:** Indicates cache type classification.
- **Important value:** `Unified`.
- **Dependencies:** Interacts with level/type logic in capability representation.
- **Integration role:** Drives XML/type labeling for cache in libvirt test expectations.
- **Risks / study notes:** Type enum handling should tolerate known kernel strings (`Data`, `Instruction`, `Unified`).

### `.../cpu18/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs snapshot.
- **Important value:** empty content.
- **Dependencies:** Typically optional for cache modeling.
- **Integration role:** Presence mirrors real sysfs tree shape for fixture completeness.
- **Risks / study notes:** Parsers must handle empty files without failure.

### `.../cpu18/cache/index2/ways_of_associativity`
- **Purpose:** Stores associativity (ways) of this cache.
- **Important value:** `8`.
- **Dependencies:** Works with sets/line size/partition to define full geometry.
- **Integration role:** Required for accurate cache characteristic export in tests.
- **Risks / study notes:** Some systems expose special values (e.g., fully associative markers); parser should not overfit to small integers only.


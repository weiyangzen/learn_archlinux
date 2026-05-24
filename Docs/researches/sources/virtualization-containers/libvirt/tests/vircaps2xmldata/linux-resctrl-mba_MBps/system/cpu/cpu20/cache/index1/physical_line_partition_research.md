# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index1/physical_line_partition

Source group: `group-030621-077294b886f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.../cache/index1/coherency_line_size`
- **Purpose:** Captures cache line size for CPU20 cache `index1` in this libvirt sysfs fixture.
- **Key config/symbol:** `64` (bytes per cache line).
- **Dependencies/integration:** Combined with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry during `vircaps2xml` capability parsing.
- **Risks/study notes:** Unit confusion (bytes vs bits) would break derived size checks.

### `.../cache/index1/id`
- **Purpose:** Cache identifier from sysfs for this cache instance.
- **Key config/symbol:** `5`.
- **Dependencies/integration:** Used to correlate caches that are logically the same/shared across CPUs in topology reconstruction.
- **Risks/study notes:** Treat as topology metadata, not a performance value; semantics can be kernel/arch-specific.

### `.../cache/index1/level`
- **Purpose:** Indicates cache hierarchy level.
- **Key config/symbol:** `1` (L1 cache).
- **Dependencies/integration:** Drives capability XML fields for cache level and expected sharing behavior.
- **Risks/study notes:** Mislabeling level would corrupt reported CPU cache hierarchy.

### `.../cache/index1/number_of_sets`
- **Purpose:** Stores cache set count for this cache.
- **Key config/symbol:** `64`.
- **Dependencies/integration:** Used with line size and associativity to cross-check total cache size.
- **Risks/study notes:** Geometry inconsistency is a strong fixture-quality signal.

### `.../cache/index1/physical_line_partition`
- **Purpose:** Number of physical partitions per cache line.
- **Key config/symbol:** `1`.
- **Dependencies/integration:** Factor in cache-size derivation (`sets * ways * line_size * partition`).
- **Risks/study notes:** Non-1 values may appear on other systems; parser should not hardcode `1`.

### `.../cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Key config/symbol:** `20,44`.
- **Dependencies/integration:** Helps libvirt model cache sharing (likely SMT sibling sharing for L1I on this fixture).
- **Risks/study notes:** Parser must handle ranges/lists (`0-3,8`) in general, not only comma-pairs.

### `.../cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key config/symbol:** `1000,00100000`.
- **Dependencies/integration:** Machine-parsable counterpart to `shared_cpu_list`; useful for robust topology checks.
- **Risks/study notes:** Bit ordering/chunk ordering is easy to misinterpret; verify against `shared_cpu_list` during analysis.

### `.../cache/index1/size`
- **Purpose:** Total cache capacity string.
- **Key config/symbol:** `32K`.
- **Dependencies/integration:** Should match derived geometry (64 sets × 8 ways × 64B × 1 = 32 KiB).
- **Risks/study notes:** String includes unit suffix; parser must normalize (`K`, `M`, possibly KiB/KB variants).

### `.../cache/index1/type`
- **Purpose:** Cache type classification.
- **Key config/symbol:** `Instruction` (L1I).
- **Dependencies/integration:** Distinguishes instruction/data/unified caches in capability output.
- **Risks/study notes:** Type mismatch would misrepresent CPU execution/memory characteristics to higher layers.

### `.../cache/index1/uevent`
- **Purpose:** Sysfs uevent hook file presence in fixture.
- **Key config/symbol:** empty content.
- **Dependencies/integration:** Included for filesystem fidelity; typically not central to cache-capability parsing.
- **Risks/study notes:** Empty file should be tolerated; consumers should not assume meaningful payload.

### `.../cache/index1/ways_of_associativity`
- **Purpose:** Cache associativity (ways).
- **Key config/symbol:** `8`.
- **Dependencies/integration:** Core geometry input for size validation and cache characterization.
- **Risks/study notes:** Some systems may report fully-associative/non-numeric patterns elsewhere; parser robustness matters.


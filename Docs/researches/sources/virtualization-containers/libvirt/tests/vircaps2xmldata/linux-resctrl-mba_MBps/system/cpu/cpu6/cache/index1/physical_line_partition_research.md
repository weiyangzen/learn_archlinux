# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index1/physical_line_partition

Source group: `group-030838-450bdb89fbb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`  
- **Purpose:** Captures the cache line size for `cpu6/cache/index1` in the libvirt `vircaps2xml` test fixture.  
- **Key value:** `64` (bytes implied by Linux sysfs convention).  
- **Dependencies/Integration:** Consumed with other `cache/index1/*` files to reconstruct cache topology in capability parsing tests.  
- **Risks:** Unit assumptions (bytes) are implicit; parser/test code must not reinterpret as KB.  
- **Study notes:** Line size is foundational for validating derived cache geometry.

### `id`  
- **Purpose:** Provides kernel-exported cache ID for this cache instance.  
- **Key value:** `10`.  
- **Dependencies/Integration:** Used for stable identity/correlation across sibling CPUs/caches during topology parsing.  
- **Risks:** ID semantics are kernel/platform-specific; tests should treat as opaque identifier, not ordinal meaning.  
- **Study notes:** Useful when checking de-duplication of shared caches.

### `level`  
- **Purpose:** Indicates cache hierarchy level.  
- **Key value:** `1` (L1).  
- **Dependencies/Integration:** Combined with `type` to classify this as an L1 instruction cache in generated capabilities XML.  
- **Risks:** Incorrect level parsing would mislabel topology and break feature expectations.  
- **Study notes:** `index1` here maps to L1I in this fixture.

### `number_of_sets`  
- **Purpose:** Exposes cache set count.  
- **Key value:** `64`.  
- **Dependencies/Integration:** Together with line size, associativity, and partition supports consistency checks of cache size.  
- **Risks:** Numeric parsing errors can silently skew computed geometry.  
- **Study notes:** Cross-check formula: sets × ways × line_size × partitions.

### `physical_line_partition`  
- **Purpose:** Reports physical line partitions per set.  
- **Key value:** `1`.  
- **Dependencies/Integration:** Part of cache geometry tuple used by topology consumers/tests.  
- **Risks:** Often constant on common x86; code may accidentally hardcode and fail on unusual hardware.  
- **Study notes:** Here it keeps geometry simple (no partition multiplier effect).

### `shared_cpu_list`  
- **Purpose:** Human-readable CPU list sharing this cache.  
- **Key value:** `6,30`.  
- **Dependencies/Integration:** Correlates thread siblings sharing L1I, relevant for capability reporting and NUMA/topology reasoning.  
- **Risks:** Parser must handle list/range formats generally, not only comma pairs.  
- **Study notes:** Suggests SMT sibling pairing for this core’s instruction cache.

### `shared_cpu_map`  
- **Purpose:** Bitmap form of CPUs sharing this cache.  
- **Key value:** `0000,40000040`.  
- **Dependencies/Integration:** Alternative to `shared_cpu_list`; useful for bitmask-based parser paths.  
- **Risks:** Endianness/chunk-order assumptions can cause wrong CPU mapping if decoded incorrectly.  
- **Study notes:** Should map consistently to CPUs `6` and `30`.

### `size`  
- **Purpose:** Declares cache capacity string.  
- **Key value:** `32K`.  
- **Dependencies/Integration:** Emitted into capabilities representation; also validates geometry coherence with sets/ways/line size.  
- **Risks:** Suffix parsing (`K`) must be robust and case-aware.  
- **Study notes:** 32 KiB aligns with typical L1I sizing.

### `type`  
- **Purpose:** Specifies cache function type.  
- **Key value:** `Instruction`.  
- **Dependencies/Integration:** With `level=1`, identifies L1 instruction cache for XML capability generation.  
- **Risks:** String matching should tolerate exact sysfs vocabulary; avoid fragile custom aliases.  
- **Study notes:** Distinguishes from data/unified caches in adjacent indexes.

### `uevent`  
- **Purpose:** Placeholder for uevent metadata in sysfs cache entry.  
- **Key value:** empty file.  
- **Dependencies/Integration:** Presence matters for fixture fidelity; content is not used here.  
- **Risks:** Code that assumes non-empty uevent payload may fail on realistic empty cases.  
- **Study notes:** Good edge-case input for defensive parsing.

### `ways_of_associativity`  
- **Purpose:** Reports cache associativity (ways).  
- **Key value:** `8`.  
- **Dependencies/Integration:** Part of cache geometry used in topology validation and potential size sanity checks.  
- **Risks:** Must parse as integer; treating “fully associative” textual variants elsewhere may require separate handling.  
- **Study notes:** Geometry check matches `32K`: `64 sets * 8 ways * 64B * 1 = 32768B`.


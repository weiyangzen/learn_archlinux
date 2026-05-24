# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/physical_line_partition

Source group: `group-030809-52b4fd6de389`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/coherency_line_size`
- **Purpose:** Sysfs cache descriptor field for CPU45 cache `index0`; defines cache line size used for coherence/accounting.
- **Important value:** `64` bytes (typical x86 line size).
- **Dependencies / integration:** Read with sibling cache fields by libvirt test input parsing (`vircaps2xml` fixture emulating `/sys/devices/system/cpu/...`).
- **Risks:** If mismatched with architecture expectations, capability XML generation or comparisons can fail.
- **Study note:** Consistency check with other geometry fields is important for fixture realism.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/id`
- **Purpose:** Cache instance identifier in sysfs for this cache object.
- **Important value:** `69`.
- **Dependencies / integration:** Used as metadata when enumerating caches; mostly stable identifier within this captured environment.
- **Risks:** IDs may vary across kernels/hardware; tests should avoid overfitting to semantic meaning of the numeric ID.
- **Study note:** Treat as opaque label, not topology logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/level`
- **Purpose:** Cache hierarchy level.
- **Important value:** `1` (L1).
- **Dependencies / integration:** Combined with `type` to classify cache (here L1 Data).
- **Risks:** Wrong level distorts topology/capabilities in generated XML.
- **Study note:** Cross-validate with `size`, `ways_of_associativity`, and sharing scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/number_of_sets`
- **Purpose:** Cache geometry parameter.
- **Important value:** `64` sets.
- **Dependencies / integration:** Used with line size and associativity to derive total capacity.
- **Risks:** Inconsistent geometry can create impossible cache definitions.
- **Study note:** `64 sets * 64B line * 12 ways = 49152B` matches `48K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/physical_line_partition`
- **Purpose:** Number of physical cache lines per partition (sysfs field).
- **Important value:** `1`.
- **Dependencies / integration:** Part of kernel cacheinfo export; usually low-impact for higher-level libvirt reporting.
- **Risks:** Rarely interpreted incorrectly due to limited downstream use/awareness.
- **Study note:** Keep as captured raw value; avoid over-interpreting semantics in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `21,45`.
- **Dependencies / integration:** Topology/sharing inference for cache grouping in capability conversion.
- **Risks:** If list and map diverge, parser/test behavior may become ambiguous.
- **Study note:** Suggests this L1D is shared by two logical CPUs (likely SMT siblings).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `2000,00200000`.
- **Dependencies / integration:** Machine-parseable counterpart to `shared_cpu_list`.
- **Risks:** Endianness/chunk-width handling bugs can mis-map CPU sharing.
- **Study note:** Should correspond to CPUs `21` and `45`; verify parser normalization rules.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/size`
- **Purpose:** Reported cache capacity.
- **Important value:** `48K`.
- **Dependencies / integration:** Exposed in generated capabilities; sanity-linked to geometry fields.
- **Risks:** Unit parsing issues (`K` handling) can cause incorrect byte conversion.
- **Study note:** Matches computed geometry exactly, reinforcing fixture internal consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/type`
- **Purpose:** Cache type classification.
- **Important value:** `Data`.
- **Dependencies / integration:** With `level=1`, identifies this as L1D; separates from instruction/unified caches.
- **Risks:** Misclassification affects topology modeling and any cache-feature logic.
- **Study note:** Expect sibling `index` entries for Instruction/Unified caches in same CPU tree.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/uevent`
- **Purpose:** Kernel uevent metadata file for this sysfs node.
- **Important value:** empty.
- **Dependencies / integration:** Usually not required for cache capability parsing in tests.
- **Risks:** Parsers assuming non-empty content may fail on realistic empty fixtures.
- **Study note:** Empty file is a useful edge case for robust file-reading logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/cache/index0/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important value:** `12` ways.
- **Dependencies / integration:** Core geometry input with sets/line size; may appear in capability descriptions.
- **Risks:** Incorrect associativity can invalidate derived size or misrepresent hardware.
- **Study note:** Non-power-of-two associativity is valid; parsers should not assume powers of two.


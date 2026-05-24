# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/physical_line_partition

Source group: `group-030763-d2c049e1a031`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/coherency_line_size`
- **Purpose:** Captures L3 cache line size from sysfs fixture (`64` bytes).
- **Important symbol/config:** `coherency_line_size=64`.
- **Dependencies:** Linux `sysfs` cache topology (`/sys/devices/system/cpu/.../cache/index3`).
- **Integration role:** Input for libvirt capability parsing tests; helps validate cache geometry emitted to XML.
- **Risks:** Unit ambiguity if parser assumes bits or KB instead of bytes.
- **Study notes:** Consistent with typical x86 cache-line size; combine with sets/ways for sanity checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/id`
- **Purpose:** Identifies cache instance ID (`1`) for this CPU/cache index.
- **Important symbol/config:** `id=1`.
- **Dependencies:** Kernel cache ID exposure in sysfs.
- **Integration role:** Lets tests verify stable cache identity mapping across CPUs sharing the same LLC.
- **Risks:** ID stability is platform/kernel dependent; tests must treat it as fixture data, not universal truth.
- **Study notes:** Cross-check with `shared_cpu_list` to confirm many CPUs map to same cache ID.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/level`
- **Purpose:** Specifies cache hierarchy level (`3`).
- **Important symbol/config:** `level=3` (LLC on most x86 systems).
- **Dependencies:** Sysfs cache descriptors from kernel CPU topology.
- **Integration role:** Ensures libvirt recognizes this cache as L3 when generating capabilities XML.
- **Risks:** Misclassification (L2 vs L3) would break resctrl/capability interpretations.
- **Study notes:** `index3` directory name is not the cache level; this file is authoritative for level.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/number_of_sets`
- **Purpose:** Provides set count (`32768`) for cache geometry.
- **Important symbol/config:** `number_of_sets=32768`.
- **Dependencies:** Sysfs cache geometry reporting.
- **Integration role:** Used with line size, associativity, and partition to validate derived cache size in tests.
- **Risks:** Parser integer-size/overflow errors on large values.
- **Study notes:** `64 * 32768 * 1 * 15 = 30 MiB`, matching `size=30720K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/physical_line_partition`
- **Purpose:** Reports physical line partition factor (`1`).
- **Important symbol/config:** `physical_line_partition=1`.
- **Dependencies:** Kernel cache sysfs attributes.
- **Integration role:** Part of cache-size derivation and hardware characterization in capability conversion tests.
- **Risks:** Often overlooked field; ignoring it can produce wrong size on platforms where value >1.
- **Study notes:** Here it is neutral (`1`), simplifying geometry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbol/config:** `1,3,5,...,47` (odd logical CPUs up to 47).
- **Dependencies:** Kernel CPU sibling/topology reporting.
- **Integration role:** Verifies LLC sharing domain used by libvirt when modeling host cache relationships.
- **Risks:** Parser bugs around comma/range formats; this fixture uses explicit list form.
- **Study notes:** Pattern suggests one NUMA/socket/thread subset; compare with `shared_cpu_map` for bitmask consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `aaaa,aaaaaaaa` (hex cpumask segments).
- **Dependencies:** Linux cpumask formatting in sysfs.
- **Integration role:** Alternative machine-readable representation that parsers may consume/normalize.
- **Risks:** Endianness/segment-order mistakes when decoding cpumasks.
- **Study notes:** Should correspond to odd-CPU pattern in `shared_cpu_list`; useful for parser cross-validation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/size`
- **Purpose:** Declares total cache size as `30720K`.
- **Important symbol/config:** `size=30720K` (30 MiB).
- **Dependencies:** Kernel-reported formatted size string.
- **Integration role:** Direct assertion target for capability XML output and/or derived-size checks.
- **Risks:** `K` suffix parsing differences (KiB vs KB assumptions).
- **Study notes:** Numerically aligns with geometry fields, indicating internally consistent fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/type`
- **Purpose:** Indicates cache type (`Unified`).
- **Important symbol/config:** `type=Unified`.
- **Dependencies:** Sysfs cache metadata.
- **Integration role:** Drives how libvirt classifies cache (not split data/instruction at this level).
- **Risks:** String-matching fragility if parser expects exact case/spelling.
- **Study notes:** Typical for L3; useful contrast with L1I/L1D fixtures in other indices.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/uevent`
- **Purpose:** Placeholder for uevent data; empty in this fixture.
- **Important symbol/config:** empty content.
- **Dependencies:** Sysfs file presence semantics.
- **Integration role:** Confirms parser/test path tolerates empty optional files.
- **Risks:** Code that assumes non-empty content may fail unexpectedly.
- **Study notes:** Treat as optional metadata, not required for cache capability derivation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index3/ways_of_associativity`
- **Purpose:** Captures associativity (`15` ways).
- **Important symbol/config:** `ways_of_associativity=15`.
- **Dependencies:** Kernel cache geometry export.
- **Integration role:** Key operand in geometry-to-size consistency checks and capability reporting.
- **Risks:** Non-power-of-two way counts can expose parser assumptions.
- **Study notes:** Together with sets/line-size/partition, exactly reconstructs `30720K` cache size.


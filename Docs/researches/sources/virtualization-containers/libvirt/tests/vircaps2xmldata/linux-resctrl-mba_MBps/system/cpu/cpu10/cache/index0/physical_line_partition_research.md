# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index0/physical_line_partition

Source group: `group-030543-5a8922c7aa5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index0/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache line size (`coherency_line_size`) for CPU10 cache index0.
- **Key config/symbol:** `64` (bytes).
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `size` by cache/topology parsers.
- **Integration role:** Helps libvirt test logic reconstruct cache geometry and emit consistent capabilities XML.
- **Risks:** Parser bugs if line size is assumed in non-byte units or hardcoded.
- **Study note:** `64` is standard L1/L2 line size on many x86 systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index0/id`
- **Purpose:** Cache ID fixture for identifying this cache instance.
- **Key config/symbol:** `8`.
- **Dependencies:** Used with `shared_cpu_list/shared_cpu_map` to correlate which CPUs share the same cache.
- **Integration role:** Supports deterministic cache grouping in capability generation.
- **Risks:** Treating ID as globally unique across all levels/types may be incorrect in some platforms.
- **Study note:** Cache IDs are kernel-exposed identifiers, not necessarily contiguous or human-meaningful.

### FILE: `.../level`
- **Purpose:** Cache hierarchy level.
- **Key config/symbol:** `1` (L1).
- **Dependencies:** Interpreted together with `type=Data` to classify as L1D.
- **Integration role:** Drives how libvirt reports per-level cache information.
- **Risks:** Incorrect assumptions that level 1 is always private (sharing shows otherwise with SMT sibling).
- **Study note:** L1D sharing between SMT threads is reflected by `shared_cpu_list`.

### FILE: `.../number_of_sets`
- **Purpose:** Cache indexing geometry.
- **Key config/symbol:** `64` sets.
- **Dependencies:** Combined with line size, associativity, and partition to validate/cache size math.
- **Integration role:** Used for accurate cache descriptor construction in tests.
- **Risks:** Numeric parsing errors can silently break derived-size checks.
- **Study note:** With other fields, computes 48 KiB exactly.

### FILE: `.../physical_line_partition`
- **Purpose:** Sysfs cache partitioning factor in size formula.
- **Key config/symbol:** `1`.
- **Dependencies:** Multiplies into derived cache size formula.
- **Integration role:** Ensures parser handles full Linux cache geometry schema, not just common fields.
- **Risks:** Ignoring this field can miscompute sizes on systems where it is not `1`.
- **Study note:** Here it is neutral but still important for correctness coverage.

### FILE: `.../shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Key config/symbol:** `10,34`.
- **Dependencies:** Must agree with `shared_cpu_map`; ties into CPU topology fixtures.
- **Integration role:** Verifies libvirt parsing of shared-cache domains.
- **Risks:** List-format parsing (ranges, commas) is a common edge case.
- **Study note:** Indicates two logical CPUs (likely SMT siblings) share this L1D.

### FILE: `.../shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Key config/symbol:** `0004,00000400`.
- **Dependencies:** Alternative encoding of `shared_cpu_list`; parser must decode kernel cpumask formatting.
- **Integration role:** Tests robustness against multi-word hexadecimal CPU masks.
- **Risks:** Endianness/word-order and comma-split handling bugs can mis-map CPUs.
- **Study note:** Should resolve to the same membership as `10,34`.

### FILE: `.../size`
- **Purpose:** Reported cache capacity.
- **Key config/symbol:** `48K`.
- **Dependencies:** Must be consistent with geometry fields (`64 * 64 * 12 * 1 = 49152 bytes`).
- **Integration role:** Used directly in capability output and indirectly as validation anchor.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can cause off-by-1024/1000 errors.
- **Study note:** Value aligns with a 48 KiB L1 data cache profile.

### FILE: `.../type`
- **Purpose:** Cache type classification.
- **Key config/symbol:** `Data`.
- **Dependencies:** Combined with `level` and ID to distinguish L1D vs L1I/unified entries.
- **Integration role:** Affects XML semantics for cache role/type.
- **Risks:** Case-sensitive string handling could break if parser expects normalized tokens.
- **Study note:** This entry is specifically data cache metadata, not instruction cache.

### FILE: `.../uevent`
- **Purpose:** Sysfs uevent hook file fixture.
- **Key config/symbol:** empty content.
- **Dependencies:** Generally orthogonal to cache geometry; relevant to filesystem-walk robustness.
- **Integration role:** Ensures parsers tolerate empty/non-informational files in sysfs trees.
- **Risks:** Naive code may treat empty reads as errors and abort parsing.
- **Study note:** Empty content is expected for many static sysfs attributes unless explicitly triggered.

### FILE: `.../ways_of_associativity`
- **Purpose:** Cache associativity metadata.
- **Key config/symbol:** `12` ways.
- **Dependencies:** Works with sets/line-size/partition to determine effective capacity.
- **Integration role:** Needed for complete cache characterization in libvirt capability tests.
- **Risks:** Hardcoded assumptions of power-of-two associativity can fail here (`12` is non-power-of-two).
- **Study note:** Non-power-of-two associativity is a useful parser edge-case in fixtures.


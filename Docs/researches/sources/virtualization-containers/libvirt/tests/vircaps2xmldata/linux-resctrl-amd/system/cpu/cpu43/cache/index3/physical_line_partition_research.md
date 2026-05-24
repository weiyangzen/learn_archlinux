# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/physical_line_partition

Source group: `group-030323-7bec4b6ea832`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/coherency_line_size`
- **Purpose:** Sysfs fixture value for cache line size (`64` bytes) of CPU43 `index3` cache.
- **Important symbol/config:** `coherency_line_size=64`; aligns with x86 cache-line granularity used in cache math.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Used by `vircaps2xml` test input to model cache geometry consistently.
- **Risks/study notes:** If inconsistent with other geometry fields, computed cache capacity checks can fail or produce misleading topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/id`
- **Purpose:** Fixture cache identifier (`6`) for this cache instance.
- **Important symbol/config:** `id=6`; identifies a shared cache domain in Linux sysfs.
- **Dependencies:** Correlates with `shared_cpu_list`/`shared_cpu_map` and other CPUs’ matching cache IDs.
- **Integration role:** Helps parser group logical CPUs into the same L3/cache domain.
- **Risks/study notes:** ID uniqueness/scope assumptions can vary; tests rely on stable fixture semantics, not runtime discovery.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/level`
- **Purpose:** Declares cache level (`3`), indicating L3 cache.
- **Important symbol/config:** `level=3`.
- **Dependencies:** Should align with `type=Unified`, size, and sharing mask expected for last-level cache.
- **Integration role:** Drives capability XML generation for cache hierarchy depth.
- **Risks/study notes:** Wrong level value would misclassify topology and can invalidate test expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/number_of_sets`
- **Purpose:** Cache geometry field (`16384` sets).
- **Important symbol/config:** `number_of_sets=16384`.
- **Dependencies:** Combined with line size/partition/ways to derive capacity.
- **Integration role:** Verifies parser handles large L3 geometry values.
- **Risks/study notes:** Capacity cross-check: `16384 * 64 * 1 * 16 = 16,777,216 bytes` (16 MiB), matching `size=16384K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/physical_line_partition`
- **Purpose:** Partition factor per cache line (`1`), part of sysfs geometry formula.
- **Important symbol/config:** `physical_line_partition=1`.
- **Dependencies:** Multiplies with sets, ways, and line size for total capacity.
- **Integration role:** Keeps fixture faithful to Linux cacheinfo fields consumed by libvirt tests.
- **Risks/study notes:** Non-1 values are rare; parser/test logic must still treat this as multiplicative.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing scope (`8-11,40-43`) for this cache.
- **Important symbol/config:** CPU list spans 8 logical CPUs.
- **Dependencies:** Should match `shared_cpu_map`.
- **Integration role:** Validates parsing of ranged/comma CPU list syntax in capability discovery fixtures.
- **Risks/study notes:** Ordering/format differences can break strict string-based comparisons if tests are not normalization-aware.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs (`00000f00,00000f00`).
- **Important symbol/config:** Two comma-separated 32-bit chunks.
- **Dependencies:** Must represent same CPUs as `shared_cpu_list` (`8-11` and `40-43`).
- **Integration role:** Exercises parser support for kernel cpumap encoding.
- **Risks/study notes:** Endianness/bit-order interpretation is a common pitfall in cpumask parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/size`
- **Purpose:** Reported cache size (`16384K`).
- **Important symbol/config:** Kernel-style size suffix `K`.
- **Dependencies:** Should agree with geometry files (`sets`, `ways`, `line_size`, `partition`).
- **Integration role:** Used directly in cache capability representation and validation.
- **Risks/study notes:** Unit parsing (`K` vs KiB assumptions) can cause off-by-1024/1000 issues if mishandled.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/type`
- **Purpose:** Cache type classification (`Unified`).
- **Important symbol/config:** Indicates combined instruction/data cache.
- **Dependencies:** Coherent with `level=3` in typical x86 topologies.
- **Integration role:** Affects XML attributes for cache type in generated capabilities.
- **Risks/study notes:** Type enum handling should remain case/label compatible with Linux sysfs output.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent payload; here empty.
- **Important symbol/config:** Empty file content.
- **Dependencies:** Usually none for cache topology parsing.
- **Integration role:** Ensures parser/test flow tolerates empty optional sysfs nodes.
- **Risks/study notes:** Code must not assume non-empty reads for auxiliary files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index3/ways_of_associativity`
- **Purpose:** Associativity field (`16` ways) for cache geometry.
- **Important symbol/config:** `ways_of_associativity=16`.
- **Dependencies:** Used with sets/line size/partition to derive size.
- **Integration role:** Confirms proper handling of associativity in capability extraction.
- **Risks/study notes:** Special kernel values (e.g., fully associative markers in other systems) should be handled carefully even though this fixture is a normal numeric case.


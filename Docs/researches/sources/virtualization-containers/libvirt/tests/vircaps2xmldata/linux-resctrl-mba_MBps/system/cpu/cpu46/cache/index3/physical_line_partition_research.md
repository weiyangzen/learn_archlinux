# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/physical_line_partition

Source group: `group-030819-504ca1ce5df4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/coherency_line_size`
- **Purpose:** Captures cache line granularity for this cache node in the test fixture.
- **Important value:** `64` (bytes).
- **Dependencies:** Linux CPU cacheinfo sysfs ABI; consumed with `number_of_sets` and `ways_of_associativity`.
- **Integration role:** Feeds libvirt capability parsing/serialization expectations for cache geometry.
- **Risks / study notes:** Parsers must treat this as bytes (not KiB); wrong unit handling breaks derived size checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/id`
- **Purpose:** Identifies cache instance/domain ID as exported by kernel cacheinfo.
- **Important value:** `0`.
- **Dependencies:** Same sysfs cache index directory semantics.
- **Integration role:** Helps deduplicate/group shared caches across CPUs in capability generation.
- **Risks / study notes:** Do not conflate cache `id` with CPU ID or cache level.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `3` (L3/LLC level indicator).
- **Dependencies:** Interpreted together with `type`, `size`, sharing files.
- **Integration role:** Drives XML topology output for cache level classification.
- **Risks / study notes:** Hardcoding only L1/L2 assumptions would miss valid L3 test coverage.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/number_of_sets`
- **Purpose:** Exposes set count for the cache.
- **Important value:** `32768`.
- **Dependencies:** Used with line size, associativity, and partitioning.
- **Integration role:** Enables consistency checks of reported cache capacity.
- **Risks / study notes:** Geometry consistency here is strong: `32768 * 15 * 64 * 1 = 31,457,280 B`, matching `30720K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/physical_line_partition`
- **Purpose:** Physical line partition factor in cache geometry.
- **Important value:** `1`.
- **Dependencies:** Multiplies into computed capacity formula.
- **Integration role:** Confirms no extra partition scaling in this fixture.
- **Risks / study notes:** Parsers must still support non-`1` values in other hardware snapshots.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `0,2,4,...,46` (24 logical CPUs).
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Core signal for cache-sharing topology in generated capabilities.
- **Risks / study notes:** Non-contiguous/even-only layout tests parser robustness for list parsing and topology grouping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of the shared CPU set.
- **Important value:** `5555,55555555` (hex cpumask chunks).
- **Dependencies:** Kernel cpumask sysfs formatting; should correspond to `shared_cpu_list`.
- **Integration role:** Alternative machine-parseable sharing representation for topology logic.
- **Risks / study notes:** Bit ordering/chunk interpretation is easy to misread; avoid ad-hoc parsing assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/size`
- **Purpose:** Reported cache capacity string.
- **Important value:** `30720K`.
- **Dependencies:** Unit parsing (`K`) and relation to geometry files.
- **Integration role:** Serialized into capabilities and validated against other cache attributes.
- **Risks / study notes:** Treat as KiB-style sysfs string; conversion errors can cause false test diffs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/type`
- **Purpose:** Cache content type classification.
- **Important value:** `Unified`.
- **Dependencies:** Interpreted with `level` to label cache node semantics.
- **Integration role:** Affects capability XML fields describing cache function (vs Data/Instruction split).
- **Risks / study notes:** Parsers must accept all kernel type variants, not only `Unified`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/uevent`
- **Purpose:** Placeholder for uevent metadata in sysfs snapshot.
- **Important value:** empty content.
- **Dependencies:** File presence from sysfs tree capture tooling.
- **Integration role:** Mostly structural fidelity of fixture; likely ignored by cache capability parser.
- **Risks / study notes:** Code should tolerate empty files without treating them as missing/error.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity count.
- **Important value:** `15`.
- **Dependencies:** Combined with sets/line/partition for size consistency.
- **Integration role:** Encodes cache organization detail in capabilities pipeline.
- **Risks / study notes:** Non-power-of-two-looking values can expose parser assumptions; this fixture is useful for that edge behavior.


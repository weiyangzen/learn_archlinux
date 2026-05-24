# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/cache/index3/shared_cpu_list

Source group: `group-030003-5ea8d1047ee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/cache/index3/id`
- **Purpose:** Test fixture value for Linux sysfs cache `id` of `cpu5` `index3`.
- **Important symbol/config:** `5` (cache identifier).
- **Dependencies:** Interpreted together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) by libvirt capability parsing tests.
- **Integration role:** Helps validate that cache identity is carried into generated capability/XML data for HMAT-related topology.
- **Risks:** If `id` conflicts with sibling cache entries, parser behavior may differ from real kernels.
- **Study note:** In sysfs-like fixtures, `id` consistency across CPUs is often key to shared-cache grouping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this fixture entry.
- **Important symbol/config:** `3` (L3 cache).
- **Dependencies:** Combined with `type` and `size` to define LLC characteristics.
- **Integration role:** Drives topology interpretation in tests that map CPU cache levels into capabilities output.
- **Risks:** Wrong level causes misclassification (e.g., L2 vs L3), leading to incorrect NUMA/cache modeling.
- **Study note:** `index3` does not guarantee L3 by name; `level` is the authoritative field.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/cache/index3/shared_cpu_list`
- **Purpose:** Encodes which CPUs share this cache in the fixture.
- **Important symbol/config:** `5` (only CPU 5 listed).
- **Dependencies:** Must align with cache `id`/topology across other CPU directories for realistic sharing semantics.
- **Integration role:** Affects whether libvirt treats this cache as private or shared in generated data.
- **Risks:** Single-CPU list for L3 is unusual on many systems; if intentional, it tests edge behavior, but inconsistent peer fixtures can invalidate assumptions.
- **Study note:** Kernel list format can include ranges; this case is the simplest singleton form.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/cache/index3/size`
- **Purpose:** Provides cache capacity for this test cache node.
- **Important symbol/config:** `16384K` (16 MiB).
- **Dependencies:** Parsed with unit suffix handling (`K`) in sysfs-style parsers.
- **Integration role:** Validates size parsing/serialization into capability XML for cache reporting.
- **Risks:** Unit parsing bugs (`K` vs KiB assumptions) can silently skew reported cache sizes.
- **Study note:** Keep an eye on normalization rules in parser code (bytes vs KiB presentation).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/cache/index3/type`
- **Purpose:** Declares cache type classification.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interacts with `level` to characterize LLC behavior in output models.
- **Integration role:** Ensures parser maps Linux cache type strings into libvirt’s internal/output representation correctly.
- **Risks:** Case/enum mapping mismatches (`Unified` vs expected token set) can break capability generation.
- **Study note:** This value implies combined instruction+data cache; useful when contrasting with `Data`/`Instruction` fixtures elsewhere.


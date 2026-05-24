# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/cache/index3/shared_cpu_list

Source group: `group-029928-4e8b5efa11b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/cache/index3/id`
- **Purpose:** Fixture value for cache identifier in a libvirt `vircaps2xml` Linux HMAT test dataset.
- **Important symbol/config:** `12` (cache ID).
- **Dependencies:** Interpreted together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) under the same `index3` directory.
- **Integration role:** Helps libvirt test logic reconstruct per-CPU cache topology from sysfs-like input.
- **Risks:** If ID mismatches related cache directories or expectations, topology mapping assertions may fail.
- **Study notes:** Treat as raw sysfs-style scalar; semantics come from cross-file correlation, not this file alone.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/cache/index3/level`
- **Purpose:** Defines cache hierarchy level for `cpu12/cache/index3` in test input.
- **Important symbol/config:** `3` (L3 cache level).
- **Dependencies:** Meaning depends on Linux cacheinfo conventions and sibling attributes in the same cache index.
- **Integration role:** Used by capability conversion tests to verify correct cache-level emission in generated XML/caps.
- **Risks:** Wrong level would produce structurally valid but semantically incorrect cache topology in expected outputs.
- **Study notes:** `index3` is not guaranteed to equal level numerically in all systems; this file is the authoritative level.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/cache/index3/shared_cpu_list`
- **Purpose:** Encodes which CPUs share this cache instance in fixture data.
- **Important symbol/config:** `12` (only CPU 12 listed).
- **Dependencies:** Interacts with CPU topology assumptions in the test fixture and parser behavior for CPU-list syntax.
- **Integration role:** Drives cache-sharing relationships in generated capabilities/HMAT-related output validation.
- **Risks:** Single-CPU sharing for an L3 may be unusual on many platforms; if intentional, tests should explicitly rely on fixture realism boundaries.
- **Study notes:** Value is a CPU-list string format, not necessarily a single integer type at parser level.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/cache/index3/size`
- **Purpose:** Provides cache capacity for this cache entry in the fixture.
- **Important symbol/config:** `16384K` (16 MiB if interpreted in KiB units).
- **Dependencies:** Parser must handle unit-suffixed size strings consistent with Linux sysfs cache format.
- **Integration role:** Contributes quantitative cache attributes for caps/XML conversion assertions.
- **Risks:** Unit parsing bugs (`K` handling, base-10 vs base-2 assumptions) can cause subtle mismatches in output.
- **Study notes:** Preserve exact literal formatting in fixtures; normalization should happen in code under test, not test data editing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/cache/index3/type`
- **Purpose:** Declares cache type for this cache index in test input.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Combined with level/size/share data to represent full cache characteristics.
- **Integration role:** Ensures conversion logic maps cache type correctly into capability representations.
- **Risks:** Case-sensitivity or enum-mapping issues could misclassify cache type in generated output.
- **Study notes:** `Unified` indicates instruction+data combined cache; verify downstream enum mapping preserves this distinction.


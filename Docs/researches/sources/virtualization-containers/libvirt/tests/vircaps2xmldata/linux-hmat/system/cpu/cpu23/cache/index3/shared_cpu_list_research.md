# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/cache/index3/shared_cpu_list

Source group: `group-029988-d302b46fa42e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/cache/index3/id`
- **Purpose:** Test-fixture value for cache object identity; sets cache `id` to `23` for CPU 23, cache index3.
- **Important symbols/configuration:** Numeric cache identifier `23`.
- **Dependencies:** Interpreted together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) under the same `index3` directory.
- **Integration role:** Helps `vircaps2xml` test input model a concrete Linux sysfs cache entry for HMAT/capabilities conversion.
- **Risks:** If `id` does not align with expected fixture topology, tests may fail due to mismatched cache mapping.
- **Study notes:** In this fixture, `id` matches CPU number (`23`), suggesting a per-CPU L3 representation rather than a shared multi-core ID.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this cache entry.
- **Important symbols/configuration:** Value `3` (L3 cache).
- **Dependencies:** Must be semantically consistent with `type=Unified` and `size=16384K` for realistic topology parsing.
- **Integration role:** Drives parser behavior that classifies cache depth in generated capabilities XML.
- **Risks:** Wrong level value can cause incorrect cache topology in output and brittle expectations in tests.
- **Study notes:** `index3` directory containing `level=3` is a direct, readable fixture mapping of Linux cache metadata.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/cache/index3/shared_cpu_list`
- **Purpose:** Encodes which CPUs share this cache.
- **Important symbols/configuration:** Value `23` (only CPU 23 listed).
- **Dependencies:** Interacts with `id`/`level` to represent sharing scope.
- **Integration role:** Used by topology parsing logic to determine cache sharing relationships in capabilities output.
- **Risks:** A single-CPU share list for L3 may be intentionally synthetic; if accidental, it can misrepresent realistic NUMA/cache sharing behavior.
- **Study notes:** This fixture appears minimal and deterministic, likely optimized for controlled parser tests rather than hardware realism.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/cache/index3/size`
- **Purpose:** Provides cache capacity for this cache entry.
- **Important symbols/configuration:** Value `16384K` (16 MiB).
- **Dependencies:** Parsed with `level` and `type`; unit suffix `K` is part of expected input format.
- **Integration role:** Feeds size normalization/serialization paths in capabilities conversion tests.
- **Risks:** Unit parsing edge cases (`K` vs bytes) can introduce conversion bugs; fixture consistency is critical for stable golden outputs.
- **Study notes:** Good fixture for validating non-byte raw sysfs-style size handling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/cache/index3/type`
- **Purpose:** Declares cache type classification.
- **Important symbols/configuration:** Value `Unified`.
- **Dependencies:** Interpreted alongside `level=3`; expected to map to unified instruction+data cache semantics.
- **Integration role:** Affects emitted cache type fields in transformed capabilities XML.
- **Risks:** Type string mismatch/case-sensitivity could break parser assumptions or snapshot comparisons.
- **Study notes:** `Unified` at L3 is typical semantically, making this a useful baseline type fixture even in a synthetic per-CPU setup.


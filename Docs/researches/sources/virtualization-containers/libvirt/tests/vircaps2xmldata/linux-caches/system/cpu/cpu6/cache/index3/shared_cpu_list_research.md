# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index3/shared_cpu_list

Source group: `group-029895-7b9949c4a80f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index3/id`
- **Purpose:** Fixture value for sysfs cache `id` at `cpu6/cache/index3`.
- **Important symbol/config:** `0` (cache instance identifier).
- **Dependencies:** Interpreted together with `level`, `type`, and sharing fields for the same `index3`.
- **Integration role:** Helps libvirt test logic group cache entries that may represent the same shared cache across CPUs.
- **Risks:** Cache `id` semantics can vary by kernel/architecture; tests relying on exact numeric IDs can be brittle.
- **Study notes:** In this fixture, `id=0` likely denotes a single shared cache domain for CPUs listed in companion files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index3/level`
- **Purpose:** Encodes cache hierarchy level for this cache index.
- **Important symbol/config:** `3` (L3 cache).
- **Dependencies:** Must align with `type=Unified` and sharing data to model topology correctly.
- **Integration role:** Used by vircaps-to-XML conversion tests to emit correct cache level in host capabilities output.
- **Risks:** Misparsed level would distort topology (e.g., L2 vs L3), affecting scheduling/NUMA-related decisions downstream.
- **Study notes:** `index3` here maps to L3 in this dataset; index numbers are not universally fixed across systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbol/config:** `0-7` (cache shared by CPUs 0 through 7).
- **Dependencies:** Should match `shared_cpu_map=ff`.
- **Integration role:** Lets tests verify libvirt’s parsing of cpulist-style topology strings.
- **Risks:** Parser edge cases (ranges, commas, sparse sets) are sensitive; this fixture covers a simple contiguous range only.
- **Study notes:** Indicates a package-wide/shared LLC scenario in an 8-CPU test topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `ff` (binary `11111111`, CPUs 0–7).
- **Dependencies:** Redundant/consistency pair with `shared_cpu_list`.
- **Integration role:** Exercises mask parsing path in capability extraction; useful cross-check against list parsing.
- **Risks:** Width/endianness/format handling bugs can appear when masks exceed one byte or include separators.
- **Study notes:** For this fixture, map and list are consistent, reinforcing expected shared-L3 interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index3/size`
- **Purpose:** Cache capacity metadata for this cache index.
- **Important symbol/config:** `8192K` (8 MiB class L3 size string as exposed by sysfs).
- **Dependencies:** Parsed with unit handling; tied to `level/type` for meaningful reporting.
- **Integration role:** Validates size-string parsing and XML serialization in vircaps conversion tests.
- **Risks:** Unit normalization (`K` vs KiB), locale/format assumptions, and integer conversion boundaries.
- **Study notes:** Text format mirrors kernel sysfs conventions rather than raw bytes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index3/type`
- **Purpose:** Declares cache type category.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interpreted with `level=3`; distinguishes from `Data`/`Instruction` cache types at other levels.
- **Integration role:** Ensures capability XML reflects unified LLC type correctly.
- **Risks:** Case-sensitive or enum-mapping issues could misclassify cache type in output.
- **Study notes:** Unified L3 is common on x86; this fixture models that standard topology.


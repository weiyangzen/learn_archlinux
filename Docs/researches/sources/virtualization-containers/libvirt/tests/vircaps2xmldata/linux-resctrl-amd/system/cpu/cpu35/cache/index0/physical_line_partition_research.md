# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/physical_line_partition

Source group: `group-030257-33cf8e89a7e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute `coherency_line_size` on `cpu35/cache/index0`.
- **Important symbol/config:** `64` (bytes per cache line).
- **Dependencies:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Input data for libvirt capability parsing tests (`vircaps2xml` path).
- **Risks:** If parser assumes different units, cache geometry output can be wrong.
- **Study notes:** With other fields, this matches a 32 KiB cache geometry (`64 * 64 * 8 = 32768`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/id`
- **Purpose:** Cache identifier fixture for this cache index.
- **Important symbol/config:** `3`.
- **Dependencies:** Used with `level`/`type` to distinguish cache entries.
- **Integration role:** Helps preserve source sysfs identity in test input.
- **Risks:** ID semantics may vary across kernels/platforms; tests should avoid overfitting to absolute ID value.
- **Study notes:** Treat as opaque identifier unless code explicitly documents meaning.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/level`
- **Purpose:** Cache hierarchy level fixture.
- **Important symbol/config:** `1` (L1 cache level).
- **Dependencies:** Interacts with `type` to represent L1D/L1I split.
- **Integration role:** Critical for correct XML/cache topology generation in capability output.
- **Risks:** Misread level causes topology regressions (e.g., L2/L3 misclassification).
- **Study notes:** Here `level=1` plus `type=Data` implies L1 data cache.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/number_of_sets`
- **Purpose:** Cache geometry fixture (`number_of_sets`).
- **Important symbol/config:** `64`.
- **Dependencies:** Combines with line size and associativity to validate total size.
- **Integration role:** Used by parsers that compute/verify cache capacity.
- **Risks:** Numeric parsing errors or unit confusion can break derived size logic.
- **Study notes:** Consistent with `size=32K` given other geometry fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/physical_line_partition`
- **Purpose:** Sysfs cache partitioning attribute fixture.
- **Important symbol/config:** `1`.
- **Dependencies:** Part of cache geometry metadata set.
- **Integration role:** Completes fidelity of cached sysfs snapshot for tests.
- **Risks:** Often constant on many systems; code may ignore it and later fail on non-`1` environments.
- **Study notes:** Value indicates no extra physical partition multiplier.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing topology for this cache.
- **Important symbol/config:** `3,35`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Used to model which logical CPUs share this cache instance.
- **Risks:** Incorrect list parsing impacts CPU/cache affinity representation.
- **Study notes:** Indicates cache is shared by two logical CPUs, likely SMT siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPU topology.
- **Important symbol/config:** `00000008,00000008`.
- **Dependencies:** Must correspond to `shared_cpu_list`.
- **Integration role:** Exercises parser handling of comma-separated multiword CPU masks.
- **Risks:** Endianness/word-order assumptions can cause mismatches versus list form.
- **Study notes:** Important cross-check target against `shared_cpu_list` during parser validation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/size`
- **Purpose:** Reported cache capacity fixture.
- **Important symbol/config:** `32K`.
- **Dependencies:** Should be coherent with sets/ways/line size.
- **Integration role:** Directly surfaced in capability modeling and test expected outputs.
- **Risks:** String-with-unit parsing bugs (`K` vs KiB assumptions).
- **Study notes:** Geometry fields imply 32768 bytes, matching 32 KiB.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/type`
- **Purpose:** Cache type fixture.
- **Important symbol/config:** `Data`.
- **Dependencies:** Interpreted with `level` and other cache entries (e.g., instruction/unified caches).
- **Integration role:** Enables correct classification in generated capabilities XML.
- **Risks:** Case-sensitive or enum-mapping bugs could misclassify cache type.
- **Study notes:** This entry represents L1 data cache (`level=1`, `type=Data`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important symbol/config:** Empty content.
- **Dependencies:** None evident in this fixture.
- **Integration role:** Ensures parser/test handles empty optional files gracefully.
- **Risks:** Code that assumes non-empty `uevent` may crash or mis-handle this case.
- **Study notes:** Good negative/edge-case fixture for robust file-reading logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index0/ways_of_associativity`
- **Purpose:** Cache associativity fixture.
- **Important symbol/config:** `8`.
- **Dependencies:** Combined with sets and line size for derived capacity.
- **Integration role:** Part of cache geometry used in capability conversion tests.
- **Risks:** Treating value as string-only and not numeric can break computations/comparisons.
- **Study notes:** Together with related fields, describes an 8-way 32 KiB L1D cache.


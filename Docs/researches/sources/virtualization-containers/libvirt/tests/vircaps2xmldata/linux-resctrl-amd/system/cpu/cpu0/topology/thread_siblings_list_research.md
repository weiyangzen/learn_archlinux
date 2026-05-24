# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/thread_siblings_list

Source group: `group-030058-411125db6e04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/cluster_cpus`
- **Purpose**: Snapshot of kernel topology mask for CPUs in the same cluster as `cpu0`.
- **Important symbols/config**: `00000001,00000001` (hex cpumask split across 32-bit chunks).
- **Dependencies**: Linux sysfs CPU topology conventions; paired human-readable list file.
- **Integration role**: Input fixture for libvirt capability parsing tests (`vircaps2xml`) under AMD/resctrl scenario.
- **Risks**: `cluster_id` is `65535` (often “no cluster”), so interpretation can vary by kernel/arch.
- **Study notes**: Compare with `cluster_cpus_list` to confirm mask decoding.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/cluster_cpus_list`
- **Purpose**: Human-readable cluster membership for `cpu0`.
- **Important symbols/config**: `0,32`.
- **Dependencies**: Must be consistent with `cluster_cpus` bitmask.
- **Integration role**: Easier-to-parse sibling of mask file in test fixture.
- **Risks**: Comma-separated disjoint CPUs can be misread as contiguous range if parser is buggy.
- **Study notes**: Indicates `cpu0` and `cpu32` are cluster-related in this synthetic topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/cluster_id`
- **Purpose**: Cluster identifier for `cpu0`.
- **Important symbols/config**: `65535`.
- **Dependencies**: Kernel topology export semantics.
- **Integration role**: Validates parser behavior for edge/sentinel-like cluster IDs.
- **Risks**: `65535` may represent “invalid/none” depending on platform; code must not assume dense IDs.
- **Study notes**: Useful negative-path data point for cluster-aware logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/core_cpus`
- **Purpose**: Cpumask of CPUs in the same core as `cpu0`.
- **Important symbols/config**: `00000001,00000001`.
- **Dependencies**: Linux topology cpumask format.
- **Integration role**: Tests core-level sibling extraction in capability generation.
- **Risks**: If SMT meaning differs across architectures, “core” membership may be interpreted differently.
- **Study notes**: Matches thread siblings in this fixture, suggesting 2-way SMT across IDs `0` and `32`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/core_cpus_list`
- **Purpose**: Readable list of CPUs in `cpu0`’s core.
- **Important symbols/config**: `0,32`.
- **Dependencies**: Must align with `core_cpus`.
- **Integration role**: Cross-check target for parser consistency tests.
- **Risks**: Parser must handle comma lists correctly (non-range form).
- **Study notes**: Strong indicator of hyperthread pair mapping in this test dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/core_id`
- **Purpose**: Core index for `cpu0`.
- **Important symbols/config**: `0`.
- **Dependencies**: Kernel-assigned topology IDs.
- **Integration role**: Combined with `core_cpus*` to build CPU topology model.
- **Risks**: Core IDs are local to package/die context; global assumptions are unsafe.
- **Study notes**: Pair with `physical_package_id` and `die_id` when reconstructing hierarchy.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/core_siblings`
- **Purpose**: Cpumask of CPUs sharing package/socket with `cpu0` (kernel naming).
- **Important symbols/config**: `0000ffff,0000ffff`.
- **Dependencies**: Linux `core_siblings` semantics.
- **Integration role**: Drives socket/package topology in libvirt caps tests.
- **Risks**: Name can confuse readers (it is broader than same-core siblings).
- **Study notes**: Corresponds to 32 logical CPUs listed across two ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/core_siblings_list`
- **Purpose**: Readable package-level sibling list.
- **Important symbols/config**: `0-15,32-47`.
- **Dependencies**: Consistency with `core_siblings` bitmask.
- **Integration role**: Verifies range parsing and split-range handling.
- **Risks**: Off-by-one/range parser defects could miscount CPUs.
- **Study notes**: Implies one package containing two 16-CPU ranges in logical numbering.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/die_cpus`
- **Purpose**: Cpumask for CPUs in same die as `cpu0`.
- **Important symbols/config**: `0000000f,0000000f`.
- **Dependencies**: Die topology support in kernel/sysfs.
- **Integration role**: Tests die-level topology extraction in caps conversion.
- **Risks**: Die reporting may differ across kernels/CPUs; fixture can expose portability assumptions.
- **Study notes**: Suggests 8 logical CPUs in die (4 + 4 mirrored by SMT numbering).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/die_cpus_list`
- **Purpose**: Human-readable die membership.
- **Important symbols/config**: `0-3,32-35`.
- **Dependencies**: Must match `die_cpus`.
- **Integration role**: Range-based validation input for die parser logic.
- **Risks**: Incorrect normalization of disjoint ranges can collapse topology detail.
- **Study notes**: Fits pattern where second SMT thread IDs are offset by +32.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/die_id`
- **Purpose**: Die identifier for `cpu0`.
- **Important symbols/config**: `0`.
- **Dependencies**: Kernel topology ID export.
- **Integration role**: Anchor value for hierarchical grouping in test model.
- **Risks**: Die IDs may repeat per package; parser should scope correctly.
- **Study notes**: Interpretable only with package context files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/package_cpus`
- **Purpose**: Cpumask of all CPUs in same physical package.
- **Important symbols/config**: `0000ffff,0000ffff`.
- **Dependencies**: Package/socket topology export from sysfs.
- **Integration role**: Used to derive socket-level CPU sets in capabilities XML.
- **Risks**: Must remain consistent with `physical_package_id`; mismatches can break topology assumptions.
- **Study notes**: Same mask as `core_siblings`, consistent with Linux naming overlap.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/package_cpus_list`
- **Purpose**: Readable package CPU list.
- **Important symbols/config**: `0-15,32-47`.
- **Dependencies**: Must decode from `package_cpus`.
- **Integration role**: Parser-friendly fixture for package membership validation.
- **Risks**: Any parser expecting a single contiguous range will fail.
- **Study notes**: Confirms 32 logical CPUs in package in this test snapshot.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/physical_package_id`
- **Purpose**: Socket/package ID of `cpu0`.
- **Important symbols/config**: `0`.
- **Dependencies**: Kernel physical package indexing.
- **Integration role**: Top-level grouping key for CPU topology in generated caps XML.
- **Risks**: Package IDs are not guaranteed globally sequential across systems.
- **Study notes**: Combine with `package_cpus*` for robust package reconstruction.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/ppin`
- **Purpose**: Protected Processor Inventory Number export for `cpu0`.
- **Important symbols/config**: `0x2b63d75919c4014`.
- **Dependencies**: CPU/firmware/kernel support for PPIN exposure.
- **Integration role**: Additional hardware identity data point in fixture (if consumed by higher layers).
- **Risks**: Sensitive/stability concerns; availability varies by platform and security settings.
- **Study notes**: Treat as opaque identifier; avoid semantic parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/thread_siblings`
- **Purpose**: Cpumask of SMT thread siblings for `cpu0`.
- **Important symbols/config**: `00000001,00000001`.
- **Dependencies**: Kernel SMT topology reporting.
- **Integration role**: Validates thread-level sibling handling in topology conversion.
- **Risks**: Systems with SMT disabled would differ; code must handle 1-thread cores too.
- **Study notes**: Matches `core_cpus`, reinforcing 2-thread core mapping (IDs `0` and `32`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu0/topology/thread_siblings_list`
- **Purpose**: Readable SMT sibling list for `cpu0`.
- **Important symbols/config**: `0,32`.
- **Dependencies**: Must align with `thread_siblings` bitmask.
- **Integration role**: Canonical human-readable sibling set used by tests and debugging.
- **Risks**: Misinterpreting as cross-core rather than same-core SMT pair can skew topology model.
- **Study notes**: Key quick-check file for verifying SMT pairing logic in parser output.


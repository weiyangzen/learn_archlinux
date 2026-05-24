# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu16/topology/thread_siblings_list

Source group: `group-031324-37fd8d9d069b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu16/topology/core_id`
- **Purpose:** Test fixture value for Linux CPU topology (`sysfs`) used by libvirt host-CPU data parsing tests.
- **Important symbol/config:** `48` = core identifier reported for logical CPU `16`.
- **Dependencies:** Interpreted alongside `thread_siblings_list`, `core_siblings_list`, and neighboring `cpu*/topology/*` fixture files.
- **Integration role:** Helps libvirt validate how it groups logical CPUs into cores, especially with non-trivial core numbering.
- **Risks:** If this ID is changed without matching sibling files, topology reconstruction tests can silently model an impossible layout.
- **Study notes:** `core_id` is not required to equal logical CPU index; sparse/high IDs are valid and often intentional in test datasets.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu16/topology/core_siblings_list`
- **Purpose:** Fixture for package-level sibling mask/list for CPU `16`.
- **Important symbol/config:** `0,8,16,24,32` = CPUs considered in the same core-sibling domain (typically same socket/package in Linux topology terms).
- **Dependencies:** Must remain consistent with `physical_package_id` and equivalent files for CPUs `0/8/24/32`.
- **Integration role:** Drives libvirt logic that builds higher-level CPU grouping from kernel topology exports.
- **Risks:** Inconsistency across CPUs in this list can break assumptions in parser/test expectations (asymmetric sibling sets).
- **Study notes:** This is a compact range/list form; tests may depend on parser correctness for comma-separated CPU lists.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu16/topology/physical_package_id`
- **Purpose:** Fixture indicating socket/package membership for logical CPU `16`.
- **Important symbol/config:** `0` = CPU belongs to physical package/socket 0.
- **Dependencies:** Cross-checked conceptually with `core_siblings_list` (same package cohort).
- **Integration role:** Used by libvirt when constructing NUMA/socket/core/thread topology for capabilities and scheduling decisions.
- **Risks:** Divergence from sibling lists causes contradictory topology input and unreliable test intent.
- **Study notes:** Single-socket fixtures commonly use `0`; value simplicity does not reduce its importance for topology correctness.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu16/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/thread sibling relationship of logical CPU `16`.
- **Important symbol/config:** `16` = only self is listed as thread sibling.
- **Dependencies:** Should align with `core_id` expectations and corresponding thread-sibling files of other CPUs.
- **Integration role:** Validates libvirt handling of cores with no additional SMT sibling (or SMT effectively absent for this CPU view).
- **Risks:** If altered to include extra CPUs without coordinated fixture updates, core/thread topology tests become contradictory.
- **Study notes:** A self-only list is a meaningful edge case for parser and topology synthesis logic (single-thread-per-core behavior).


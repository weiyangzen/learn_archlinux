# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/topology/thread_siblings_list

Source group: `group-029881-7850db9c993f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/topology/core_id`
- **Purpose:** Test fixture value for Linux sysfs CPU topology; identifies CPU3’s core index within its package.
- **Important symbol/config:** `3` (core ID for logical CPU `cpu3`).
- **Dependencies:** Interpreted together with `physical_package_id`, `thread_siblings_list`, and peer CPU topology files under the same fixture tree.
- **Integration role:** Helps `vircaps2xmldata` tests validate that libvirt reads host topology correctly when generating capabilities XML (including cache/topology mapping consistency).
- **Risks:** If mismatched with sibling files, tests may validate an impossible topology or hide parser regressions.
- **Study notes:** In sysfs semantics, `core_id` is a per-package core identifier, not a global CPU number.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/topology/core_siblings_list`
- **Purpose:** Fixture for CPUs sharing the same physical package as CPU3.
- **Important symbol/config:** `0-7` (CPU3 is in a socket/package containing logical CPUs 0 through 7).
- **Dependencies:** Must align with `physical_package_id=0` for CPU3 and corresponding package/sibling data for CPUs 0–7.
- **Integration role:** Supports test coverage for package-level topology extraction and package-related XML fields.
- **Risks:** Range-format parsing bugs (`0-7`) or inconsistency with other CPUs can cause subtle topology validation errors.
- **Study notes:** `core_siblings_list` expresses package peers; it is broader than SMT thread pairing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/topology/physical_package_id`
- **Purpose:** Fixture for socket/package membership of CPU3.
- **Important symbol/config:** `0` (CPU3 belongs to physical package 0).
- **Dependencies:** Must be consistent with `core_siblings_list` and all other CPUs assigned to package 0 in fixture data.
- **Integration role:** Feeds package grouping logic used during capabilities XML generation in libvirt tests.
- **Risks:** Wrong package ID can invalidate grouping logic and produce misleading pass/fail outcomes in topology-related tests.
- **Study notes:** Package IDs are platform-provided identifiers and may be non-contiguous in real systems; fixtures should remain internally coherent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/hyperthread sibling relation of CPU3.
- **Important symbol/config:** `3,7` (CPU3 shares a core with CPU7).
- **Dependencies:** Should match `core_id` relationships across `cpu3` and `cpu7` fixture directories.
- **Integration role:** Validates that libvirt interprets thread-level topology correctly for capabilities output.
- **Risks:** Incorrect sibling pairing can break core-vs-thread modeling and mask regressions in SMT parsing.
- **Study notes:** `thread_siblings_list` is typically a small set (often 1 or 2 threads per core), distinct from package-wide sibling lists.


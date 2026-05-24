# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu12/topology/thread_siblings_list

Source group: `group-032037-1b5c91c9fd65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu12/topology/core_id`

**Purpose**
- Test fixture value representing Linux sysfs `core_id` for logical CPU `cpu12`.

**Important symbols/configuration**
- Value: `3` (integer text line).

**Dependencies**
- Consumed by libvirt host CPU topology parsing logic in `virhostcpudata` tests.
- Must stay consistent with sibling/topology fixture files for the same CPU.

**Integration role**
- Helps validate mapping from logical CPU to physical core within package/socket topology.

**Risks**
- If inconsistent with `thread_siblings_list` or other CPUs’ `core_id`, tests may pass/fail for wrong reasons (bad fixture coherence).

**Study notes**
- Combined with sibling list (`8,12`), this suggests CPU12 is one SMT thread of core `3`.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu12/topology/physical_package_id`

**Purpose**
- Fixture value for Linux sysfs `physical_package_id` (socket/package index) of `cpu12`.

**Important symbols/configuration**
- Value: `0`.

**Dependencies**
- Parsed together with `core_id` and sibling/cpuset topology files.

**Integration role**
- Supports verification of socket/package grouping in host topology detection.

**Risks**
- Any mismatch with package IDs across related CPUs can corrupt expected NUMA/socket topology in tests.

**Study notes**
- Indicates `cpu12` belongs to package/socket `0` in this test dataset.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu12/topology/thread_siblings_list`

**Purpose**
- Fixture for Linux sysfs `thread_siblings_list`: logical CPUs sharing the same physical core as `cpu12`.

**Important symbols/configuration**
- Value: `8,12` (comma-separated CPU list format used by sysfs).

**Dependencies**
- Must align with `core_id` and reciprocal sibling data for `cpu8`.

**Integration role**
- Tests libvirt parsing of SMT/hyperthread sibling relationships and CPU mask/list handling.

**Risks**
- Formatting errors (ranges vs commas, whitespace, newline handling) can break parser behavior.
- Asymmetric sibling data across CPUs can hide topology bugs or create flaky expectations.

**Study notes**
- This encodes a 2-thread SMT core pairing (`cpu8` + `cpu12`), useful for validating sibling normalization and bidirectional consistency checks.


# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu5/topology/thread_siblings_list

Source group: `group-031167-662002b0322d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu5/topology/core_id`
- **Purpose:** Fixture value for Linux CPU topology (`sysfs`) indicating CPU5’s core index.
- **Important symbol/config:** `1` (CPU5 is mapped to core ID 1 within its package).
- **Dependencies:** Consumed with sibling/package topology files in the same `cpu5/topology` directory.
- **Integration role:** Helps libvirt host CPU parsing tests verify per-CPU core mapping logic.
- **Risks:** Core IDs are only unique within a package; misinterpreting as globally unique can break topology validation.
- **Study notes:** Cross-check against `physical_package_id` and sibling lists to reconstruct expected socket/core/thread structure.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu5/topology/core_siblings_list`
- **Purpose:** Declares CPUs in the same physical package/socket as CPU5.
- **Important symbol/config:** `4-5` (cpulist syntax; package includes logical CPUs 4 and 5 in this fixture scope).
- **Dependencies:** Parsed alongside `physical_package_id` and other CPUs’ topology entries for consistency checks.
- **Integration role:** Validates libvirt handling of Linux cpulist range format and socket-level grouping.
- **Risks:** If parser mishandles range syntax (`a-b`), socket topology will be wrong; fixture may be partial vs full host CPU set.
- **Study notes:** Compare with `thread_siblings_list` to distinguish socket siblings from SMT/thread siblings.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu5/topology/physical_package_id`
- **Purpose:** Fixture socket/package identifier for CPU5.
- **Important symbol/config:** `2` (CPU5 belongs to package/socket ID 2).
- **Dependencies:** Must align with `core_siblings_list` and per-CPU package IDs in neighboring fixture directories.
- **Integration role:** Exercises libvirt logic that groups CPUs by package when building host topology.
- **Risks:** Assumptions about contiguous/zero-based package IDs can cause brittle test or parser behavior.
- **Study notes:** Treat as label, not ordered rank; verify consistency across all CPUs in this test dataset.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu5/topology/thread_siblings_list`
- **Purpose:** Declares logical CPUs sharing the same core (SMT siblings) with CPU5.
- **Important symbol/config:** `5` (only itself listed; indicates no SMT sibling for this core in fixture data).
- **Dependencies:** Interpreted with `core_id` and other CPUs’ `thread_siblings_list` entries.
- **Integration role:** Confirms libvirt correctly handles single-entry sibling lists (non-hyperthreaded or SMT-disabled case).
- **Risks:** Incorrect assumption that thread sibling lists always contain multiple CPUs can break edge-case parsing.
- **Study notes:** This is a key negative/edge pattern for topology code: valid cpulist with one member only.


# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu1/topology/thread_siblings_list

Source group: `group-031957-3a73f76db5cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu1/topology/core_id`

- **Purpose:** Test fixture value for Linux CPU topology (`cpu1`) in a libvirt host-CPU data test set.
- **Important value/config:** `2` indicates logical CPU1 is mapped to core ID 2 (kernel-exported core index within package scope).
- **Dependencies:** Consumed by libvirt test code that reads/parses sysfs-style topology files under `cpu/*/topology/`.
- **Integration role:** Helps validate libvirt’s reconstruction of host topology (core/thread/package relationships) from raw per-CPU files.
- **Risks:** If fixture values drift from expected sibling/package files, tests can fail for consistency reasons rather than parser correctness.
- **Study notes:** Compare with `thread_siblings_list` and `core_siblings_list` to confirm whether this dataset models SMT disabled or single-thread-per-core behavior for this CPU.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu1/topology/core_siblings_list`

- **Purpose:** Fixture for CPUs sharing the same physical package/socket as `cpu1`.
- **Important value/config:** `0-3` means CPUs 0 through 3 are package siblings.
- **Dependencies:** Interpreted by parser logic handling Linux cpulist syntax (`N-M`, comma/range forms).
- **Integration role:** Establishes socket-level grouping used in NUMA/topology modeling in tests.
- **Risks:** Parser edge cases (ranges, sparse lists) are not exercised here; this is a simple contiguous range.
- **Study notes:** Cross-check with `physical_package_id=0`; together they imply a 4-CPU package in this fixture snapshot.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu1/topology/physical_package_id`

- **Purpose:** Fixture for socket/package ID of logical CPU1.
- **Important value/config:** `0` indicates CPU1 belongs to package/socket 0.
- **Dependencies:** Used with sibling/core files to build complete package topology in test expectations.
- **Integration role:** Anchor value for grouping logical CPUs by socket during host capability derivation.
- **Risks:** Alone it is low-signal; correctness depends on consistency with all other CPUs’ package IDs in `linux-test5`.
- **Study notes:** Verify all CPUs listed in `core_siblings_list` also carry `physical_package_id=0` in their respective fixture files.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu1/topology/thread_siblings_list`

- **Purpose:** Fixture for SMT thread siblings of logical CPU1 at core level.
- **Important value/config:** `1` means only CPU1 is in its thread-sibling set (no hyperthread pair exposed for this core).
- **Dependencies:** Parsed using cpulist handling logic, same as other sibling-list topology files.
- **Integration role:** Drives test behavior for thread topology detection (SMT-present vs effectively single-thread core for this entry).
- **Risks:** May represent either true no-SMT topology or partial fixture simplification; misinterpretation can affect expectations about core/thread counts.
- **Study notes:** Contrast with `core_id=2`; this fixture likely models one logical thread for core 2 despite package containing CPUs `0-3`.


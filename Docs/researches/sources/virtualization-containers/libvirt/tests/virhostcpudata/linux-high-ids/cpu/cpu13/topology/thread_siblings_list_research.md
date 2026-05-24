# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu13/topology/thread_siblings_list

Source group: `group-031184-d99f47185973`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu13/topology/core_id`
- **Purpose:** Provides the per-CPU `core_id` fixture value (`6143`) for `cpu13` in a synthetic Linux host CPU topology dataset.
- **Important symbol/config:** `6143` is intentionally large, indicating this test data targets high numeric topology identifiers rather than typical small IDs.
- **Dependencies:** Consumed alongside sibling/package files under the same `cpu13/topology/` directory by libvirt host CPU data parsing tests.
- **Integration role:** Helps verify libvirt correctly reads and preserves large core IDs from Linux-like sysfs snapshots.
- **Risks:** Parsers that assume small ranges, signed limits, or dense IDs may mis-handle this value.
- **Study notes:** Compare with `thread_siblings_list` and `core_siblings_list` to confirm whether logical sibling grouping is independent from large `core_id` magnitude.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu13/topology/core_siblings_list`
- **Purpose:** Encodes the core sibling mask/list (`12-15`) for `cpu13` in test topology data.
- **Important symbol/config:** Range format `12-15` mirrors Linux list syntax and indicates a shared core-sibling domain of four logical CPUs.
- **Dependencies:** Must be interpreted with `thread_siblings_list` and `physical_package_id` to reconstruct package/core/thread relationships.
- **Integration role:** Exercises list/range parsing logic and sibling set handling in virhostcpudata-based tests.
- **Risks:** Off-by-one or range parsing bugs could mis-map CPU relationships; assumptions that sibling sets are always pairwise can fail.
- **Study notes:** Cross-check whether CPUs 12–15 have consistent reciprocal entries in the full dataset when validating topology coherence.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu13/topology/physical_package_id`
- **Purpose:** Supplies socket/package identifier fixture (`8191`) for `cpu13`.
- **Important symbol/config:** `8191` is a high package ID, aligned with this dataset’s “linux-high-ids” stress intent.
- **Dependencies:** Interacts with sibling/core metadata and any code paths grouping CPUs by package/socket.
- **Integration role:** Validates that libvirt test parsing supports large physical package IDs without truncation or normalization errors.
- **Risks:** Integer width assumptions, signed conversions, or code expecting low package IDs could break grouping logic.
- **Study notes:** Useful for boundary-focused review of topology serialization/deserialization and host capability reporting.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu13/topology/thread_siblings_list`
- **Purpose:** Defines SMT thread sibling relationship for `cpu13` as `12-13`.
- **Important symbol/config:** Two-CPU range suggests `cpu13` is paired with `cpu12` at thread level.
- **Dependencies:** Should be consistent with `core_siblings_list` (`12-15`) and `core_id` in the same CPU subtree.
- **Integration role:** Tests parser correctness for thread-level sibling lists in Linux syntax within high-ID topology fixtures.
- **Risks:** Confusion between thread siblings and core siblings may produce incorrect CPU topology trees.
- **Study notes:** Distinguish hierarchy: thread siblings (`12-13`) are a subset of broader core siblings (`12-15`), which is key when validating topology reconstruction logic.


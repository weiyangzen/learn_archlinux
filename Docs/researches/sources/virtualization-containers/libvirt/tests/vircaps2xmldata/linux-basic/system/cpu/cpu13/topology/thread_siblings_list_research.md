# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu13/topology/thread_siblings_list

Source group: `group-029845-d6df65dd4fb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu13/topology/core_id`
- **Purpose:** Fixture value for Linux sysfs CPU topology: core identifier for logical CPU `13`.
- **Important symbol/config:** Raw content `13` (single integer).
- **Dependencies:** Consumed with sibling/package files under the same `cpu13/topology/` directory.
- **Integration role:** Helps `vircaps2xml` test logic map per-CPU topology into libvirt capabilities XML.
- **Risks:** Easy to misread as logical CPU ID rather than core ID; test parsers must preserve this distinction.
- **Study notes:** Compare with `thread_siblings_list` to infer whether SMT is represented for this CPU in fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu13/topology/core_siblings_list`
- **Purpose:** Defines CPUs sharing the same physical package as CPU `13`.
- **Important symbol/config:** Raw content `12-15` (range syntax).
- **Dependencies:** Interpreted alongside `physical_package_id` and other CPUs’ topology files.
- **Integration role:** Validates parser handling of kernel list/range format and socket-level grouping.
- **Risks:** Range parsing bugs (`12-15` expansion) can corrupt topology graphs in generated XML.
- **Study notes:** Check whether peer CPU directories (`cpu12`..`cpu15`) mirror this list for consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu13/topology/physical_package_id`
- **Purpose:** Socket/package ID assignment for logical CPU `13`.
- **Important symbol/config:** Raw content `3`.
- **Dependencies:** Correlates with `core_siblings_list` and package IDs of other CPUs.
- **Integration role:** Drives socket enumeration in capabilities output.
- **Risks:** Off-by-one or ID-normalization assumptions (e.g., expecting package IDs to start at `0`) may break portability.
- **Study notes:** Verify whether this fixture intentionally models a multi-socket host with package index `3`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu13/topology/thread_siblings_list`
- **Purpose:** Defines SMT thread siblings for logical CPU `13`.
- **Important symbol/config:** Raw content `13` (singleton list).
- **Dependencies:** Used with `core_id` to determine per-core thread count.
- **Integration role:** Tests behavior where a CPU appears to have no additional SMT sibling in fixture data.
- **Risks:** Parsers that assume at least two siblings for SMT-enabled systems may mis-handle singleton lists.
- **Study notes:** Contrast with other CPU fixture entries to determine if this dataset models SMT-disabled or asymmetric topology.


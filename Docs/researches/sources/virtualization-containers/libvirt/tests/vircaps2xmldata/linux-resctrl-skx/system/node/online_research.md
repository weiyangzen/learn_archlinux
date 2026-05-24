# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/system/node/online

Source group: `group-030887-d65d936941c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/system/node/online`

- **Purpose**
  - Test fixture data emulating Linux sysfs `.../system/node/online` for a `vircaps2xml` test scenario (`linux-resctrl-skx`).
  - Provides the NUMA node online-mask input used when libvirt builds host capability XML.

- **Observed content**
  - Value is exactly `0` (single online NUMA node: node 0).

- **Important symbols / configuration**
  - No code symbols; this is raw fixture state.
  - Semantics depend on Linux sysfs online-node mask format, where `0` means only node0 is online (not a range like `0-1`).

- **Dependencies**
  - Consumed by libvirt test logic reading mock sysfs tree under `tests/vircaps2xmldata/...`.
  - Indirectly tied to NUMA/capabilities parsing paths in `vircaps2xml` tests.

- **Integration role**
  - Constrains expected capabilities output to a single-node topology in this fixture set.
  - Helps validate parser behavior for minimal online-node mask formatting.

- **Risks / edge cases**
  - Parser bugs can arise if code assumes ranges/comma lists and mishandles single-value masks.
  - Fixture drift risk: if related fixture files imply multi-node topology, this single-node value could create inconsistent expectations.

- **Study notes**
  - Compare with sibling fixtures that use `0-<n>` or comma-separated masks to confirm coverage breadth.
  - When debugging capability XML mismatches, verify this file first for NUMA-node cardinality assumptions.


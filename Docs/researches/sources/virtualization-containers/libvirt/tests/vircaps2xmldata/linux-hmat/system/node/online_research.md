# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/online

Source group: `group-030025-663e7cd4db80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/online`

- **Purpose**
  - Test fixture input representing Linux sysfs node online state for a libvirt `vircaps2xmldata` test scenario (`linux-hmat`).
  - Content `0-1` indicates NUMA nodes 0 and 1 are online.

- **Important symbols / configuration**
  - Raw value: `0-1`
  - This follows Linux cpulist/nodelist-style range encoding used in sysfs-like files.

- **Dependencies**
  - Consumed by libvirt test code that parses synthetic `/sys/devices/system/node/online` data.
  - Parsing behavior depends on node-list/range parsing utilities in libvirt’s capabilities discovery path.

- **Integration role**
  - Helps drive expected capabilities-to-XML conversion for HMAT-related topology tests.
  - Works with sibling fixture files under the same test dataset (node, memory, distance/HMAT data) to model a 2-node NUMA host.

- **Risks / edge cases**
  - Range parsing correctness is critical; malformed handling of `N-M` syntax would mis-detect online nodes.
  - Small fixture scope: only contiguous two-node range; does not exercise sparse or mixed formats (e.g., `0,2-3`).

- **Study notes**
  - Treat as canonical “minimal multi-node online set” fixture.
  - When extending tests, add non-contiguous and single-node variants to increase parser coverage.


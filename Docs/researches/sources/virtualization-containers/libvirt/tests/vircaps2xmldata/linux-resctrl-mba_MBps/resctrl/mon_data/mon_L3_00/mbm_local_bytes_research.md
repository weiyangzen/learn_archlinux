# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/mon_data/mon_L3_00/mbm_local_bytes

Source group: `group-030525-2d714ed6200d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE 1: [llc_occupancy](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/mon_data/mon_L3_00/llc_occupancy)

- **Purpose:** Test fixture value for Linux `resctrl` LLC occupancy monitoring in a libvirt `vircaps2xmldata` test scenario (`linux-resctrl-mba_MBps`).
- **Important symbol/config:** `llc_occupancy = 30736384` (single scalar sample; kernel interface usually exposes this as occupancy bytes for monitored L3 domain/group).
- **Dependencies:** Linux `resctrl` monitoring files (`mon_data`), and libvirt test code that reads/parses these files into capability/XML test output.
- **Integration role:** Provides deterministic input for one monitor group (`mon_L3_00`) so conversion/parsing logic can be validated without needing live kernel state.
- **Risks:** Unit assumptions (bytes vs other reporting units), parser integer-width issues, and fixture drift from newer kernel behavior could cause misleading test confidence.
- **Study notes:** This is a point-in-time snapshot, not a rate/counter delta; interpretation depends on surrounding parser logic in the test harness.

## FILE 2: [mbm_local_bytes](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/mon_data/mon_L3_00/mbm_local_bytes)

- **Purpose:** Fixture for Memory Bandwidth Monitoring (MBM) local traffic counter in bytes for the same monitor group.
- **Important symbol/config:** `mbm_local_bytes = 75514281984`.
- **Dependencies:** Intel/AMD RDT `resctrl` MBM support exposed via `mon_data/*/mbm_local_bytes`; libvirt test parser that consumes raw numeric strings.
- **Integration role:** Used with `mbm_total_bytes` to verify that libvirt handles MBM-related counters in capability-to-XML paths under MBA MBps test data.
- **Risks:** Large counter values require 64-bit-safe parsing; kernel counter semantics/wrap/reset behavior can differ across platforms and versions.
- **Study notes:** Value is plausibly cumulative; should be interpreted with `mbm_total_bytes` rather than in isolation.

## FILE 3: [mbm_total_bytes](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/mon_data/mon_L3_00/mbm_total_bytes)

- **Purpose:** Fixture for total MBM traffic counter in bytes for `mon_L3_00`.
- **Important symbol/config:** `mbm_total_bytes = 82806636544`.
- **Dependencies:** Same `resctrl` MBM infrastructure and libvirt fixture reader as above.
- **Integration role:** Completes the MBM pair (`local`, `total`) used to test parsing/representation of resctrl monitoring data in libvirt test conversions.
- **Risks:** Inconsistent assumptions about local vs total semantics can break validations; if tests assert strict numeric relations, platform-specific quirks could invalidate fixtures.
- **Study notes:** Here `total >= local` (as expected), implying non-local component exists (`total - local = 7,292,354,560` bytes).


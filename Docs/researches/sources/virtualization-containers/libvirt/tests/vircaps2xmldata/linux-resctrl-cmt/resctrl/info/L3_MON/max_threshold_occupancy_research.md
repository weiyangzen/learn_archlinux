# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cmt/resctrl/info/L3_MON/max_threshold_occupancy

Source group: `group-030512-58889f5c1238`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cmt/resctrl/info/L3_MON/max_threshold_occupancy`

- **Purpose:** Test-fixture value for Linux `resctrl` L3 monitoring capability, used by libvirt `vircaps2xmldata` tests.
- **Important symbol/config:** Contains a single scalar: `270336` (likely the max occupancy threshold exposed by the kernel interface; unit is not stated in-file).
- **Dependencies:** Read alongside sibling `resctrl/info/L3_MON/*` files to model one coherent `L3_MON` capability set.
- **Integration role:** Helps expected capability XML generation/parsing include cache-monitoring threshold-related data for the `linux-resctrl-cmt` scenario.
- **Risks:** Unit/semantic assumptions are external; changing this value can silently shift expected XML/output and break fixture-based tests.
- **Study notes:** Verify how libvirt maps `max_threshold_occupancy` into capability XML and whether conversion/scaling is applied.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cmt/resctrl/info/L3_MON/mon_features`

- **Purpose:** Declares which L3 monitoring feature strings are available in this test snapshot.
- **Important symbol/config:** Single feature token: `llc_occupancy`.
- **Dependencies:** Coupled with `num_rmids` and threshold files under the same `L3_MON` directory; parser likely expects newline-delimited feature names.
- **Integration role:** Drives whether libvirt advertises LLC occupancy monitoring in generated capabilities XML for this test case.
- **Risks:** Typo or unexpected feature naming breaks feature detection branches; additional lines would change advertised capabilities.
- **Study notes:** Check parser behavior for multiple features and unknown feature tokens to understand forward-compatibility.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cmt/resctrl/info/L3_MON/num_rmids`

- **Purpose:** Fixture for the number of Resource Monitoring IDs available for L3 monitoring.
- **Important symbol/config:** Single integer value: `176`.
- **Dependencies:** Interpreted with other `L3_MON` files as part of one synthetic kernel `resctrl` info tree.
- **Integration role:** Influences capability reporting of monitor-resource capacity in libvirt test output.
- **Risks:** Hardware-/kernel-specific value may become stale relative to real systems; tests can overfit to this exact count.
- **Study notes:** Trace how libvirt consumes `num_rmids` (raw vs validated bounds) and whether zero/low/high edge cases are separately covered.


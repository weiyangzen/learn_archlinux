# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/present

Source group: `group-031954-067f5ca0da88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/online`
- **Purpose:** Test fixture snapshot of Linux CPU hotplug state (`/sys/devices/system/cpu/online`) for `linux-test5`.
- **Important symbols/configuration:** Value `0-3` means CPUs 0 through 3 are marked online (4 logical CPUs active).
- **Dependencies:** Parsed by libvirt host CPU data test code that reads Linux CPU range-list strings (`N-M` format).
- **Integration role:** Provides deterministic input for virhostcpudata tests, validating CPU topology/state parsing independent of live host state.
- **Risks:**  
  - Assumes canonical kernel range syntax; parser bugs around commas/disjoint ranges would not be exercised here.  
  - If test expectations assume hotplug variation, this fixture is too simple (all present CPUs online).
- **Study notes:** Good baseline fixture; pair with more complex cases (`0,2-3`, gaps, offline CPUs) to test edge handling.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/present`
- **Purpose:** Test fixture snapshot of CPUs physically/logically present (`/sys/devices/system/cpu/present`) for `linux-test5`.
- **Important symbols/configuration:** Value `0-3` means CPUs 0 through 3 exist in the system.
- **Dependencies:** Consumed by the same range-list parsing path as `online`; compared against online/possible maps in host capability logic.
- **Integration role:** Anchors expected CPU inventory in this test dataset; together with `online`, models a fully present-and-online 4-CPU host state.
- **Risks:**  
  - No distinction between present and online in this fixture, so divergence handling is untested.  
  - Single contiguous range does not cover parser complexity (multiple ranges).
- **Study notes:** In this dataset, `present == online`, implying no offline present CPUs; useful for “happy path” host CPU detection tests.


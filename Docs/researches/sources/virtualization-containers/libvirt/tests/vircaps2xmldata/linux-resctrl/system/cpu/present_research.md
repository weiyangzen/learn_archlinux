# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/present

Source group: `group-030894-d67c741bb8d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/online`

- **Purpose**: Fixture content emulating Linux sysfs `cpu/online`, indicating which logical CPUs are currently online for test input.
- **Key value / format**: `0-11` (kernel CPU-list syntax, inclusive range).
- **Important symbols/configuration**:
  - Represents 12 online CPUs (`0..11`).
  - Uses compact range form rather than comma-separated list.
- **Dependencies**:
  - Depends on libvirt test/parser logic that reads Linux CPU-list strings.
  - Semantically paired with nearby mock sysfs files (`present`, possibly `possible`) in the same test tree.
- **Integration role**:
  - Feeds `vircaps2xmldata` test path for capability/resctrl-related host CPU topology/capacity interpretation.
  - Likely used to validate deterministic XML generation from mocked host state.
- **Risks / edge considerations**:
  - Parser bugs around inclusive range handling could miscount CPUs.
  - If tests assume contiguous ranges, they may miss real-world sparse online sets.
- **Study notes**:
  - Confirm whether test assertions check CPU count (12) or exact bitmap/list preservation.
  - Compare behavior when `online` differs from `present` in other fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/present`

- **Purpose**: Fixture content emulating Linux sysfs `cpu/present`, indicating CPUs physically/logically present to the kernel.
- **Key value / format**: `0-11` (same CPU-list syntax, inclusive range).
- **Important symbols/configuration**:
  - Declares CPUs `0..11` are present.
  - Matches `online` in this fixture, implying no offline-present CPUs in this scenario.
- **Dependencies**:
  - Consumed by the same CPU-list parsing path as `online`.
  - Interacts with capability derivation logic that may distinguish present vs online CPU sets.
- **Integration role**:
  - Provides baseline host CPU presence information for libvirt test conversion into capabilities XML.
  - Supports a “fully online” simple-case fixture.
- **Risks / edge considerations**:
  - Equal `present`/`online` masks behavior for offline CPUs; coverage gap if no contrasting fixtures exist.
  - Any parser normalization differences (range vs expanded list) can affect reproducibility.
- **Study notes**:
  - Useful as a control fixture; pair with non-matching `present`/`online` cases to test hotplug/offline handling.
  - Verify whether resctrl-specific logic actually relies on `present` or only `online`.


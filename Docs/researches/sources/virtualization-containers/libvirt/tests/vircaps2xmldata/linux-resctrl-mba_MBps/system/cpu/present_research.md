# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/present

Source group: `group-030527-da54899043a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/online`

- **Purpose**: Fixture input emulating Linux sysfs CPU topology for a libvirt test case (`vircaps2xmldata`) under a resctrl MBA-in-MBps scenario.  
- **Content / Important symbols**: Single range string `0-47`, representing CPUs marked online.
- **Configuration meaning**: Implies 48 logical CPUs (`0..47`) are available and active in the mocked test environment.
- **Dependencies**: Consumed indirectly by libvirt test code that reads mocked `/system/cpu/online` data in this fixture tree.
- **Integration role**: Helps drive deterministic capability/XML generation by fixing CPU availability for the test corpus.
- **Risks / caveats**:
  - Assumes contiguous CPU IDs; does not exercise sparse/offline patterns.
  - May hide parsing/logic bugs related to mixed ranges (e.g., `0-3,8,10-11`) or partial online sets.
- **Study notes**: Compare with sibling fixture files (`present`, possible `offline`) to understand how libvirt distinguishes physically present vs currently online CPUs during capability synthesis.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/present`

- **Purpose**: Companion sysfs fixture for CPUs physically present in the same libvirt test scenario.
- **Content / Important symbols**: Single range string `0-47`, representing CPUs present on the host.
- **Configuration meaning**: Present CPU set equals online set in this fixture (`48` CPUs total), modeling a fully active system.
- **Dependencies**: Read by the same test/mocking path that ingests `/system/cpu/present` during capabilities extraction.
- **Integration role**: Baseline topology signal used to validate capability-to-XML behavior when no CPU hotplug/offline divergence exists.
- **Risks / caveats**:
  - No coverage for present-but-offline CPUs.
  - Could mask regressions in logic that should reconcile differences between `present` and `online`.
- **Study notes**: This fixture is a “happy-path” topology input; additional value comes from contrasting with other test directories that model non-identical `present`/`online` maps.


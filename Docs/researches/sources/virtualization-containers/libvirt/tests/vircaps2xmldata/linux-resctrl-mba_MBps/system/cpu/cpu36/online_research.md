# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/online

Source group: `group-030737-730f587c5230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/online`

- **Purpose**
  - Test fixture value representing `/sys/devices/system/cpu/cpu36/online` for this `vircaps2xml` dataset.
  - Content `1` indicates CPU 36 is **online** in the mocked host capability environment.

- **Important symbols / configuration**
  - Literal value: `1`
  - In Linux CPU sysfs convention, `1` = online, `0` = offline.

- **Dependencies**
  - Depends on kernel/sysfs CPU hotplug semantics assumed by libvirt test parsers.
  - Used together with sibling fixture files under the same `system/cpu/` tree to build a complete synthetic host topology.

- **Integration role**
  - Feeds capability-detection test input for the `linux-resctrl-mba_MBps` scenario.
  - Affects whether CPU 36 is included in computed available CPU sets/topology during capability-to-XML conversion.

- **Risks / edge cases**
  - If fixture expectations assume all CPUs online, changing this to `0` could alter generated XML and break golden outputs.
  - Cross-kernel differences in handling CPU0 or hotplug behavior are not captured by this single-value fixture.

- **Study notes**
  - Treat this as declarative test data, not executable logic.
  - To understand impact, trace where test harness reads `system/cpu/*/online` and how offline CPUs are filtered in capability generation.


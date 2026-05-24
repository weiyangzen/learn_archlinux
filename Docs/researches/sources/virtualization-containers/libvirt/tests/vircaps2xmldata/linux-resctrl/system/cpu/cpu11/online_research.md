# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/online

Source group: `group-030913-9dc0989abe38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/online`

**Purpose**
- Test fixture file representing `/sys/devices/system/cpu/cpu11/online` in a mocked Linux sysfs tree for libvirt `vircaps2xml` resctrl-related tests.

**Important symbols / configuration**
- File content is a single value: `1`.
- In Linux CPU sysfs conventions, `1` means the CPU is online (active).  
- No additional keys, metadata, or formatting are present.

**Dependencies**
- Consumed indirectly by libvirt test harness code that reads the fake `system/cpu/*/online` topology/state files.
- Depends on Linux sysfs semantics for online/offline state encoding (`0`/`1`).

**Integration role**
- Contributes one per-CPU state input (`cpu11`) to capability/topology detection during fixture-driven test execution.
- Likely participates with sibling CPU directories/files to model a full machine CPU map.

**Risks**
- If this value is changed to `0` or malformed, tests that assume CPU11 is available may produce different capability XML or fail.
- Trailing/formatting deviations (extra text) could break strict parsers in tests.

**Study notes**
- This file is data-only; behavior is defined by readers elsewhere in libvirt tests.
- To understand impact, examine sibling `cpu*/online` fixtures and parser logic in `vircaps2xml` test code.


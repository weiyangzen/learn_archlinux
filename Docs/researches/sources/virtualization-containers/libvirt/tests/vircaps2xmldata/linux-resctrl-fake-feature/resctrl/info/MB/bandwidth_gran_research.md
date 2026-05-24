# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/MB/bandwidth_gran

Source group: `group-030517-becad59de5a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/MB/bandwidth_gran`

- **Purpose**: Test fixture value for Memory Bandwidth (MB) resource control “bandwidth granularity” in a fake Linux `resctrl` tree used by `vircaps2xml` tests.
- **Important symbol/config**: Literal value `10` (no key name in file; semantic comes from filename `bandwidth_gran`).
- **Dependencies**: Consumed by test logic that reads `resctrl/info/MB/*` files; depends on path/filename contract, not code in this file.
- **Integration role**: Contributes to simulated host capabilities so libvirt capability-to-XML conversion can be validated deterministically.
- **Risks**:  
  - Meaning is opaque without surrounding parser/tests.  
  - If parser expectations change (units/range), this static fixture may become stale and cause misleading test failures.
- **Study notes**: Treat as data-only fixture; verify unit interpretation in the corresponding test/parser code before changing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/MB/min_bandwidth`

- **Purpose**: Fixture for MB minimum assignable bandwidth in the same fake `resctrl` MB info set.
- **Important symbol/config**: Literal value `10` mapped by filename `min_bandwidth`.
- **Dependencies**: Same consumer path as other MB info fixtures; parser/test harness infers semantics from filename.
- **Integration role**: Helps model constraints that libvirt should expose/handle when generating capabilities XML from `resctrl`.
- **Risks**:  
  - Boundary behavior may be under-tested if `min_bandwidth` equals other values like granularity.  
  - Changes here can silently alter expected XML output in snapshot-style tests.
- **Study notes**: Compare with expected XML artifacts for this fake-feature dataset to confirm how min bandwidth is represented.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/info/MB/num_closids`

- **Purpose**: Fixture for number of CLOS IDs available for MB control in fake `resctrl`.
- **Important symbol/config**: Literal value `4` (semantic from filename `num_closids`).
- **Dependencies**: Read by capability-detection/parsing tests that traverse fake `resctrl` filesystem.
- **Integration role**: Defines capacity of controllable classes in simulated platform capabilities; may affect generated XML limits/counts.
- **Risks**:  
  - Small fixed count may not exercise high-count edge cases.  
  - If kernel/libvirt interpretation of CLOSID scope changes, fixture may no longer reflect intended behavior.
- **Study notes**: Validate against sibling fixture files in `info/MB` and expected `vircaps2xml` outputs to understand cross-field constraints.


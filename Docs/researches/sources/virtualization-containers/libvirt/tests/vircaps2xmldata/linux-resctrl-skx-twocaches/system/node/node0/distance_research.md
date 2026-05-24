# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/node/node0/distance

Source group: `group-030879-d589ee1e65a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/node/node0/cpulist`

- **Purpose**
  - Encodes the NUMA node 0 CPU membership list for this test fixture, using Linux sysfs-style list syntax.
  - Value `0` means node0 contains only logical CPU 0 in this minimal topology.

- **Important symbols/configuration**
  - Content: `0`
  - Works as the human-readable CPU set representation (range/list form), complementary to `cpumap` (bitmap/hex-like form).

- **Dependencies**
  - Consumed together with sibling files under `system/node/node0/` (`cpumap`, `distance`) and `system/node/online`.
  - Directory also includes `cpu0 -> ../../cpu/cpu0` symlink, reinforcing node-to-CPU association.

- **Integration role**
  - Part of a mock sysfs tree used by libvirt `vircaps2xmldata` tests for capability extraction and XML generation in the `linux-resctrl-skx-twocaches` scenario.

- **Risks**
  - If `cpulist` and `cpumap` diverge, parser behavior could become ambiguous or test outcomes may reflect invalid fixture state rather than product logic.
  - Single-CPU fixture may not expose multi-range parsing bugs.

- **Study notes**
  - In this dataset, `cpulist=0` aligns with `cpumap=001`, indicating intentionally tiny node coverage for focused resctrl/capability tests.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/node/node0/cpumap`

- **Purpose**
  - Provides node0 CPU membership in cpumap form (Linux node cpumap-style textual bitmap).

- **Important symbols/configuration**
  - Content: `001`
  - Encodes only the lowest CPU bit set (CPU0), matching `cpulist`.
  - Format here is short and uncomma-separated, unlike larger fixtures (for example other resctrl fixtures use forms like `03f` or `0000ffff,0000ffff`), so this also exercises compact-map parsing.

- **Dependencies**
  - Semantically paired with `cpulist`; both should represent the same CPU set.
  - Parsed as part of the same synthetic sysfs node subtree used by vircaps tests.

- **Integration role**
  - Supplies bitmap-style CPU locality input for capability discovery in the SKX two-caches fixture, likely influencing generated host NUMA/cpu topology metadata.

- **Risks**
  - `cpumap` parsing is format-sensitive; compact strings like `001` can reveal assumptions in code that expects wider or comma-grouped masks.
  - Any future fixture edits must preserve equivalence with `cpulist` to avoid false-negative/false-positive tests.

- **Study notes**
  - Comparing sibling datasets shows this fixture intentionally uses the smallest non-empty cpumap, useful for boundary-style parser coverage.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/node/node0/distance`

- **Purpose**
  - Declares NUMA distance information for node0.

- **Important symbols/configuration**
  - Content: `10`
  - `10` is the standard self-distance baseline in Linux NUMA reporting for a single node/self reference.

- **Dependencies**
  - Interpreted in conjunction with node topology files (`online`, node directories).
  - Most meaningful when multiple nodes exist; here it still validates parser handling of a minimal one-node case.

- **Integration role**
  - Contributes NUMA locality data to the mock environment used by vircaps-to-XML test conversion for this resctrl fixture.

- **Risks**
  - Minimal single-value distance data cannot validate cross-node matrix parsing.
  - If test code assumes multi-value distance rows, this fixture may not catch those defects.

- **Study notes**
  - Since `system/node/online` is `0`, this single `10` value is consistent with a one-node topology and serves as a baseline sanity input.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_06/mbm_local_bytes

Source group: `group-030047-20c01750b579`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_06/llc_occupancy`

- **Purpose**: Fixture value for AMD `resctrl` monitoring output, specifically LLC (Last Level Cache) occupancy for monitor group `mon_L3_06`.
- **Important symbols/configuration**:
  - Raw numeric content: `16384`
  - File name maps directly to the kernel resctrl metric key `llc_occupancy`.
- **Dependencies**:
  - Consumed by libvirt test data loaders under `vircaps2xmldata` test paths.
  - Semantics depend on Linux `resctrl` filesystem conventions.
- **Integration role**:
  - Part of a synthetic/recorded `mon_data` directory used to validate parsing and XML capability generation behavior.
- **Risks**:
  - Unit ambiguity (bytes vs platform-specific reporting units) is not encoded in-file.
  - Hardcoded static value may become stale if parser expectations change (e.g., scaling/format assumptions).
- **Study notes**:
  - Treat as golden input, not computed data.
  - Cross-check with sibling MBM files to ensure parser handles mixed metric types consistently.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_06/mbm_local_bytes`

- **Purpose**: Fixture for Memory Bandwidth Monitoring local bytes metric in `resctrl` monitor group `mon_L3_06`.
- **Important symbols/configuration**:
  - Raw numeric content: `12866752`
  - Metric key inferred from filename: `mbm_local_bytes`.
- **Dependencies**:
  - Linux `resctrl` MBM metric naming and libvirt parser logic.
  - Nearby test directory structure (`mon_data/mon_L3_06`) provides grouping context.
- **Integration role**:
  - Supplies expected local-memory bandwidth observation input for parser and transformation tests.
- **Risks**:
  - No metadata/versioning in-file; parser changes can silently reinterpret the value.
  - Single-point sample may not exercise edge conditions (overflow/reset/zero values).
- **Study notes**:
  - Compare against `mbm_total_bytes` sibling to verify handling of local vs total channels.
  - Useful for validating integer parsing and per-monitor data association.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_06/mbm_total_bytes`

- **Purpose**: Fixture for total memory bandwidth bytes metric for the same monitor group (`mon_L3_06`).
- **Important symbols/configuration**:
  - Raw numeric content: `15432960`
  - Metric identifier from filename: `mbm_total_bytes`.
- **Dependencies**:
  - Parsed in tandem with other `resctrl` monitor files in this directory.
  - Meaning depends on Linux kernel resctrl MBM definitions.
- **Integration role**:
  - Completes the MBM metric set for this monitor group, enabling tests that rely on total vs local distinctions.
- **Risks**:
  - If test logic assumes ordering or arithmetic relations, fixture drift could mask regressions.
  - Lack of explicit unit annotation can cause misunderstanding in downstream test maintenance.
- **Study notes**:
  - Here, total (`15432960`) is greater than local (`12866752`), a plausible consistency check for test readers.
  - Keep this relationship in mind when reviewing parser assertions or expected XML output.


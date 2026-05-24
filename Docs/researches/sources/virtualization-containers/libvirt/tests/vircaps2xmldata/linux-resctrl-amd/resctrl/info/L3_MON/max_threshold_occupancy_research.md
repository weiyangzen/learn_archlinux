# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3_MON/max_threshold_occupancy

Source group: `group-030041-6b1d8de8b3dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3_MON/max_threshold_occupancy`

- **Purpose:** Fixture value for AMD `resctrl` L3 monitoring threshold occupancy limit in libvirt capability parsing tests.
- **Important symbols/config:** Single numeric value `4096` (parsed as integer).
- **Dependencies:** Linux `resctrl` info-file naming/format; libvirt test parser expecting a plain scalar file.
- **Integration role:** Contributes to synthesized host cache monitoring capabilities during `vircaps2xmldata` test runs.
- **Risks:** Unit/semantic ambiguity (raw count vs bytes/KB) if parser assumptions change; fragile if kernel-side meaning evolves.
- **Study notes:** Compare against expected XML output and sibling fixtures to confirm how `4096` is represented.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3_MON/mbm_local_bytes_config`

- **Purpose:** Fixture for per-domain Memory Bandwidth Monitoring (local bytes) config exposure.
- **Important symbols/config:** `0=0x15;2=0x15;...;14=0x15` (semicolon-delimited map, even IDs only, constant hex config).
- **Dependencies:** Parser support for `key=value` maps with hex values and `;` separators.
- **Integration role:** Lets tests verify libvirt can ingest AMD MBM local-byte configuration mappings.
- **Risks:** Delimiter/format strictness; assumptions that all listed domains share identical config; sparse ID set could hide parser edge cases.
- **Study notes:** Validate whether keys represent RMID domains, cache IDs, or COS IDs by checking parser code and expected XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3_MON/mbm_total_bytes_config`

- **Purpose:** Fixture for per-domain MBM total-bytes config exposure.
- **Important symbols/config:** `0=0x7f;2=0x7f;...;14=0x7f` (same map shape as local config, different mask/value).
- **Dependencies:** Same structured-map parsing path as local-bytes config.
- **Integration role:** Distinguishes total-bytes monitoring config from local-bytes config in capability generation tests.
- **Risks:** Potential confusion between local/total config channels; hardcoded hex masks may drift from newer kernel/hardware behavior.
- **Study notes:** Check how libvirt labels/serializes `0x7f` vs `0x15` in output to ensure feature separation is preserved.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3_MON/mon_features`

- **Purpose:** Declares available L3 monitoring features in the AMD fixture.
- **Important symbols/config:**  
  `llc_occupancy`  
  `mbm_total_bytes`  
  `mbm_total_bytes_config`  
  `mbm_local_bytes`  
  `mbm_local_bytes_config`
- **Dependencies:** Line-oriented feature list parsing; feature-name matching in libvirt capability logic.
- **Integration role:** Drives which monitor metrics/config nodes appear in generated capabilities XML.
- **Risks:** Name changes in kernel interfaces can break recognition; inclusion of `*_config` entries requires parser support parity.
- **Study notes:** Cross-check exact token handling (case/underscore sensitivity) and feature-to-XML mapping tables.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3_MON/num_rmids`

- **Purpose:** Fixture for reported number of available RMIDs (Resource Monitoring IDs).
- **Important symbols/config:** Single numeric value `256`.
- **Dependencies:** Scalar integer parsing from `resctrl` info files.
- **Integration role:** Sets monitoring capacity metadata used by libvirt capability modeling.
- **Risks:** Static value may not reflect all hardware profiles; overflow/validation edge cases if parser assumes smaller ranges.
- **Study notes:** Verify how RMID count is surfaced in expected XML and whether tests cover minimum/maximum boundary behavior.


# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_00/mbm_local_bytes

Source group: `group-030044-01b4513015ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_00/llc_occupancy`

- **Purpose**: Fixture value for the `llc_occupancy` monitor counter in a mocked `resctrl` monitoring tree (`mon_L3_00`).
- **Important symbol/config**: Filename is the metric key (`llc_occupancy`); content is a single numeric sample (`0`), newline-terminated.
- **Dependencies**: Test code that walks `resctrl/mon_data/*` and parses numeric text files from Linux `resctrl`-style layout.
- **Integration role**: Provides an edge-case datapoint (zero occupancy) for capability/data translation tests under `vircaps2xmldata`.
- **Risks**:
  - Zero may hide parser bugs that only appear with non-zero/large values.
  - If parser assumes unsigned/non-empty numeric format, this file is minimal but valid; format drift would break tests.
- **Study notes**: Useful to verify handling of “no occupancy yet” scenarios and to contrast with non-zero MBM counters in sibling files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_00/mbm_local_bytes`

- **Purpose**: Fixture for local memory bandwidth monitoring (`mbm_local_bytes`) in bytes.
- **Important symbol/config**: Metric key is `mbm_local_bytes`; sampled value is `68464512`.
- **Dependencies**: Same mocked `resctrl` file-schema dependency; parser must interpret decimal integer text as byte count.
- **Integration role**: Supplies a realistic non-zero MBM local counter for test conversion/aggregation logic.
- **Risks**:
  - Hardcoded snapshot may become semantically inconsistent if related fixtures are edited independently.
  - No explicit unit metadata in-file; unit is implied by filename (`_bytes`), so name parsing is critical.
- **Study notes**: Should be checked together with `mbm_total_bytes` for sanity relations (`local <= total`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_00/mbm_total_bytes`

- **Purpose**: Fixture for total memory bandwidth monitoring (`mbm_total_bytes`) in bytes.
- **Important symbol/config**: Metric key is `mbm_total_bytes`; sampled value is `91061568`.
- **Dependencies**: Consumer must parse plain numeric text from kernel-like monitoring file layout.
- **Integration role**: Complements `mbm_local_bytes` to emulate full MBM dataset for one L3 monitor group (`mon_L3_00`).
- **Risks**:
  - Tests may overfit exact values rather than structure/units.
  - Missing additional time-series/context means only static parsing is validated, not rate evolution.
- **Study notes**: Pairwise comparison with local bytes gives a coherent fixture pattern (total greater than local), suitable for basic consistency checks.


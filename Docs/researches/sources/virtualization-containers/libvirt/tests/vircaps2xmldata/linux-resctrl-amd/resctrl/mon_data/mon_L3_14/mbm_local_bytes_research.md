# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_14/mbm_local_bytes

Source group: `group-030051-7cee33933143`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_14/llc_occupancy`

- **Purpose**: Test fixture value for `resctrl` monitoring (`mon_L3_14`) representing last-level cache occupancy.
- **Important symbols/config**: Filename `llc_occupancy` is the semantic key; content is `0` (counter value as plain text).
- **Dependencies**: Read by libvirt test logic that parses synthetic `resctrl` filesystem trees under `vircaps2xmldata`.
- **Integration role**: Helps validate handling/serialization of cache occupancy metrics in AMD `resctrl` capability/test data.
- **Risks**: Zero value may hide parsing/formatting issues that only appear with non-zero or very large numbers.
- **Study notes**: Compare with sibling monitor groups/files to confirm whether `0` is intentional baseline vs edge-case coverage.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_14/mbm_local_bytes`

- **Purpose**: Fixture for local memory bandwidth monitoring bytes at monitor group `mon_L3_14`.
- **Important symbols/config**: Filename `mbm_local_bytes`; value `5542080` (raw byte counter string).
- **Dependencies**: Consumed by tests that traverse `resctrl/mon_data/*` and map file names to MBM metrics.
- **Integration role**: Provides non-zero local MBM data so output generation can include AMD `resctrl` bandwidth counters.
- **Risks**: If test logic assumes units/conversion incorrectly, raw counter may be misreported without obvious failure unless exact-match assertions exist.
- **Study notes**: Validate relation with `mbm_total_bytes` in same directory (local should not exceed total in normal interpretation).

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_14/mbm_total_bytes`

- **Purpose**: Fixture for total memory bandwidth bytes for monitor group `mon_L3_14`.
- **Important symbols/config**: Filename `mbm_total_bytes`; value `14771264`.
- **Dependencies**: Same parser/test harness path as other `resctrl` monitor files; relies on filesystem-like fixture layout.
- **Integration role**: Complements `mbm_local_bytes` to test multi-metric MBM ingestion and downstream XML/data emission.
- **Risks**: Static counters can become weak regression signals if parser behavior changes but still accepts numeric strings.
- **Study notes**: Pairwise consistency check with `mbm_local_bytes` is useful (`14771264` > `5542080`), suggesting realistic total-vs-local ordering.


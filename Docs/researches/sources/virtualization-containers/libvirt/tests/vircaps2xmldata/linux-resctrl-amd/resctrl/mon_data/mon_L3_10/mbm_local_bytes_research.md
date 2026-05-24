# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_10/mbm_local_bytes

Source group: `group-030049-4b5fc31b391d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_10/llc_occupancy`

- **Purpose**: Fixture value for AMD `resctrl` L3 monitoring group `mon_L3_10`, representing LLC occupancy.
- **Important symbols/config**: Raw scalar `0` (newline-terminated), matching `L3_MON` feature name `llc_occupancy`.
- **Dependencies**: Interpreted together with sibling files in the same directory (`mbm_local_bytes`, `mbm_total_bytes`) and enabled monitor features under `resctrl/info/L3_MON/mon_features`.
- **Integration role**: Acts as deterministic test input in `libvirt/tests/vircaps2xmldata` for parsing/serializing resctrl monitor data.
- **Risks**: Zero occupancy with non-zero MBM counters is valid but edge-casey; tests must avoid assuming occupancy and MBM always correlate.
- **Study notes**: Several sibling monitor groups also use `0` here, so this fixture set intentionally covers “no LLC occupancy” paths.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_10/mbm_local_bytes`

- **Purpose**: Fixture for local memory bandwidth metric for monitor group `mon_L3_10`.
- **Important symbols/config**: Raw value `7518080` bytes, aligned with `L3_MON` feature `mbm_local_bytes`.
- **Dependencies**: Semantic pair with `mbm_total_bytes`; parser must treat values as numeric byte counters from sysfs-like text files.
- **Integration role**: Provides non-zero local MBM sample for capability/data-path tests in the AMD resctrl fixture.
- **Risks**: If code assumes monotonic runtime counters, static fixture snapshots can mislead; this is a point-in-time value only.
- **Study notes**: This value is relatively low versus some other `mon_L3_*` fixtures, helping test variance across monitor IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_10/mbm_total_bytes`

- **Purpose**: Fixture for total memory bandwidth counter for `mon_L3_10`.
- **Important symbols/config**: Raw value `26067584` bytes, aligned with `L3_MON` feature `mbm_total_bytes`.
- **Dependencies**: Must be interpreted with `mbm_local_bytes` in same directory; here `total >= local` holds.
- **Integration role**: Completes MBM metric set for this monitor group so tests can validate multi-field resctrl ingestion.
- **Risks**: Logic that derives non-local traffic must handle integer arithmetic correctly; here inferred non-local bytes are `18,549,504`.
- **Study notes**: Combination of `llc_occupancy=0`, `mbm_local_bytes>0`, and `mbm_total_bytes>mbm_local_bytes` is useful for testing decoupled metric behavior.


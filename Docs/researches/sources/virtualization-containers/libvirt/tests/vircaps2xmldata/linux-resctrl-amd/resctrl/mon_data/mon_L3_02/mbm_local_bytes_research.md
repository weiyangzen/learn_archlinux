# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_02/mbm_local_bytes

Source group: `group-030045-6191bfe1664b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_02/llc_occupancy`

- **Purpose**: Fixture value for resctrl L3 monitoring (`mon_L3_02`) in libvirt test data; simulates kernel-provided LLC occupancy counter.
- **Important symbol/config**: `llc_occupancy = 622592` (raw integer, newline-terminated).
- **Dependencies**: Consumed by libvirt test logic that reads a filesystem-shaped resctrl snapshot under `tests/vircaps2xmldata/...`.
- **Integration role**: Helps validate parsing/translation of cache-monitoring counters for AMD resctrl scenarios during `vircaps2xml`-related tests.
- **Risks**: Unit semantics can vary by kernel/docs interpretation; tests may become brittle if parser assumes different units/scale.
- **Study notes**: Treat as opaque fixture input first; confirm expected unit handling in adjacent expected-output files or parser code before drawing performance meaning.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_02/mbm_local_bytes`

- **Purpose**: Fixture for local memory bandwidth monitoring counter in bytes.
- **Important symbol/config**: `mbm_local_bytes = 93719616`.
- **Dependencies**: Same resctrl fixture tree; parsed with sibling MBM/LLC files for the same monitor group.
- **Integration role**: Exercises libvirt’s ingestion of MBM-local values from resctrl test snapshots.
- **Risks**: Counter wrap/reset behavior is not represented in a single static value; parser assumptions about monotonicity may be untested here.
- **Study notes**: Cross-check against `mbm_total_bytes`; local should not exceed total for coherent fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_02/mbm_total_bytes`

- **Purpose**: Fixture for total memory bandwidth counter in bytes for the same monitor group.
- **Important symbol/config**: `mbm_total_bytes = 122794496`.
- **Dependencies**: Parsed alongside `mbm_local_bytes`/`llc_occupancy` in resctrl monitor data tests.
- **Integration role**: Validates handling of total-bandwidth metric and relationships across MBM counters.
- **Risks**: Static fixtures do not cover temporal sampling effects; architecture/kernel differences in counter behavior may not be captured.
- **Study notes**: Internal consistency check passes (`total > local`; implied non-local component `29074880`). Use this relation when reviewing parser/normalization logic.


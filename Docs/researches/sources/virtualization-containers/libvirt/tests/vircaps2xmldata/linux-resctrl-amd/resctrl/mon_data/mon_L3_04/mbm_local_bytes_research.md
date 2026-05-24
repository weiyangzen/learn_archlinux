# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_04/mbm_local_bytes

Source group: `group-030046-881b455bdeb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_04/llc_occupancy](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_04/llc_occupancy)

- Purpose: Fixture scalar for AMD resctrl monitoring group `mon_L3_04`, representing L3 cache occupancy metric data.
- Important symbols/configuration: Filename key `llc_occupancy`; value is `4440064` (single-line integer, no inline unit metadata).
- Dependencies: Relies on resctrl pseudo-fs fixture layout (`mon_data/mon_L3_XX/<metric>`) and feature declaration in `info/L3_MON/mon_features`.
- Integration role: Contributes one monitor sample used by `vircaps2xmldata` resctrl test data; aligns with expected capability exposure of `llc_occupancy`.
- Risks: Bare integer format is schema-light (unit/epoch not encoded); fragile if kernel/file naming conventions or parser expectations change.
- Study notes: In sibling `mon_L3_*` fixtures, this is a non-zero occupancy sample and larger than other non-zero occupancy entries, useful for non-trivial-path validation.

## FILE: [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_04/mbm_local_bytes](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_04/mbm_local_bytes)

- Purpose: Fixture scalar for local memory bandwidth monitoring value for `mon_L3_04`.
- Important symbols/configuration: Filename key `mbm_local_bytes`; value `23712448`.
- Dependencies: Same resctrl monitor directory contract; semantically tied to AMD monitor features including `mbm_local_bytes` and `mbm_local_bytes_config`.
- Integration role: Supplies local-bandwidth side of the MBM pair in the test fixture, enabling capabilities/test paths that expect MBM data presence.
- Risks: No embedded provenance/timestamp; static value may hide behavior issues that only appear with changing counters.
- Study notes: Value is lower than paired `mbm_total_bytes` in the same group, consistent with expected `local <= total` relationship.

## FILE: [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_04/mbm_total_bytes](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_04/mbm_total_bytes)

- Purpose: Fixture scalar for total memory bandwidth monitoring value for `mon_L3_04`.
- Important symbols/configuration: Filename key `mbm_total_bytes`; value `30155648`.
- Dependencies: Depends on the same resctrl fixture schema and `L3_MON` feature declarations (`mbm_total_bytes`, plus AMD config feature variant).
- Integration role: Completes MBM metric coverage for this monitor group so test consumers can validate total-bandwidth-related capability/data handling.
- Risks: Single snapshot can’t validate monotonicity, wraparound, or sampling-window logic; parser bugs may pass despite realistic dynamic cases not being exercised.
- Study notes: Paired with `mbm_local_bytes`, implies a non-local component (`30155648 - 23712448 = 6443200`) within this synthetic sample.


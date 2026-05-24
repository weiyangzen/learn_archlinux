# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_12/mbm_local_bytes

Source group: `group-030050-4a24129d0bd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_12/llc_occupancy`

- **Purpose**: Test-fixture value for resctrl monitoring data, specifically LLC occupancy for monitor group `mon_L3_12`.
- **Important symbols/config**: File name is the key (`llc_occupancy`); content is `0` (single scalar sample).
- **Dependencies**: Consumed by libvirt test logic under `vircaps2xmldata` that reads mock/sysfs-like resctrl files.
- **Integration role**: Provides the cache-occupancy input used when validating parsing/serialization behavior for AMD resctrl capabilities/data.
- **Risks**: A hardcoded zero may hide edge behavior (e.g., non-zero parsing/formatting paths), and may not reflect realistic runtime counters.
- **Study notes**: Compare with sibling monitor groups/files to confirm whether `0` is intentional baseline coverage or missing richer test data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_12/mbm_local_bytes`

- **Purpose**: Fixture for local memory bandwidth monitoring value (bytes) for `mon_L3_12`.
- **Important symbols/config**: File name encodes metric (`mbm_local_bytes`); value is `7036608`.
- **Dependencies**: Read by the same resctrl test pipeline that ingests monitor-group metric files.
- **Integration role**: Supplies one half of MBM validation input (local component), likely checked alongside total bytes.
- **Risks**: If assertions depend on exact numeric literals, tests can become brittle when fixture conventions change; unit assumptions must stay aligned (`bytes` per name).
- **Study notes**: Verify how this value is transformed in expected XML/test outputs and whether arithmetic relationships are validated.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mon_data/mon_L3_12/mbm_total_bytes`

- **Purpose**: Fixture for total memory bandwidth monitoring value (bytes) for `mon_L3_12`.
- **Important symbols/config**: Metric key is `mbm_total_bytes`; value is `17362624`.
- **Dependencies**: Same resctrl mock filesystem reader path in libvirt tests.
- **Integration role**: Complements `mbm_local_bytes` to exercise full MBM metric handling in capability/data conversion tests.
- **Risks**: Potential inconsistency risk if tests implicitly assume relationships between local vs total but fixtures are updated independently.
- **Study notes**: Check expected-output fixtures for this group to confirm whether total/local are validated independently or comparatively.


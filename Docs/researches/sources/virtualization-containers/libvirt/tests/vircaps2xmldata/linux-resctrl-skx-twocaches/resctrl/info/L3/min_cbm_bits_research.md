# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/resctrl/info/L3/min_cbm_bits

Source group: `group-030871-317c74160573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/resctrl/info/L3/cbm_mask`

- **Purpose:** Fixture value for Linux `resctrl` L3 cache allocation capability mask in a libvirt `vircaps2xml` test dataset.
- **Important symbol/config:** `cbm_mask = 7ff` (hex) indicates 11 contiguous cache-bit positions are representable for L3 CAT in this synthetic SKX profile.
- **Dependencies:** Consumed with sibling `resctrl/info/L3/*` files by test code that parses `resctrl` pseudo-files and maps them into capabilities XML.
- **Integration role:** Helps validate that libvirt correctly reads/serializes cache bitmask constraints for the `linux-resctrl-skx-twocaches` scenario.
- **Risks:** If parser logic assumes decimal or mishandles hex width/normalization, XML output or comparisons may drift; small fixture edits can silently change expected capability semantics.
- **Study notes:** Compare with expected XML for this test case to confirm how `7ff` is rendered and whether bit-count is derived from mask or handled independently.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/resctrl/info/L3/min_cbm_bits`

- **Purpose:** Fixture for minimum allowed contiguous bits in an L3 Class-of-Service bitmask.
- **Important symbol/config:** `min_cbm_bits = 1`, meaning even a single cache bit is valid in this test topology.
- **Dependencies:** Interpreted alongside `cbm_mask` and `num_closids` as part of the same L3 capability set.
- **Integration role:** Verifies libvirt’s capability extraction and XML conversion preserves minimum-allocation granularity from `resctrl`.
- **Risks:** Validation code may incorrectly enforce stricter minima or treat value as string/non-numeric; mismatch can break admission logic or expected test output.
- **Study notes:** Check whether downstream code uses this field only for reporting or also for policy validation in domain tuning paths.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/resctrl/info/L3/num_closids`

- **Purpose:** Fixture declaring available CLOSID count for L3 resource control classes.
- **Important symbol/config:** `num_closids = 16`, representing 16 allocatable classes in this mocked environment.
- **Dependencies:** Parsed with other L3 capability files and reflected in generated capabilities XML.
- **Integration role:** Supports test coverage for class-count handling in `vircaps2xml` conversion, especially capacity/limit reporting.
- **Risks:** Off-by-one handling (`16` classes vs index range `0..15`) can cause incorrect limits; parser assumptions about global vs per-resource CLOSID scope may misrepresent capabilities.
- **Study notes:** Cross-check this fixture against expected XML attributes/elements and any scheduler/tuning code that consumes CLOSID limits.


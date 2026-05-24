# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3/shareable_bits

Source group: `group-030040-4b13be416be8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3/bit_usage`

- **Purpose**: Test fixture for AMD `resctrl` L3 cache bit usage reporting in `vircaps2xml` capability parsing tests.
- **Important symbols/config**: `0=...;2=...;...;14=...` maps cache IDs to 16-char usage strings (`S` repeated), indicating all 16 bits are marked with the same state per listed cache domain.
- **Dependencies & integration role**: Interpreted together with `cbm_mask`, `num_closids`, and related `info/L3/*` files to build/validate libvirt’s internal resctrl capability model and expected XML output.
- **Risks**: Highly synthetic/uniform data can hide parser bugs around mixed states, missing cache IDs, malformed separators, or per-domain variation.
- **Study notes**: Validate parser behavior for semicolon-delimited `id=value` tuples and confirm expected handling of even-numbered cache IDs only.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3/cbm_mask`

- **Purpose**: Provides the L3 Class of Service bitmask limit for the fixture.
- **Important symbols/config**: `ffff` implies a 16-bit mask space (all lower 16 bits available).
- **Dependencies & integration role**: Bounds valid cache allocation masks; should align with `bit_usage` width and influence generated capability fields.
- **Risks**: Hex parsing edge cases (case, width) or mismatch with `min_cbm_bits`/`sparse_masks` logic.
- **Study notes**: Check that libvirt preserves mask width semantics and does not truncate/expand unexpectedly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3/min_cbm_bits`

- **Purpose**: Fixture for minimum number of contiguous bits required in a CBM.
- **Important symbols/config**: `0` (unusual/relaxed value compared to many real platforms).
- **Dependencies & integration role**: Affects validation rules for acceptable cache masks in capability interpretation.
- **Risks**: Zero may bypass constraints and mask validation paths; could under-test realistic enforcement behavior.
- **Study notes**: Confirm whether parser treats `0` as literal capability, sentinel, or fallback case.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3/num_closids`

- **Purpose**: Declares available CLOS IDs for L3 resource control.
- **Important symbols/config**: `16` indicates 16 allocation classes.
- **Dependencies & integration role**: Used with mask/capability data to form schedulable resource-control limits in produced caps XML.
- **Risks**: Off-by-one interpretation (`count` vs max ID) can cause allocation/capacity misreporting.
- **Study notes**: Verify expected mapping between `num_closids=16` and valid ID range in consuming code/tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3/shareable_bits`

- **Purpose**: Fixture for indicating shareable cache bits.
- **Important symbols/config**: `0` means no bits flagged as shareable.
- **Dependencies & integration role**: Combined with `bit_usage` and mask capabilities to describe sharing policy in L3 cache control.
- **Risks**: If code assumes nonzero shareable bits, this can expose/default-path behavior; conversely, it may miss mixed-shareability cases.
- **Study notes**: Useful baseline for “no shareable capacity” branch coverage.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/L3/sparse_masks`

- **Purpose**: Indicates whether non-contiguous (sparse) CBM masks are allowed.
- **Important symbols/config**: `1` means sparse masks are supported.
- **Dependencies & integration role**: Interacts with `min_cbm_bits` and `cbm_mask` in mask-validation and capability export logic.
- **Risks**: Combination of `sparse_masks=1` and `min_cbm_bits=0` may be permissive enough to skip stricter contiguous-mask logic.
- **Study notes**: Good fixture to ensure libvirt correctly exposes sparse-mask capability and does not force contiguity when not required.


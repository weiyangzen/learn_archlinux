# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/info/L3CODE/min_cbm_bits

Source group: `group-030508-cc54f1b1846a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/info/L3CODE/cbm_mask`

- **Purpose**: Fixture input for Linux `resctrl` **L3CODE** capability; provides the allowed cache bitmask domain used by libvirt capability parsing tests.
- **Important symbols/configuration**: `fffff` (hex mask). In this fixture, it matches `L3DATA/cbm_mask`, indicating symmetric code/data mask width under CDP.
- **Dependencies**: Interpreted together with:
  - `.../L3CODE/min_cbm_bits`
  - `.../L3CODE/num_closids`
  - `resctrl/schemata` entries like `L3CODE:0=ff003;1=f00ff` (values must fit mask constraints).
- **Integration role**: Helps `vircaps2xml` test paths model a host exposing L3 Code CAT controls in CDP mode.
- **Risks**: If parser/validator handling of hex width or mask bounds changes, fixture-derived expected XML may drift. Also easy to misread as decimal/text if newline trimming is buggy.
- **Study notes**: Compare with sibling `L3DATA` and `schemata` to understand how capability bounds constrain per-CLOS assignments.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/info/L3CODE/min_cbm_bits`

- **Purpose**: Declares minimum cache-bit granularity for valid L3CODE CBMs in the fixture.
- **Important symbols/configuration**: `1` (minimum required bits).
- **Dependencies**: Works with `cbm_mask=fffff` and `schemata` masks; together they define what allocations are considered valid in test input.
- **Integration role**: Ensures capability export includes minimal CBM constraint for L3CODE when CDP is enabled.
- **Risks**: Very permissive value (`1`) may not stress stricter validation paths; can hide bugs that appear with larger minima.
- **Study notes**: Cross-check whether other fixtures use higher `min_cbm_bits` to cover rejection/edge behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/info/L3CODE/num_closids`

- **Purpose**: Fixture value for number of available CLOS IDs for L3CODE resource control.
- **Important symbols/configuration**: `8` (max class-of-service identifiers).
- **Dependencies**: Relevant to `schemata` class assignments and any libvirt logic that enumerates/limits CLOS-based allocations.
- **Integration role**: Contributes capacity metadata in capability translation for CDP-aware resctrl hosts.
- **Risks**: Limited count may not exercise high-CLOS scaling behavior; mismatch with generated test allocations could cause failures if assumptions change.
- **Study notes**: Review alongside manual resource fixture (`manualres/schemata`) to see how explicit allocations are represented under this CLOS budget.


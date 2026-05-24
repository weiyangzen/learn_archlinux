# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/schemata

Source group: `group-030507-7b82239f7d7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/schemata`

**Purpose**
- Test fixture content representing a Linux `resctrl` `schemata` file with **Code/Data Prioritization (CDP)** enabled for L3 cache allocation.
- Used by libvirt test data (`vircaps2xml`) to validate capability parsing/serialization behavior.

**Important symbols / configuration**
- `L3DATA:0=fffff;1=fc000`
- `L3CODE:0=ff003;1=f00ff`
- `L3DATA` and `L3CODE` are CDP-specific schema keys.
- `0` and `1` appear to be cache/resource domain IDs.
- Values are hex cache bitmasks (CBMs) per domain.

**Dependencies**
- Depends on Linux `resctrl` schemata syntax and semantics (CAT/CDP style entries).
- Consumed by libvirt test logic that reads fixture files and maps host cache allocation capabilities to XML output.

**Integration role**
- Acts as deterministic input in a repository test scenario (`linux-resctrl-cdp`) to ensure CDP-aware handling is correct.
- Complements other fixture files under the same test directory to simulate host capability state.

**Risks / edge considerations**
- Formatting-sensitive: parsers may break on delimiter/whitespace differences.
- Bitmask width assumptions can vary by platform; fixture may encode a specific expected width/shape.
- If kernel/interface conventions evolve, fixture realism may drift from current host behavior.

**Study notes**
- Compare this file with non-CDP schemata fixtures to isolate CDP parsing differences.
- Trace where `L3DATA`/`L3CODE` keys are interpreted in test code to confirm expected XML mapping and domain handling.


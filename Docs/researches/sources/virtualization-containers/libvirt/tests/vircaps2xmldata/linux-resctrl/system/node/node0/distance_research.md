# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/node/node0/distance

Source group: `group-030968-0fd6779266d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/node/node0/cpulist`

- **Purpose**: Test fixture value representing CPUs assigned to NUMA node 0 in a sysfs-like tree.
- **Important symbols/config**: `0-5` (inclusive CPU range; six CPUs total).
- **Dependencies**: Consumed by libvirt test logic that parses Linux node CPU topology (`vircaps2xml` path).
- **Integration role**: Cross-checks with `cpumap` for consistency of node CPU membership.
- **Risks**:
  - Parser edge cases around range syntax (`a-b`), whitespace/newline handling.
  - Drift risk if related fixtures (`cpumap`) are changed without matching this range.
- **Study notes**: Verify expected XML/test output reflects CPUs `0,1,2,3,4,5`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/node/node0/cpumap`

- **Purpose**: Bitmap-form CPU membership fixture for node 0.
- **Important symbols/config**: `03f` (hex bitmask; `0x3f` => bits 0–5 set).
- **Dependencies**: Parsed by code paths that consume `cpumap` format from Linux node sysfs data.
- **Integration role**: Should semantically match `cpulist` (`0-5`), providing alternate representation coverage.
- **Risks**:
  - Endianness/bit-order interpretation bugs in parser.
  - Hex width/padding assumptions (short mask forms like `03f`) may expose formatting bugs.
- **Study notes**: Good fixture for validating list-vs-mask normalization logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/node/node0/distance`

- **Purpose**: NUMA distance row fixture for node 0.
- **Important symbols/config**: `10 21` (typically local distance first, then remote node distance).
- **Dependencies**: Used by topology parsing that builds NUMA distance matrices in capability XML output.
- **Integration role**: Provides non-uniform distance data to ensure parser/export keeps node locality information.
- **Risks**:
  - Ambiguity if consumer assumes fixed node count/order without validating token count.
  - Numeric parsing/spacing sensitivity (single-line, space-separated values).
- **Study notes**: `10` commonly denotes local access; `21` indicates higher remote cost, useful for asymmetry checks.


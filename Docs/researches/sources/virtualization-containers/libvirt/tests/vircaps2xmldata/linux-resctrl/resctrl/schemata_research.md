# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/schemata

Source group: `group-030889-72e4c12eb37a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/resctrl/schemata`

**Purpose**
- This is a test fixture snippet for Linux `resctrl` schemata content used by libvirt capability/conversion tests (`vircaps2xml` data path).

**Important symbols / configuration**
- `L3:0=1ff00;1=1ff0f`
- `L3` indicates LLC (last-level cache) allocation schemata (CAT-style mask entries).
- `0=1ff00` and `1=1ff0f` are per-domain (or per-cache-id) bitmask assignments in hex-like form.
- `;` separates multiple domain mappings on the same resource line.

**Dependencies**
- Parsed by libvirt test code that reads `resctrl/schemata` fixtures.
- Semantics depend on Linux `resctrl` filesystem format and cache-allocation mask rules.

**Integration role**
- Provides deterministic input so libvirt can validate parsing/serialization of cache resource control data into capability XML output.

**Risks / edge cases**
- Mask validity is hardware-dependent in real systems; as a fixture, values may be syntactically valid but not universally meaningful.
- Parsing logic must handle delimiters correctly (`:`, `=`, `;`) and multiple domain entries on one line.
- If kernel format evolves, fixture may become stale versus real `resctrl` output.

**Study notes**
- Compare with other fixture files in the same test tree to infer expected XML mapping.
- Verify whether libvirt normalizes mask case/width or preserves raw text for round-trip tests.


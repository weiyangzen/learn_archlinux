# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/resctrl/schemata

Source group: `group-030870-b14264dfce26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/resctrl/schemata`

**Purpose**
- Test fixture content for a `resctrl/schemata` file in libvirt’s `vircaps2xml` test data.
- Encodes an L3 CAT allocation example for a Skylake-like (`skx`) two-cache setup.

**Important symbols/configuration**
- `L3:0=0f0;1=7ff`
- `L3` indicates last-level cache control schema.
- `0=0f0` and `1=7ff` look like per-cache-ID bitmasks (cache IDs `0` and `1`).

**Dependencies**
- Linux `resctrl` filesystem schema format.
- libvirt test parser logic that reads `resctrl/schemata` while generating capabilities XML.
- Implicitly tied to platform cache-mask constraints (mask width/valid bits).

**Integration role**
- Acts as deterministic input in `vircaps2xml` tests, validating that libvirt recognizes and serializes L3 cache allocation data from `resctrl` fixtures.

**Risks / edge cases**
- Very environment-specific syntax: if parser assumptions change (delimiter, hex format, mask width), fixture may become stale.
- Mask validity is hardware-dependent; test robustness relies on parser behavior, not real kernel validation.
- Single-line minimal fixture may not cover malformed entries, spacing variants, or multi-resource schemata interactions.

**Study notes**
- Compare with sibling fixtures in the same test tree to infer expected XML output mapping.
- Verify how libvirt interprets cache IDs and CAT masks (raw passthrough vs normalized formatting).
- Useful anchor for understanding libvirt’s `resctrl` capability ingestion path with multi-cache topologies.


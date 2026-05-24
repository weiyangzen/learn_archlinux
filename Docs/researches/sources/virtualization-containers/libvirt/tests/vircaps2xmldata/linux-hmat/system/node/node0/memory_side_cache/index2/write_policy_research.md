# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/memory_side_cache/index2/write_policy

Source group: `group-030032-74a0b2cf58be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/memory_side_cache/index2/indexing`
- **Purpose**: Fixture value for the `indexing` attribute of memory-side cache `index2` in a synthetic Linux HMAT/sysfs tree used by libvirt tests.
- **Important symbol/config**: Raw value is `1` (numeric enum-like field, meaning depends on kernel/sysfs definition).
- **Dependencies**: Consumed by libvirt test code that reads this directory tree and converts capabilities to XML (`vircaps2xmldata` path).
- **Integration role**: Helps validate that libvirt preserves/parses cache indexing policy metadata for NUMA node `node0`.
- **Risks**: Enum interpretation can drift if kernel ABI docs change; test may silently validate wrong semantics if mapping is assumed incorrectly.
- **Study notes**: Cross-check numeric mapping against kernel documentation for `memory_side_cache/*/indexing` and expected XML in the same test suite.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/memory_side_cache/index2/line_size`
- **Purpose**: Provides cache line size datum for memory-side cache `index2`.
- **Important symbol/config**: Value `16` (likely bytes, but unit is not stated in-file).
- **Dependencies**: Parsed together with other cache attributes (`size`, `write_policy`, `indexing`) by the caps-to-XML test path.
- **Integration role**: Contributes to emitted cache geometry in generated capabilities XML for HMAT scenarios.
- **Risks**: Unit assumptions (bytes vs other) are external; invalid expectations if parser/test assumes a different unit convention.
- **Study notes**: Confirm unit from kernel sysfs docs and verify downstream XML field uses same unit without implicit conversion bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/memory_side_cache/index2/size`
- **Purpose**: Declares total size for memory-side cache `index2` in the fixture.
- **Important symbol/config**: Value `131072` (commonly interpreted as bytes in cache sysfs contexts, i.e., 128 KiB, but file itself is unitless).
- **Dependencies**: Used by libvirt test parsing logic with sibling cache properties in this directory.
- **Integration role**: Drives expected cache capacity representation in the vircaps XML conversion test.
- **Risks**: Potential mismatch if parser expects different scale/unit; numeric-only fixture gives no self-describing metadata.
- **Study notes**: Validate how libvirt formats this value in XML and whether test asserts normalized units.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/memory_side_cache/index2/write_policy`
- **Purpose**: Fixture value for memory-side cache write policy at `index2`.
- **Important symbol/config**: Raw value `1` (enum-like; concrete policy label is external to this file).
- **Dependencies**: Interpreted by libvirt’s Linux capabilities reader during HMAT test conversion.
- **Integration role**: Ensures write-policy metadata is propagated into capabilities output for NUMA/cache topology modeling.
- **Risks**: Hard-coded enum values are brittle if kernel definitions evolve; wrong mapping can produce semantically incorrect XML while tests still pass if expectations mirror same assumption.
- **Study notes**: Trace parser enum table in libvirt source and compare with kernel/sysfs documentation for `write_policy`.


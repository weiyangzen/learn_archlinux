# Research: sources/virtualization-containers/libvirt/tests/virstorageutildata/gluster-parse-multivol-native.xml

Source group: `group-032263-52a1aec52c43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gluster-parse-basic-native.xml`
- **Purpose**: Expected parsed output in libvirt “native” source format for a single Gluster volume.
- **Important symbols/configuration**: `<host name='testhost'/>`, `<dir path='/'/>`, `<name>vol0</name>`.
- **Dependencies**: Consumed by libvirt storage test logic that compares parser output against golden XML fixtures.
- **Integration role**: Validates transformation from Gluster CLI volume metadata into libvirt native source representation.
- **Risks**: Hardcoded host/volume names make fixture sensitive to parser normalization changes; assumes root dir path convention (`/`) in native mode.
- **Study notes**: Compare directly with `gluster-parse-basic-netfs.xml` to understand native-vs-netfs mapping rules.

### `gluster-parse-basic-netfs.xml`
- **Purpose**: Expected parsed output in netfs-style source format for the same single Gluster volume case.
- **Important symbols/configuration**: `<dir path='vol0'/>` and `<format type='glusterfs'/>` are key differences from native fixture.
- **Dependencies**: Same test harness path; acts as golden output for netfs conversion branch.
- **Integration role**: Confirms parser emits netfs-compatible source descriptors for Gluster-backed storage pools.
- **Risks**: If parser changes path semantics (`/` vs volume name), this fixture will fail; tightly coupled to format tag value `glusterfs`.
- **Study notes**: The volume name is encoded into `dir path` here instead of `<name>` element used by native output.

### `gluster-parse-basic-src.xml`
- **Purpose**: Input fixture simulating `gluster volume info --xml` style output for one replicated volume.
- **Important symbols/configuration**: `<opRet>0</opRet>`, `<volumes><count>1</count>`, `<name>vol0</name>`, `<typeStr>Replicate</typeStr>`, brick entries, and options list.
- **Dependencies**: Parser under test must tolerate Gluster-specific schema, including mixed content in `<brick>` elements.
- **Integration role**: Source-of-truth input used to derive both basic native and netfs expected outputs.
- **Risks**: Mixed text + child nodes inside `<brick>` can break brittle XML parsing; includes many fields not needed for minimal mapping, so parser may over-couple unintentionally.
- **Study notes**: Only a subset (host/volume identity) appears to flow into expected outputs; this fixture also checks parser resilience to richer metadata.

### `gluster-parse-multivol-native.xml`
- **Purpose**: Expected native-format output for multiple discovered Gluster volumes.
- **Important symbols/configuration**: Three `<source>` entries with `<name>` values `aaa`, `test`, `test1`; each uses `<dir path='/'/>` and same host.
- **Dependencies**: Multi-volume enumeration logic in the same parser/test suite.
- **Integration role**: Verifies parser emits one native source entry per volume and preserves ordering from input fixture.
- **Risks**: Order sensitivity may cause failures if parser sorts volumes differently; repeated host assumption may hide multi-host edge cases.
- **Study notes**: Useful for confirming deterministic list output behavior, not just single-record correctness.

### `gluster-parse-multivol-netfs.xml`
- **Purpose**: Expected netfs-format output for multiple volumes.
- **Important symbols/configuration**: Three `<source>` entries where `<dir path>` equals volume names and `<format type='glusterfs'/>` is present on each.
- **Dependencies**: Netfs conversion path plus iteration over all parsed volumes.
- **Integration role**: Complements multivol native fixture to validate alternate output mode at scale >1 volume.
- **Risks**: Any deduplication/filtering bug would drop entries; format-tag regressions fail all entries.
- **Study notes**: Strong signal that netfs mapping is per-volume and does not depend on runtime status (`Created` vs `Started`).

### `gluster-parse-multivol-src.xml`
- **Purpose**: Multi-volume Gluster XML input fixture for parser tests; explicitly noted as truncated.
- **Important symbols/configuration**: `<count>3</count>` with volumes `aaa`, `test`, `test1`; varying statuses (`Created`/`Started`), missing some fields in last volume.
- **Dependencies**: Parser must handle partial/truncated-but-parseable records and optional fields.
- **Integration role**: Drives generation of both multivol native and netfs expected outputs, exercising enumeration and robustness.
- **Risks**: Truncation comment indicates intentional incompleteness; fragile parsers may assume full volume schema and fail on missing elements.
- **Study notes**: Good fixture for testing graceful degradation: parser should still extract names/count despite reduced metadata richness.


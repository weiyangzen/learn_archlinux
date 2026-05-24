# Research: sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-luks-encopts-backing.json

Source group: `group-029747-b287c508c551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/luks-encopts.json`
- **Purpose:** Expected QEMU block graph JSON for creating a LUKS-encrypted image with explicit crypto options.
- **Important symbols/config:** `protocol.driver=file`, `filename=/var/lib/libvirt/images/i.img`; `format.driver=luks`; `key-secret`, `cipher-alg=serpent-256`, `cipher-mode=cbc`, `hash-alg=sha256`, `ivgen-*`.
- **Dependencies:** QEMU block drivers `file` + `luks`; secret alias wiring (`*-encalias`).
- **Integration role:** Golden output fixture for libvirt image-create translation tests.
- **Risks:** Tight coupling to exact JSON key names and algorithm strings; any upstream naming change breaks test.
- **Study notes:** `format.file` references node name token, not path, validating node-link wiring.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/luks-encopts.xml`
- **Purpose:** Input domain-disk XML expressing LUKS encryption with full cipher/ivgen parameters.
- **Important symbols/config:** `<encryption format='luks'>`, `<secret uuid='f52a81b2-...'>`, `<cipher name='serpent' size='256' mode='cbc' hash='sha256'/>`, `<ivgen name='plain64' hash='sha256'/>`.
- **Dependencies:** Libvirt disk XML parser; secret lookup by UUID; private node-name metadata.
- **Integration role:** Source fixture paired with `luks-encopts.json` for XML→QEMU JSON mapping validation.
- **Risks:** UUID and private node names are synthetic but must remain deterministic for expected output.
- **Study notes:** `<driver type='raw'/>` + encryption maps to LUKS format node in JSON.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/luks-noopts.json`
- **Purpose:** Expected JSON for LUKS image creation using defaults (no explicit cipher/ivgen/hash).
- **Important symbols/config:** `format.driver=luks`, `key-secret`, no optional crypto fields.
- **Dependencies:** QEMU defaults for LUKS crypto parameters.
- **Integration role:** Verifies omission behavior: minimal encryption config still emits valid LUKS format.
- **Risks:** If default parameter expansion behavior changes, fixture may drift.
- **Study notes:** Useful contrast with `luks-encopts.*` to test optional field handling.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/luks-noopts.xml`
- **Purpose:** XML input for minimal LUKS encryption declaration.
- **Important symbols/config:** `<encryption format='luks'><secret .../></encryption>` only.
- **Dependencies:** Libvirt encryption parsing + secret resolution.
- **Integration role:** Paired input for default-crypto-path coverage.
- **Risks:** Secret type fixed as `passphrase`; alternative secret types not covered here.
- **Study notes:** Ensures parser does not require cipher/ivgen child elements.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/network-gluster-qcow2.json`
- **Purpose:** Expected JSON for qcow2 image over Gluster network storage.
- **Important symbols/config:** `protocol.driver=gluster`; `location.volume/path`; multi-host server list with `type=inet`; `format.driver=qcow2`.
- **Dependencies:** QEMU `gluster` + `qcow2` drivers.
- **Integration role:** Validates network source host-list translation and protocol-specific location fields.
- **Risks:** Host ordering likely significant in golden comparison.
- **Study notes:** Distinguishes Gluster schema (`volume`+`path`) from other network drivers.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/network-gluster-qcow2.xml`
- **Purpose:** XML input for qcow2 disk on Gluster network backend.
- **Important symbols/config:** `type='network'`, `protocol='gluster'`, `name='asdf/i.qcow2'`, two `<host>` entries.
- **Dependencies:** Libvirt network disk parser; QEMU Gluster backend semantics.
- **Integration role:** Source fixture for generating `network-gluster-qcow2.json`.
- **Risks:** Composite `name` splitting (`volume/path`) must stay consistent.
- **Study notes:** Private node metadata included even for network sources.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/network-rbd-qcow2.json`
- **Purpose:** Expected JSON for qcow2 over Ceph RBD.
- **Important symbols/config:** `protocol.driver=rbd`; `location.pool/image`; server host list.
- **Dependencies:** QEMU `rbd` + `qcow2`; Ceph-style locator fields.
- **Integration role:** Confirms protocol-specific key mapping differs from gluster/ssh.
- **Risks:** Port-as-string representation may be sensitive to serializer behavior.
- **Study notes:** Good fixture to compare with Gluster: same XML host shape, different JSON location schema.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/network-rbd-qcow2.xml`
- **Purpose:** XML input for qcow2 on RBD network source.
- **Important symbols/config:** `protocol='rbd'`, `name='asdf/i.qcow2'`, two hosts.
- **Dependencies:** Libvirt parser for `network` disk and RBD protocol handling.
- **Integration role:** Paired input for RBD protocol translation tests.
- **Risks:** Ambiguity in parsing `name` into `pool/image` if delimiter rules change.
- **Study notes:** Structurally similar to gluster XML; differentiation is protocol semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/network-ssh-qcow2.json`
- **Purpose:** Expected JSON for qcow2 over SSH transport.
- **Important symbols/config:** `protocol.driver=ssh`; `location.path`; single `server` object; qcow2 format node.
- **Dependencies:** QEMU SSH block driver.
- **Integration role:** Covers single-host network mapping path (object vs array handling).
- **Risks:** Server structure differs from multi-host cases; conversion logic must branch correctly.
- **Study notes:** Validates SSH uses `path` field without volume/pool semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/network-ssh-qcow2.xml`
- **Purpose:** XML input for SSH-backed network qcow2 disk.
- **Important symbols/config:** `protocol='ssh'`, one `<host>`, `name='asdf/i.qcow2'`.
- **Dependencies:** Libvirt network disk XML + SSH protocol support.
- **Integration role:** Input fixture for single-host network conversion test.
- **Risks:** If parser normalizes single host into list differently, expected JSON may mismatch.
- **Study notes:** Useful edge case versus dual-host gluster/rbd fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-luks.json`
- **Purpose:** Expected JSON for qcow2 image with backing file declared as `luks`.
- **Important symbols/config:** `backing-file=/var/lib/libvirt/images/i.img`; `backing-fmt=luks`.
- **Dependencies:** QEMU qcow2 backing chain options.
- **Integration role:** Validates backing format propagation into create options.
- **Risks:** Backing encryption metadata is only format tag here; no secret linkage tested.
- **Study notes:** Tests whether libvirt forwards non-raw backing format string.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-luks.xml`
- **Purpose:** XML source for qcow2 creation where backing metadata is not explicit in XML snippet.
- **Important symbols/config:** Basic qcow2 file source + private node names; no `<backingStore>` shown.
- **Dependencies:** External test harness likely injects/create args beyond disk XML.
- **Integration role:** Confirms image-create path can derive backing options from context not encoded directly here.
- **Risks:** Hidden test-context dependency makes fixture less self-describing.
- **Study notes:** Contrast with JSON reveals expected output may include parameters absent in visible XML.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-qcow2-slice.json`
- **Purpose:** Expected JSON for qcow2 with sliced backing source encoded as inline `json:` URI.
- **Important symbols/config:** `backing-file="json:{...raw offset=1234 size=5768 ...}"`; `backing-fmt=qcow2`.
- **Dependencies:** QEMU support for `json:`-encoded block graph strings.
- **Integration role:** Exercises nested backing slice serialization.
- **Risks:** Highly brittle string escaping and exact JSON text ordering.
- **Study notes:** Encodes raw slice wrapper around file backend inside backing-file string.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-qcow2-slice.xml`
- **Purpose:** XML input counterpart for sliced qcow2 backing test.
- **Important symbols/config:** Plain qcow2 source, no explicit slice/backing elements in snippet.
- **Dependencies:** Test framework/context for deriving backing slice arguments.
- **Integration role:** Pairs with JSON to validate non-XML-originated create parameters.
- **Risks:** Fixture intent is opaque without surrounding test case code.
- **Study notes:** Another example where expected JSON carries richer state than XML alone.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-qcow2luks.json`
- **Purpose:** Expected qcow2 create JSON with qcow2 backing file.
- **Important symbols/config:** `backing-file=/var/lib/libvirt/images/i.qcow2`; `backing-fmt=qcow2`.
- **Dependencies:** QEMU qcow2 backing chain.
- **Integration role:** Baseline qcow2-on-qcow2 backing test.
- **Risks:** Filename suggests `qcow2luks` but JSON shows only qcow2 backing, so naming can confuse readers.
- **Study notes:** Check related test name for intended meaning (possibly backing image itself may be encrypted elsewhere).

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-qcow2luks.xml`
- **Purpose:** XML source fixture for previous qcow2 backing case.
- **Important symbols/config:** Minimal qcow2 disk source with private node metadata.
- **Dependencies:** Libvirt XML parser + test harness-side create options.
- **Integration role:** Input half of mapping test.
- **Risks:** File-name intent vs XML content mismatch can obscure scenario.
- **Study notes:** Requires reading paired JSON/tests to understand actual backing semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-raw-nbd.json`
- **Purpose:** Expected JSON for qcow2 with remote NBD raw backing.
- **Important symbols/config:** `backing-file=nbd://example.com:1234`; `backing-fmt=raw`.
- **Dependencies:** QEMU NBD URI parsing in qcow2 backing options.
- **Integration role:** Validates network URI passthrough for backing-file.
- **Risks:** URI normalization differences could break exact-match tests.
- **Study notes:** Captures non-file backing path case.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-raw-nbd.xml`
- **Purpose:** XML counterpart for NBD raw backing scenario.
- **Important symbols/config:** Basic qcow2 file source only.
- **Dependencies:** External create-option plumbing.
- **Integration role:** Paired fixture for backing URI test.
- **Risks:** Scenario not inferable from XML alone.
- **Study notes:** Confirms this dataset family emphasizes expected JSON more than declarative XML.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-raw-slice.json`
- **Purpose:** Expected JSON for qcow2 with raw sliced backing through `json:` descriptor.
- **Important symbols/config:** `offset=9876`, `size=54321`, nested `driver=file` to `/var/lib/libvirt/images/i.img`; `backing-fmt=raw`.
- **Dependencies:** QEMU nested JSON block spec parser.
- **Integration role:** Tests forwarding of raw slice metadata into backing configuration.
- **Risks:** Escaped JSON-in-string is fragile and hard to review.
- **Study notes:** Complements `raw-slice.xml` values (same offset/size numbers).

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-raw-slice.xml`
- **Purpose:** XML input counterpart for raw-slice backing case.
- **Important symbols/config:** Minimal qcow2 disk source (no slice element present).
- **Dependencies:** Test harness enrichment.
- **Integration role:** Input fixture linked to expected complex backing string output.
- **Risks:** Hidden dependencies reduce standalone readability.
- **Study notes:** Need surrounding test code to see where slice data is injected.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-raw.json`
- **Purpose:** Expected JSON for qcow2 with local raw backing file.
- **Important symbols/config:** `backing-file=/var/lib/libvirt/images/i.img`; `backing-fmt=raw`.
- **Dependencies:** QEMU qcow2 backing option handling.
- **Integration role:** Baseline local-file backing case.
- **Risks:** None unusual beyond exact-string matching.
- **Study notes:** Reference case for other backing variants (luks, nbd, slice).

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-backing-raw.xml`
- **Purpose:** XML source fixture paired with raw backing JSON case.
- **Important symbols/config:** Standard qcow2 `<source file=...>` + private nodenames.
- **Dependencies:** Libvirt disk XML parser.
- **Integration role:** Input half of raw backing test.
- **Risks:** Backing intent not explicit in XML.
- **Study notes:** Pattern repeated across backing test fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-luks-encopts-backing.json`
- **Purpose:** Expected JSON for qcow2 image that is both LUKS-encrypted and has qcow2 backing.
- **Important symbols/config:** `encrypt.format=luks` with full cipher/ivgen/hash fields; `backing-file` + `backing-fmt=qcow2`.
- **Dependencies:** QEMU qcow2 encryption subobject support + backing chain options.
- **Integration role:** Combines two option families to catch interaction bugs.
- **Risks:** Multi-feature combinations are regression-prone; field nesting must be exact.
- **Study notes:** Encryption here is qcow2 `encrypt` subobject, not top-level LUKS format node.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-luks-encopts-backing.xml`
- **Purpose:** XML input defining qcow2 disk encryption with explicit options.
- **Important symbols/config:** `<driver type='qcow2'/>` + `<encryption format='luks'>` + cipher/ivgen and secret UUID.
- **Dependencies:** Libvirt qcow2 encryption mapping.
- **Integration role:** Source fixture for combined encryption/backing JSON output.
- **Risks:** XML does not show backing metadata; requires external test context.
- **Study notes:** Same encryption block appears in non-backing variant.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-luks-encopts.json`
- **Purpose:** Expected JSON for qcow2 encryption with explicit LUKS options, no backing.
- **Important symbols/config:** `format.driver=qcow2`; `encrypt.{key-secret,cipher-alg,cipher-mode,hash-alg,ivgen-* ,format=luks}`.
- **Dependencies:** QEMU qcow2 encryption create options.
- **Integration role:** Validates nested `encrypt` option emission from XML encryption stanza.
- **Risks:** Algorithm naming mismatch between libvirt XML and QEMU JSON can regress silently.
- **Study notes:** Core fixture for encryption mapping before adding backing complexity.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-luks-encopts.xml`
- **Purpose:** XML input for previous explicit qcow2+LUKS encryption case.
- **Important symbols/config:** `encryption format='luks'`, secret UUID, serpent/cbc/sha256, ivgen plain64.
- **Dependencies:** Libvirt encryption parsing; secret indirection.
- **Integration role:** Declarative source fixture for `qcow2-luks-encopts.json`.
- **Risks:** Cipher tuple may not be supported in all runtime environments, but as fixture this is static.
- **Study notes:** Mirrors structure of raw-luks XML but with qcow2 driver.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-luks-noopts.json`
- **Purpose:** Expected JSON for qcow2 with minimal LUKS encryption config.
- **Important symbols/config:** `encrypt={key-secret, format=luks}` only.
- **Dependencies:** QEMU defaults for omitted encryption options.
- **Integration role:** Tests default-path handling for nested qcow2 encryption options.
- **Risks:** Default expansion changes may alter generated JSON in future versions.
- **Study notes:** Pair with `qcow2-luks-encopts.json` to validate optional-field suppression.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-luks-noopts.xml`
- **Purpose:** XML input for minimal qcow2+LUKS encryption.
- **Important symbols/config:** `<encryption format='luks'><secret .../></encryption>` no cipher/ivgen tags.
- **Dependencies:** Libvirt secret mapping.
- **Integration role:** Input for testing minimal encryption stanza conversion.
- **Risks:** Does not cover malformed/partial optional encryption child elements.
- **Study notes:** Ensures minimal valid XML produces minimal `encrypt` JSON.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2-slice.xml`
- **Purpose:** XML fixture for qcow2 source with explicit storage slice window.
- **Important symbols/config:** `<slices><slice type='storage' offset='1234' size='5768'/></slices>`.
- **Dependencies:** Libvirt slice parsing and propagation to QEMU descriptors.
- **Integration role:** Drives tests for slicing semantics on qcow2 source.
- **Risks:** Offset/size boundary behavior not explored (only one positive sample).
- **Study notes:** Values match those embedded in `qcow2-backing-qcow2-slice.json`.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2.json`
- **Purpose:** Baseline expected JSON for plain qcow2 file creation.
- **Important symbols/config:** `protocol.driver=file`; `format.driver=qcow2`; no encryption/backing.
- **Dependencies:** QEMU `file` + `qcow2`.
- **Integration role:** Control fixture for default qcow2 path.
- **Risks:** Minimal.
- **Study notes:** Serves as reference when diffing added features (backing/encryption/slice).

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/qcow2.xml`
- **Purpose:** Baseline XML input for plain qcow2 disk.
- **Important symbols/config:** `<driver type='qcow2'/>`, file source, private nodenames.
- **Dependencies:** Core libvirt disk XML parsing.
- **Integration role:** Source fixture for simplest qcow2 JSON output.
- **Risks:** None notable.
- **Study notes:** Foundational fixture reused conceptually by many variants.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/raw-nbd.json`
- **Purpose:** Expected JSON placeholder for raw network NBD case where create graph output is null.
- **Important symbols/config:** `protocol:<null>`, `format:<null>`.
- **Dependencies:** Test harness behavior for unsupported/non-applicable image-create JSON generation.
- **Integration role:** Negative/empty expectation fixture.
- **Risks:** Semantics of `<null>` must be documented in harness; otherwise easy to misread as missing data.
- **Study notes:** Pair with non-empty XML indicates “no create payload expected,” not absent input.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/raw-nbd.xml`
- **Purpose:** XML input for raw disk over NBD network protocol.
- **Important symbols/config:** `type='network'`, `driver type='raw'`, `protocol='nbd'`, host `example.com:1234`.
- **Dependencies:** Libvirt network source parsing for NBD.
- **Integration role:** Input likely used to confirm that some raw-network cases do not generate image-create JSON.
- **Risks:** Divergence between XML richness and null JSON expectation can confuse maintainers.
- **Study notes:** Good candidate to inspect corresponding test assertion logic.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/raw-slice.xml`
- **Purpose:** XML fixture for raw file source with storage slice offset/size.
- **Important symbols/config:** `<driver type='raw'/>`; slice `offset='9876' size='54321'`.
- **Dependencies:** Libvirt slice handling for raw driver.
- **Integration role:** Provides source data for raw slice-related expected outputs (e.g., backing `json:` strings elsewhere).
- **Risks:** No paired JSON in this list, so direct expected mapping is implicit.
- **Study notes:** Offset/size values match `qcow2-backing-raw-slice.json` inner raw descriptor.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/raw.json`
- **Purpose:** Expected JSON for plain raw file image create path.
- **Important symbols/config:** `protocol` uses `file` driver and filename `i.img`; `format:<null>`.
- **Dependencies:** QEMU file protocol only (no format layer for raw).
- **Integration role:** Baseline raw case verifying absence of format node.
- **Risks:** Must distinguish intentional `format:null` from parser failure.
- **Study notes:** Raw creation model is protocol-only in this fixture design.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/imagecreate/raw.xml`
- **Purpose:** Baseline XML for plain raw file disk.
- **Important symbols/config:** `<driver type='raw'/>`, `<source file='/var/lib/libvirt/images/i.img'>`.
- **Dependencies:** Libvirt basic disk XML parsing.
- **Integration role:** Input fixture for `raw.json`.
- **Risks:** None notable.
- **Study notes:** Completes baseline matrix: raw/qcow2, file/network, encrypted/backing/sliced variants.


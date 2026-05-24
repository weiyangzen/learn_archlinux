# Research: sources/virtualization-containers/libvirt/tests/storagevolxml2xmlout/vol-gluster-dir-neg-uid.xml

Source group: `group-029834-0c5cd01486df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `vol-file-backing.xml`
- **Purpose:** Output fixture for a file-backed volume that also carries `<backingStore>`, validating round-trip of layered image metadata.
- **Important symbols/config:** `type='file'`, `target format='raw'`, backing `format='vmdk'`, explicit target/backing permissions, `key` and absolute paths.
- **Dependencies:** libvirt storage volume XML schema/parser, file volume backend handling, backing format enum handling.
- **Integration role:** Extends basic file-volume case with backing metadata to ensure canonical XML includes nested backing permissions/format.
- **Risks:** Odd values (`mode` `00`, owner `744`) and path mismatch style (`/var/lib/virt/...`) can hide normalization bugs or intentional edge handling.
- **Study notes:** Compare against `vol-file.xml` to isolate backing-related serialization deltas.

### `vol-file-iso.xml`
- **Purpose:** Fixture for file volume using ISO format.
- **Important symbols/config:** `format type='iso'`, `capacity==allocation` (1 MiB), minimal fields (no permissions/backing/key).
- **Dependencies:** format-specific handling for file volumes.
- **Integration role:** Validates compact canonical output for ISO images without optional blocks.
- **Risks:** Optional field omission behavior (e.g., absent `<key>`) must remain stable.
- **Study notes:** Useful as a “minimal valid file volume” contrast to richer fixtures.

### `vol-file-naming.xml`
- **Purpose:** Tests escaping/round-trip of special characters in names and paths.
- **Important symbols/config:** `<name>&lt;sparse&gt;.img</name>`, escaped path segment, raw format, permissions with SELinux label.
- **Dependencies:** XML escaping/unescaping and canonical re-escaping logic.
- **Integration role:** Guards against double-escaping or unescaped output regressions.
- **Risks:** Serializer differences can corrupt literal `<`/`>` content.
- **Study notes:** Compare with `vol-file.xml` to see only naming/escaping variance.

### `vol-file.xml`
- **Purpose:** Baseline sparse raw file-volume output fixture.
- **Important symbols/config:** `capacity` large (1 TiB), `allocation=0`, raw format, target permissions + SELinux label.
- **Dependencies:** file volume schema and permissions serialization.
- **Integration role:** Canonical “normal” file case used as comparison anchor for variants.
- **Risks:** Nonstandard permission tuple (`mode 00`, owner `744`) may represent edge normalization expectations.
- **Study notes:** Core reference for file-volume fields expected in output.

### `vol-gluster-dir-neg-uid.xml`
- **Purpose:** Netdir/gluster directory volume fixture with restricted permissions block.
- **Important symbols/config:** `type='netdir'`, path `gluster://...`, `format type='dir'`, permissions only include `mode`.
- **Dependencies:** gluster URI parsing, netdir volume type support.
- **Integration role:** Likely checks omission of invalid/unavailable uid/gid fields (hinted by filename `neg-uid`).
- **Risks:** Inference from filename only; semantic intent depends on unseen input fixture.
- **Study notes:** Compare with `vol-gluster-dir.xml` to isolate permissions-output behavior.

### `vol-gluster-dir.xml`
- **Purpose:** Baseline gluster netdir directory volume output.
- **Important symbols/config:** `type='netdir'`, key `vol/dir`, gluster URI target, `format='dir'`, no permissions block.
- **Dependencies:** network storage volume XML handling.
- **Integration role:** Base case for netdir serialization without ownership/mode data.
- **Risks:** URI canonicalization differences can break strict test comparisons.
- **Study notes:** Pair with `...neg-uid` case for optional permissions behavior.

### `vol-logical-backing.xml`
- **Purpose:** Block/logical volume fixture including backingStore metadata.
- **Important symbols/config:** `type='block'`, `/dev/HostVG/Swap`, full target permissions, backing path `/dev/HostVG/snapshot` with separate permissions.
- **Dependencies:** LVM/block volume XML support and backing serialization for block types.
- **Integration role:** Ensures backingStore is preserved for logical/block outputs.
- **Risks:** Backing semantics for block devices can vary by backend capability.
- **Study notes:** Delta-focused companion to `vol-logical.xml`.

### `vol-logical.xml`
- **Purpose:** Baseline logical/block volume output fixture.
- **Important symbols/config:** block type, stable key UUID-like token, full target permission/SELinux context.
- **Dependencies:** block backend metadata mapping.
- **Integration role:** Reference case for non-file storage volume serialization.
- **Risks:** SELinux context formatting must remain exact for golden tests.
- **Study notes:** Use as control when studying block backing/encryption extensions.

### `vol-luks-cipher.xml`
- **Purpose:** LUKS-encrypted raw file-volume fixture with explicit cipher parameters.
- **Important symbols/config:** `<encryption format='luks'>`, passphrase secret UUID, `<cipher ...>`, `<ivgen ...>`.
- **Dependencies:** secret object wiring, encryption subelement parser/formatter.
- **Integration role:** Validates extended encryption attribute round-trip beyond minimal secret-only form.
- **Risks:** Algorithm fields may be backend/version sensitive; strict formatting order matters in golden tests.
- **Study notes:** Compare with `vol-luks.xml` to isolate optional cipher/ivgen blocks.

### `vol-luks.xml`
- **Purpose:** Minimal LUKS-encrypted raw file-volume fixture.
- **Important symbols/config:** encryption block with only secret UUID.
- **Dependencies:** secret reference serialization.
- **Integration role:** Baseline encrypted volume output case.
- **Risks:** UUID format and secret type must remain stable/canonical.
- **Study notes:** Serves as minimal encryption schema example.

### `vol-partition.xml`
- **Purpose:** Physical partition block-volume fixture.
- **Important symbols/config:** `name/key/path=/dev/sda1`, `format type='none'`, full permissions with SELinux label.
- **Dependencies:** partition/block discovery mapping to volume XML.
- **Integration role:** Ensures raw partition representations serialize without filesystem/image format.
- **Risks:** `format='none'` handling can be special-cased inconsistently.
- **Study notes:** Good reference for direct-device (non-image-file) outputs.

### `vol-qcow2-0.10-lazy.xml`
- **Purpose:** QCOW2 fixture for compat `0.10` with `lazy_refcounts`.
- **Important symbols/config:** `format='qcow2'`, `<compat>0.10</compat>`, `<features><lazy_refcounts/></features>`, raw backing at `/dev/null`.
- **Dependencies:** qcow2 feature/compat serialization logic.
- **Integration role:** Versioned compatibility regression guard.
- **Risks:** Some feature/compat combos may be unsupported in real toolchains; fixture validates XML behavior, not runtime creation success.
- **Study notes:** Compare with `vol-qcow2-lazy.xml` (compat 1.1) for version interactions.

### `vol-qcow2-1.1.xml`
- **Purpose:** QCOW2 compat `1.1` fixture with explicit empty features element.
- **Important symbols/config:** `<compat>1.1</compat>`, `<features/>`, backingStore present.
- **Dependencies:** canonical empty-element serialization.
- **Integration role:** Verifies parser retains explicit-but-empty feature container.
- **Risks:** Normalizers may drop empty containers, causing golden mismatch.
- **Study notes:** Useful to understand “present but empty” semantics in output.

### `vol-qcow2-clusterSize.xml`
- **Purpose:** QCOW2 fixture including cluster sizing and `extended_l2` feature.
- **Important symbols/config:** `<clusterSize unit='B'>131072</clusterSize>`, `<compat>1.1</compat>`, `<features><extended_l2/></features>`.
- **Dependencies:** qcow2 advanced option mapping.
- **Integration role:** Covers less-common qcow2 knobs beyond compat/lazy_refcounts.
- **Risks:** Unit normalization (`B`) and numeric canonicalization can cause fragile diffs.
- **Study notes:** No backingStore here; contrast with baseline qcow2 fixtures.

### `vol-qcow2-encryption.xml`
- **Purpose:** QCOW2 fixture with legacy qcow-format encryption metadata.
- **Important symbols/config:** `<encryption format='qcow'>` + secret UUID, backingStore raw `/dev/null`.
- **Dependencies:** qcow2 encryption schema support and secret linkage.
- **Integration role:** Regression case for non-LUKS encryption mode in qcow2 target.
- **Risks:** Legacy encryption mode support may be deprecated in runtime stacks.
- **Study notes:** Compare with `vol-qcow2-luks.xml` for encryption format differences.

### `vol-qcow2-lazy.xml`
- **Purpose:** QCOW2 compat `1.1` with lazy refcounts enabled.
- **Important symbols/config:** `<compat>1.1</compat>`, `lazy_refcounts`, backingStore present.
- **Dependencies:** qcow2 feature toggle serialization.
- **Integration role:** Common qcow2 feature case for modern compatibility level.
- **Risks:** Feature ordering/canonical formatting can break output tests.
- **Study notes:** Near-baseline qcow2 plus one feature toggle.

### `vol-qcow2-luks.xml`
- **Purpose:** QCOW2 fixture using LUKS encryption in target.
- **Important symbols/config:** `format='qcow2'`, `<encryption format='luks'>` with secret UUID, backingStore raw.
- **Dependencies:** combined qcow2+LUKS XML support and secret management.
- **Integration role:** Tests mixed image format/encryption combinations.
- **Risks:** Runtime support matrix may vary; fixture mostly validates XML representation.
- **Study notes:** Complements `vol-qcow2-encryption.xml` (qcow encryption mode).

### `vol-qcow2-nobacking.xml`
- **Purpose:** QCOW2 fixture intentionally without `<backingStore>`.
- **Important symbols/config:** standard qcow2 target fields, no backing block.
- **Dependencies:** optional backing handling in parser/printer.
- **Integration role:** Validates omission path for standalone qcow2 volumes.
- **Risks:** Auto-injection of default backing in some code paths would break expected output.
- **Study notes:** Primary negative/control case for backing presence.

### `vol-qcow2-nocapacity.xml`
- **Purpose:** QCOW2 fixture with zeroed `capacity` and `allocation`.
- **Important symbols/config:** both size fields are `0`, otherwise normal qcow2 target metadata.
- **Dependencies:** zero-value normalization rules for numeric volume fields.
- **Integration role:** Edge-case guard for unknown/uninitialized size states.
- **Risks:** Code may treat zero as invalid/missing and drop or rewrite fields.
- **Study notes:** Distinguishes “explicit zero” from omitted capacity.

### `vol-qcow2-nocow.xml`
- **Purpose:** QCOW2 fixture containing an explicit empty `<source>` plus backingStore.
- **Important symbols/config:** empty `<source></source>`, normal qcow2 target, raw backing `/dev/null`.
- **Dependencies:** serializer behavior for empty optional source subtree.
- **Integration role:** Ensures empty source node survives canonical output when present in model/input.
- **Risks:** Ambiguous semantic intent from file name alone; could be tied to nocow flags not shown here.
- **Study notes:** Treat as structural XML round-trip test more than functional storage semantics.

### `vol-qcow2.xml`
- **Purpose:** Baseline qcow2 file-volume output with raw backingStore.
- **Important symbols/config:** qcow2 target, standard permissions/SELinux label, backing path `/dev/null`.
- **Dependencies:** main qcow2 path in libvirt storage volume formatting.
- **Integration role:** Anchor fixture for most qcow2 variant comparisons.
- **Risks:** BackingStore canonical block is repeated across many tests; drift here propagates widely.
- **Study notes:** Start from this file when diffing qcow2 feature/encryption/compat variants.


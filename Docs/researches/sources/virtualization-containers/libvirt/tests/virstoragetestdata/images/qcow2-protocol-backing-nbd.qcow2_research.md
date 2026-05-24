# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2-protocol-backing-nbd.qcow2

Source group: `group-032248-2a59d8177310`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2-protocol-backing-nbd.qcow2`

- **Purpose**
  - Binary QCOW2 test fixture for libvirt storage tests, specifically a QCOW2 image whose backing source is an **NBD protocol URI** (`nbd+tcp://example.org:6000/blah`), as indicated by filename and embedded strings.

- **Important symbols/configuration visible in blob**
  - QCOW2 magic appears as `QFI` + marker bytes (standard QCOW2 signature pattern).
  - Header indicates **QCOW2 v3** (`... 00 00 00 03 ...` near start).
  - Embedded protocol marker: `nbd`.
  - Embedded backing locator: `nbd+tcp://example.org:6000/blah`.
  - Feature-name strings present: `dirty bit`, `corrupt bit`, `external data file`, `compression type`, `extended L2 entries`, `lazy refcounts`, `bitmaps`, `raw external data` (consistent with QCOW2 feature tables/extensions).

- **Dependencies**
  - Consumed by libvirt test code that parses QCOW2 metadata.
  - Indirectly depends on QCOW2 format interpretation logic (typically QEMU/libvirt storage probing behavior) and URI/protocol backing parsing for NBD-backed images.

- **Integration role**
  - Acts as a regression/coverage fixture to ensure metadata probing recognizes and handles **protocol-based backing stores** (not just local file paths), especially NBD URIs.

- **Risks**
  - Opaque binary fixture: hard to review manually; intent can drift from test assertions.
  - Fragility if QCOW2 parser expectations evolve (feature table/layout interpretation changes).
  - Security-relevant parsing path: malformed/hostile QCOW2 inputs could expose parser bugs; fixture should remain intentionally valid unless testing corruption paths.

- **Study notes**
  - Validate/inspect with `qemu-img info` and `qemu-img map` to confirm backing metadata and features.
  - Keep a short companion note (or test assertion comments) documenting expected probed fields (format version, backing URI, protocol) to reduce future ambiguity.


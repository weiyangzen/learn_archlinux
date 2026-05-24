# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_nbd-raw.qcow2

Source group: `group-032249-5290861273b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_nbd-raw.qcow2`

- **Purpose**: Binary test fixture for libvirt storage tests; represents a **QCOW2 v3** image configured to use an **external raw data source over NBD**.
- **Important symbols/configuration observed in-content**: `QFI` (QCOW2 magic), feature labels like `dirty bit`, `corrupt bit`, `external data file`, `compression type`, `extended L2 entries`, `lazy refcounts`, `bitmaps`, `raw external data`, plus embedded URI `nbd+tcp://example.org:6000/blah`.
- **Dependencies**: Consumers need QCOW2 metadata parsing support (typically qemu/libvirt storage code paths) and awareness of external-data semantics; NBD URI handling is implicated by the fixture content.
- **Integration role**: Likely used by `virstoragetestdata` tests to validate that libvirt correctly detects/parses QCOW2 images whose payload is not local-in-file but referenced as external raw NBD backing.
- **Risks**: Fixture is opaque binary and easy to accidentally corrupt; behavior can drift if QCOW2 feature interpretation changes across qemu/libvirt versions; NBD URI is plaintext `tcp` (fine for test realism, but not secure transport semantics).
- **Study notes**: Treat as metadata fixture, not editable text. For inspection/revalidation, prefer `qemu-img info` and hex-level checks to confirm header/features/URI remain unchanged after repo operations.


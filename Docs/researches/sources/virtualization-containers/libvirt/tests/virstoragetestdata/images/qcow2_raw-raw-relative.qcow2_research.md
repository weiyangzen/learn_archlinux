# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_raw-raw-relative.qcow2

Source group: `group-032256-850e2b0999cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_raw-raw-relative.qcow2`

### Purpose
Synthetic **qcow2 v2** test fixture for libvirt storage metadata parsing. It models a qcow2 image whose backing file is a **relative path** (`raw`) and whose backing format is explicitly encoded as `raw`, so tests can verify correct chain parsing and relative path resolution.

### Important symbols / configuration visible in binary
- `QFI\xfb` magic at offset `0x00`: qcow2 signature.
- Version `0x00000002`: qcow2 v2 header.
- Backing filename offset `0x60`, size `0x03`: points to string `raw` (not NUL-terminated by spec, but padded here).
- Cluster bits `0x10`: 64 KiB clusters.
- Virtual size `0x400`: 1024 bytes guest-visible size.
- Header extension magic `0xE2792ACA` with payload `raw`: backing file format name string extension (`raw`).
- File size is `196616` bytes; this aligns with internal table offsets in the header (fixture is intentionally sparse/minimal-content).

### Dependencies
- Consumed by libvirt test code in `virstoragetest.c` via `virStorageSourceGetMetadata(...)`.
- Expected outputs stored in:
  - `virstoragetestdata/out/qcow2-qcow2_raw-raw-relative`
  - `virstoragetestdata/out/qcow2-auto_raw-raw-relative`
- Depends on sibling backing file `virstoragetestdata/images/raw` being present for chain expansion.

### Integration role in tests
- Registered through:
  - `TEST_CHAIN("qcow2-qcow2_raw-raw-relative", ..., VIR_STORAGE_FILE_QCOW2, EXP_PASS)`
  - `TEST_CHAIN("qcow2-auto_raw-raw-relative", ..., VIR_STORAGE_FILE_AUTO, EXP_PASS)`
- Verifies that libvirt:
  - detects top image as `qcow2`,
  - reads `backingStoreRaw` as `raw`,
  - reads `backingStoreRawFormat` as `raw(1)`,
  - resolves second node path to `.../images/raw`,
  - preserves `relPath: raw` on the resolved backing node.

### Risks / edge cases
- Binary fixture is opaque and brittle; accidental regeneration/edit can silently change offsets or extension ordering and break parser expectations.
- Relative backing path behavior is directory-sensitive; moving fixture without matching directory structure can cause misleading failures.
- Tooling variance (`file` output can mention “AES-encrypted” heuristically) may confuse interpretation; canonical truth for this repo is libvirt expected-output files.

### Study notes
- This file is best understood as a **parser conformance artifact**, not a real-world disk image.
- Pair it with `virstoragetest.c:testStorageChain` and the two `out/*raw-relative` expectation files to study how libvirt normalizes raw metadata into `virStorageSource` chains.



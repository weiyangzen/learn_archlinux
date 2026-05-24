# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2-protocol-backing-file.qcow2

Source group: `group-032247-5afe744c0a3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2-protocol-backing-file.qcow2`

- **Purpose**: Binary QCOW2 v3 test fixture used to validate libvirt’s backing-chain parsing for a QCOW2 image where protocol information is embedded in backing metadata.  
- **Important symbols/config**:
  - Header starts with `QFI\xfb` (QCOW2 magic) and version `3`.
  - Embedded strings include `file`, `dirty bit`, `corrupt bit`, `external data file`, `compression type`, `extended L2 entries`, `lazy refcounts`, `bitmaps`, `raw external data`.
  - Expected parsed state (`tests/virstoragetestdata/out/qcow2-protocol-backing-file`):
    - top image format `qcow2`, `capacity: 1024`
    - `backingStoreRaw: raw`
    - `backingStoreRawFormat: raw(1)`
    - resolved backing node: `path: .../images/raw`, `format: raw`, `type: file`, `protocol: none`
- **Dependencies**:
  - Referenced by `TEST_CHAIN("qcow2-protocol-backing-file", ..., VIR_STORAGE_FILE_QCOW2, EXP_PASS)` in `tests/virstoragetest.c`.
  - Coupled with fixture output file `tests/virstoragetestdata/out/qcow2-protocol-backing-file`.
  - Requires sibling backing file `tests/virstoragetestdata/images/raw`.
- **Integration role**: Part of the storage probing regression suite (`virstoragetest`) for QCOW2 chain discovery and normalization of backing source type/protocol.
- **Risks**:
  - Binary fixture is brittle: regenerating with different `qemu-img` versions may alter metadata layout and break golden output.
  - Protocol-vs-path ambiguity is a security-sensitive area; parser regressions could misclassify local file backing as network protocol backing (or inverse).
  - Tooling inconsistency: `file(1)` reports AES-encrypted QCOW2, while expected libvirt output reports `encryption: 0`; worth treating as heuristic mismatch and monitoring.
- **Study notes**:
  - Compare behavior directly with sibling case `qcow2-protocol-backing-nbd.qcow2` to see file vs NBD protocol handling.
  - If debugging regressions, inspect bytes near where `file` appears in header/extension region (around `0x70` in this fixture) and diff against expected chain output.


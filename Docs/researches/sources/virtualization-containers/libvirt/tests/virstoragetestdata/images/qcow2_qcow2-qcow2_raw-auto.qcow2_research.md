# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_qcow2-qcow2_raw-auto.qcow2

Source group: `group-032254-2472cdce3df3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_qcow2-qcow2_raw-auto.qcow2`

### Purpose
Binary QCOW2 v3 test fixture for libvirt storage tests, specifically exercising QCOW2 metadata parsing with a **backing file** and modern feature bits (including autoclear/incompatible feature extensions).

### Important symbols / configuration observed
- Magic/version: `QFI\xfb`, version `3` (QCOW2 v3).
- Virtual disk size in header appears to be `0x400` (1024 bytes), matching `file` output.
- Backing file metadata is present, with path string: `qcow2_raw-auto.qcow2`.
- Feature-name table strings embedded:
  - `dirty bit`
  - `corrupt bit`
  - `external data file`
  - `compression type`
  - `extended L2 entries`
  - `lazy refcounts`
  - `bitmaps`
  - `raw external data`
- Header extension magic `0xe2792aca` is present (feature table extension).
- File size is `196616` bytes; sparse/minimal-looking data regions with key table-like blocks at offsets around `0x10000`, `0x20000`, `0x30000`.

### Dependencies
- Consumed by libvirt test code that reads/parses QCOW2 metadata (likely via storage probing/volume inspection paths).
- Semantically tied to adjacent fixture `qcow2_raw-auto.qcow2` (backing file target), so tests depend on relative fixture layout/naming.

### Integration role
- Acts as deterministic input for regression coverage of QCOW2 capability detection and backing-chain handling.
- Likely used to validate that libvirt correctly interprets advanced QCOW2 features without needing large payload data.

### Risks
- Binary fixture brittleness: accidental edits/corruption are hard to detect by code review.
- Strong coupling to exact backing filename/path; renames or fixture moves can silently break tests.
- Tooling variance: different `qemu`/libguest parsers may report legacy flags (e.g., encryption wording) differently for synthetic fixtures.
- Sparse/minimal content may not represent real-world images; parser passes here may still miss runtime edge cases.

### Study notes
- Treat this as a **metadata-focused** fixture, not a functional VM disk.
- When debugging failing tests, inspect with `file`, `xxd`, `strings`, and (if available) `qemu-img info`.
- Preserve byte-level stability; regenerate only with scripted, reproducible commands and update dependent fixtures together.


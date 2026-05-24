# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_qcow2-auto.qcow2

Source group: `group-032250-060f25410885`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_qcow2-auto.qcow2`

- **Purpose**
  - Binary QCOW2 fixture used by libvirt storage tests (`virstoragetestdata/images`) to exercise QCOW2 metadata parsing/handling, especially feature-flag-related behavior.
- **Observed format / key symbols**
  - Starts with QCOW2 magic `QFI\xfb` and version `3` (from header bytes).
  - File size is `196,616` bytes; `file(1)` reports virtual size `1024 bytes`.
  - Contains a QCOW2 feature-name table extension (`0x6803f857`) with readable feature labels:
    - `dirty bit`, `corrupt bit`, `external data file`, `compression type`, `extended L2 entries`, `lazy refcounts`, `bitmaps`, `raw external data`.
  - Contains backing-file string `qcow2` (also reported by `file(1)` as a backing path).
- **Dependencies**
  - Consumed by libvirt test code that reads QCOW2 image metadata.
  - Depends on QCOW2 format expectations in libvirt/QEMU ecosystem; external inspection commonly uses `qemu-img` (not available in this environment).
- **Integration role**
  - Serves as a static regression fixture: tests can validate detection of QCOW2 v3 capabilities and backing-image-related metadata without generating images at runtime.
- **Risks / maintenance concerns**
  - Binary fixture is opaque in code review; accidental modification is hard to spot.
  - Tooling interpretation can vary (`file(1)` reported AES encryption; not independently verified here).
  - Regenerating with newer QEMU may alter header/extensions and break brittle tests expecting exact metadata.
- **Study notes**
  - For future analysis, use `qemu-img info --output=json` plus header dump (`xxd`) to map byte-level fields to spec semantics.
  - Keep this fixture immutable unless tests explicitly require updated QCOW2 feature coverage.


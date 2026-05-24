# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_raw-auto.qcow2

Source group: `group-032255-b5069dee65d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_raw-auto.qcow2`

- **Purpose:** Binary QCOW2 test fixture used to validate libvirt backing-chain probing when a QCOW2 image points to a raw backing file but does **not** provide explicit `backing_format`.
- **Important symbols/configuration:**
  - Starts with QCOW2 magic/version marker `QFI\xfb` (QCOW2 v3).
  - Fixture size is `196616` bytes; expected virtual `capacity` observed by tests is `1024`.
  - Embedded feature-name table (extension type `0x6803f857`) includes strings like `dirty bit`, `corrupt bit`, `external data file`, `compression type`, `extended L2 entries`, `lazy refcounts`, `bitmaps`, `raw external data`.
  - In expected chain output, this node has `backingStoreRaw: raw` and `backingStoreRawFormat: <null>(-1)` (auto/unknown format at metadata level).
- **Dependencies:**
  - Requires sibling fixture `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/raw`.
  - Is itself referenced by `.../qcow2_qcow2-qcow2_raw-auto.qcow2` as a middle node in a 3-level chain.
- **Integration role:**
  - Exercised via `TEST_CHAIN("qcow2-qcow2_qcow2-qcow2_raw-auto", ...)` in `virstoragetest.c`.
  - Expected behavior is pinned in `tests/virstoragetestdata/out/qcow2-qcow2_qcow2-qcow2_raw-auto`, where libvirt resolves the chain to `.../raw` and preserves unknown backing format on this file.
- **Risks:**
  - Relative-path dependency is layout-sensitive; moving/renaming `raw` or this file can silently break test semantics.
  - Binary fixture is opaque; accidental regeneration with newer `qemu-img` could change header bits and expected output.
  - Minor tooling ambiguity: `file(1)` may report encryption traits not reflected in libvirt expected output (`encryption: 0`), so libvirt fixture output should remain the source of truth.
- **Study notes:**
  - Best verification loop: inspect with `qemu-img info --output=json` and compare against `virstoragetestdata/out/qcow2-qcow2_qcow2-qcow2_raw-auto`.
  - Interpret this fixture together with its parent image and `raw` target, not in isolation.


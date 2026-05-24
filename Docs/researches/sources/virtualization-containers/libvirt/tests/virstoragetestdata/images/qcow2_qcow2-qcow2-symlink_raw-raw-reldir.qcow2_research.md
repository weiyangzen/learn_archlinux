# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_qcow2-qcow2-symlink_raw-raw-reldir.qcow2

Source group: `group-032253-21d6dbbc9639`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_qcow2-qcow2-symlink_raw-raw-reldir.qcow2`

- **Purpose:** Binary QCOW2 v3 test fixture used to validate backing-chain resolution through **relative paths + symlinks** in libvirt storage probing.
- **Important symbols/configuration:** Header starts with QCOW magic `QFI\xfb` (v3). Embedded metadata strings include `dirty bit`, `corrupt bit`, `external data file`, `compression type`, `extended L2 entries`, `lazy refcounts`, `bitmaps`, `raw external data`. Backing path stored as `../sub/link1`. File size is 196,616 bytes; expected virtual capacity in test output is 1024 bytes.
- **Dependencies:** Depends on symlink topology in the same fixture set: [link2](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/sub/link2) points to this file, and [link1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/sub/link1) points to `../qcow2_raw-raw-reldir.qcow2`, which then resolves toward `../raw`.
- **Integration role:** Consumed by `TEST_CHAIN("qcow2-symlinks", .../images/sub/link2, VIR_STORAGE_FILE_QCOW2, EXP_PASS)` in [virstoragetest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetest.c:549). Expected parsed chain is recorded in [qcow2-symlinks](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-symlinks), including preservation/normalization of relative `relPath` values.
- **Risks:** Highly path-sensitive fixture; renaming directories, altering symlinks, or changing working-directory assumptions can invalidate expected chain output. As a binary artifact, intent is not self-documenting and accidental regeneration may silently change semantics.
- **Study notes:** Treat this as a **behavioral fixture**, not a generic QCOW sample. When debugging failures, compare resolved chain nodes and `relPath` fields in the expected-output file first, then verify symlink targets and relative backing references before investigating parser code.


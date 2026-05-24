# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_raw-raw-reldir.qcow2

Source group: `group-032257-138614cb2496`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_raw-raw-reldir.qcow2`

- **Purpose:** Binary fixture for libvirt storage-chain parsing tests, specifically qcow2 metadata handling with a **relative backing path** (`../raw`) and symlink/canonicalization behavior.
- **Important symbols/configuration (byte-derived):**
  - Magic `QFI\xfb` (qcow2), version `3`.
  - Header fields decode consistently as: `backing_file_offset=0x210`, `backing_file_size=6`, `cluster_bits=16`, virtual size `0x400` (1024 bytes), `refcount_order=4`, `header_length=0x70` (112).
  - Embedded strings include `dirty bit`, `corrupt bit`, `external data file`, `compression type`, `extended L2 entries`, `lazy refcounts`, `bitmaps`, `raw external data` (from feature-name table content).
  - Header extension type `0xe2792aca` with payload `raw` (consistent with qcow2 backing-format extension), plus feature-name table extension (`0x6803f857`).
- **Dependencies:**
  - Depends on qcow2-aware parsers in libvirt test code.
  - Depends on sibling fixture file `images/raw` as backing target by relative path.
  - Indirectly used by symlink fixtures in `images/sub/link1` and `images/sub/link2`.
- **Integration role in tests:**
  - Referenced through the symlink chain test in [`virstoragetest.c#L549`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetest.c#L549).
  - Expected normalized chain behavior is captured in [`out/qcow2-symlinks`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-symlinks).
- **Risks/edge cases:**
  - Relative backing path resolution is sensitive to canonical path/symlink traversal; this is a common regression surface.
  - Generic tooling can misreport metadata (e.g., `file` output showed AES-encrypted, while libvirt expected output records `encryption: 0`).
  - Binary fixture is large and mostly opaque; accidental edits are hard to review.
- **Study notes:**
  - In this environment `qemu-img` is unavailable, so `xxd`/`strings` + expected-output files were the reliable inspection path.
  - If debugging failures, compare parser output against `out/qcow2-symlinks` first, then inspect path normalization logic.

## FILE: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/raw`

- **Purpose:** Minimal raw backing-file fixture used as terminal node in many storage chain tests.
- **Important symbols/configuration:**
  - Size is exactly **1024 bytes**.
  - Content is all zero bytes (`\x00`), no embedded structure/signature.
- **Dependencies:**
  - Consumed by qcow2/qed/raw chain fixtures as backing storage endpoint.
  - Referenced by multiple expected outputs under `virstoragetestdata/out/*` (e.g., `raw-raw`, `qcow2-qcow2_raw-raw-relative`, `qcow2-symlinks`).
- **Integration role in tests:**
  - Serves as canonical leaf file when validating backing-chain discovery and format inference (`raw`).
  - Also appears in lookup-oriented test setup contexts in [`virstoragetest.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetest.c) (image path and lookup path variants are both exercised).
- **Risks/edge cases:**
  - Zero-filled content means these tests validate **metadata/path resolution**, not meaningful data-plane reads.
  - Filename `raw` is overloaded across `images/` and `lookup/`; confusing these paths can produce misleading failures.
- **Study notes:**
  - Treat this as a sentinel backing object; failures involving it are usually in chain resolution/type detection, not payload interpretation.


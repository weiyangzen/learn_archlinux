# Research: sources/base-system/exfatprogs/tests/bad_file_size/exfat.img.tar.xz

Source group: `group-002033-d02773afe0ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/exfatprogs/tests/bad_file_size/exfat.img.tar.xz`

- **Purpose**
  - Prebuilt corrupted exFAT disk image fixture for `exfatprogs` fsck tests, specifically the `bad_file_size` scenario.
  - Lets tests run deterministically without regenerating corruption logic at runtime.

- **Important symbols / configuration**
  - Artifact type: XZ-compressed tar archive (`CRC64` check), containing one file: `exfat.img`.
  - Archive payload size: `5,242,880` bytes (`5.0 MiB`) for `exfat.img`.
  - Compressed archive size: ~`4052 B` (very high compression ratio, expected for sparse/repetitive disk image data).
  - SHA-256 (archive): `e4bee23da5d3b438eb5cedb20d01b14b4029cd37a2044bb9b3c1737d18056d23`.

- **Dependencies**
  - Consumed by test harness [`sources/base-system/exfatprogs/tests/test_fsck.sh`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh), which:
    - discovers `exfat.img.tar.xz`,
    - extracts with `tar -xf`,
    - runs `fsck.exfat` (and optional second binary) to detect/repair corruption.
  - Runtime toolchain assumptions: `tar` with XZ support, shell utilities, and `fsck.exfat`; optional loop device setup via `losetup`.

- **Integration role**
  - This file is test input data, not executable source.
  - It feeds the fsck regression path: detect corruption -> attempt repair (`-y -s`) -> validate clean follow-up fsck.
  - Presence/absence controls whether this testcase is included when test discovery scans for `exfat.img.tar.xz`.

- **Risks**
  - Binary fixture is opaque in text review; corruption semantics must be inferred from testcase naming and fsck behavior.
  - Reproducibility risk if fixture is replaced without checksum tracking/version note.
  - Portability risk if host `tar` lacks XZ support or extraction behavior differs.
  - Security hygiene: extraction is currently from repository-trusted archive; still a general supply-chain consideration for binary fixtures.

- **Study notes**
  - To inspect internals safely: `tar -tJf ...` (list), `tar -xJf ...` (extract), then analyze `exfat.img` with exFAT tooling.
  - If deeper provenance is needed, compare this fixture against neighboring testcase fixtures and check commit history for when/why it changed.


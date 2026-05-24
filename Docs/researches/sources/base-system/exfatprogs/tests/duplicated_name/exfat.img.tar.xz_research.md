# Research: sources/base-system/exfatprogs/tests/duplicated_name/exfat.img.tar.xz

Source group: `group-002040-e2d1f3f4d06a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/exfatprogs/tests/duplicated_name/exfat.img.tar.xz`

### Purpose
Binary test fixture for `exfatprogs` fsck tests: an `xz`-compressed tar archive containing a prebuilt `exfat.img` disk image used by the test harness instead of generating one dynamically.

### Important symbols / configuration
- Archive path: [sources/base-system/exfatprogs/tests/duplicated_name/exfat.img.tar.xz](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/duplicated_name/exfat.img.tar.xz)
- Internal member: `exfat.img` (5,242,880 bytes / ~5.0 MiB)
- Compression/container: XZ (`CRC64`) wrapping TAR
- Fixture checksum: `sha256 5fd6589545db4fb2599636568878b82a776657ad2527cc012c292a0620c8143e`
- `file` on extracted stream reports `DOS/MBR boot sector` (raw disk image style payload)

### Dependencies
- Consumed by shell-based test flow in [tests/test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh), especially:
  - discovery via `find . -name exfat.img.tar.xz`
  - extraction via `tar -C . -xf ...`
  - validation/repair via `fsck.exfat` (and optional loop device via `losetup`)

### Integration role
- Acts as a deterministic input for one testcase directory (`duplicated_name`).
- `test_fsck.sh` treats this as a “corrupted image” candidate and expects:
  1. first fsck run detects corruption (`ERROR:` or `corrupted` in output),
  2. repair run succeeds (`-y -s`),
  3. second fsck run is clean.

### Risks
- Opaque binary fixture: corruption semantics are not self-describing in repo text; intent relies on directory naming (`duplicated_name`) and external knowledge.
- Tooling sensitivity: behavior may vary across `fsck.exfat` versions, potentially making expected detect/repair outcomes brittle.
- Reproducibility risk if fixture is replaced without checksum tracking/version note.

### Study notes
- This file is data, not executable logic; understanding comes from harness behavior, not source inspection.
- For deeper study, unpack and inspect directory entries in `exfat.img` with exFAT-aware tools to verify what “duplicated_name” specifically encodes.


# Research: sources/base-system/exfatprogs/tests/file_invalid_clus/exfat.img.tar.xz

Source group: `group-002041-7d4d07d9a3c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/exfatprogs/tests/file_invalid_clus/exfat.img.tar.xz`

- **Purpose**
  - Compressed test fixture archive used by `exfatprogs` fsck tests.
  - Contains a single `exfat.img` disk image (5,242,880 bytes uncompressed; ~3,392 bytes compressed).
  - By placement (`tests/file_invalid_clus/`) and fsck error taxonomy, this fixture is intended to exercise invalid-cluster handling paths.

- **Important symbols / configuration**
  - Test harness expects image name `exfat.img` (`tests/test_fsck.sh`).
  - Harness auto-discovers `*.tar.xz` testcases and unpacks with `tar -xf`.
  - Relevant fsck problem code: `ER_FILE_INVALID_CLUS` (`fsck/repair.h`), mapped to truncate-style repair behavior in `fsck/repair.c`.

- **Dependencies**
  - Runtime tools: `tar`, `xz` support.
  - Test runner flow in `tests/test_fsck.sh` (optional loop device via `losetup`).
  - Consumed by `fsck.exfat` logic in `fsck/fsck.c` cluster-chain validation/repair paths.

- **Integration role**
  - Acts as a reproducible corrupted filesystem input for repository-wide fsck regression testing.
  - Fits the generic fixture pipeline: unpack image -> run detection -> run repair -> re-run fsck for clean pass.

- **Risks**
  - Binary fixture is opaque in source review; corruption intent is not self-describing in-file.
  - If archive format/tooling behavior changes, testcase may fail before fsck logic is exercised.
  - No colocated README/metadata in this directory explaining exact corruption scenario, which raises maintenance cost.

- **Study notes**
  - `file` identifies unpacked payload as an exFAT boot sector image.
  - To validate behavior end-to-end, inspect `tests/test_fsck.sh` execution against this testcase and observe emitted `ER_FILE_INVALID_CLUS`-related diagnostics/repair decisions.



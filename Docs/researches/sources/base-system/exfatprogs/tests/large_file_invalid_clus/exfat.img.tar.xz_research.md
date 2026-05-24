# Research: sources/base-system/exfatprogs/tests/large_file_invalid_clus/exfat.img.tar.xz

Source group: `group-002043-17554984f081`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/exfatprogs/tests/large_file_invalid_clus/exfat.img.tar.xz`

- **Purpose**
  - Prebuilt corrupted exFAT test fixture used by `tests/test_fsck.sh` in the archive-based testcase flow.
  - Based on directory name and fsck error codes, this fixture is intended to exercise invalid-cluster handling for a large file (inference from naming; no inline metadata in the archive confirms internals).

- **Important symbols/configuration**
  - In `tests/test_fsck.sh`:
    - `IMAGE_FILE=exfat.img`
    - Fixture discovery: `find . -name "${IMAGE_FILE}.tar.xz" -exec dirname {} \;`
    - Extraction path: `tar -C . -xf "${TESTCASE}/${IMAGE_FILE}.tar.xz"`
    - Repair run: `FSCK_OPTS="-y -s"` with `fsck.exfat`
  - Related fsck problem code path:
    - `ER_FILE_INVALID_CLUS` (`fsck/repair.h`)
    - Mapped to truncate repair policy in `fsck/repair.c` (`ERP_TRUNCATE`, preen-yes)

- **Dependencies**
  - Tooling: `tar`, `xz` support in tar, shell test harness, `fsck.exfat`, optional `losetup` when loop device mode is enabled.
  - Runtime coupling to fsck logic that emits/handles `ER_FILE_INVALID_CLUS`.

- **Integration role**
  - Participates as one testcase directory among many fixture directories under `tests/`.
  - `test_fsck.sh` expects archive extraction to produce `./exfat.img`, then:
    1. Detect corruption (`grep "ERROR:\|corrupted"` on fsck output),
    2. Repair (`-y -s`),
    3. Re-run clean check (exit `0` expected).

- **Observed artifact facts**
  - File type: XZ compressed data (CRC64)
  - Archive compressed size: `17280` bytes
  - Decompressed tar payload entry: `exfat.img` size `268435456` bytes (256 MiB)
  - SHA-256: `c54904aab7be65912e658bdf44ffa2b8aa4159c841c95bbd42db4eaf64e0cdcb`

- **Risks**
  - Opaque binary fixture: corruption semantics are not self-describing; intent is mostly encoded by directory name.
  - Regression diagnostics can be coarse: harness checks generic corruption text, not specific error code occurrence for this fixture.
  - Large unpacked payload (256 MiB) can affect CI/storage and local test runtime.

- **Study notes**
  - For reproducibility, keep/track fixture hash and tar listing.
  - If deeper analysis is needed, inspect extracted image with exFAT-aware tools and compare fsck logs to confirm exact `ER_FILE_INVALID_CLUS` trigger path for this testcase.


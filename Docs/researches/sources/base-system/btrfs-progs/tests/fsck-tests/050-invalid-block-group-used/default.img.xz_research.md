# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used/default.img.xz`

## Purpose
`default.img.xz` is a compressed btrfs-image test artifact for fsck case `050-invalid-block-group-used`. It provides the crafted filesystem state used to validate detection and repair behavior for an invalid block-group-used scenario.

## Metadata / Provenance (Binary Report)
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used/default.img.xz`
- Type: `XZ compressed data, checksum CRC64`
- Size on disk: `1036` bytes
- Decompressed payload size (`xz --list`): `133.0 KiB`
- Streams / blocks: `1 / 1`
- Ratio: `0.008`
- Mode: `-rw-r--r--`
- Mtime: `May 22 12:21:01 2026`
- Readability status: binary compressed artifact, not human-readable without restore/decode pipeline.

## Important Symbols / Config Linkage
- Recognized by test helpers as `*.img.xz` image format.
- `extract_image()` path in `tests/common`:
  - decompresses `.img.xz` to `.img`
  - restores to `.restored` via `btrfs-image -r` if needed
- `check_all_images()` in `tests/common` auto-discovers `*.img.xz` and passes restored image into `check_image()`.

## Dependencies
- Toolchain dependencies in test runtime:
  - `xz` for decompression
  - `btrfs-image` for restoring metadata dump to usable image
  - `btrfs check` for validation/repair cycle
- Harness orchestration:
  - `sources/base-system/btrfs-progs/tests/fsck-tests.sh`
  - `sources/base-system/btrfs-progs/tests/common`

## Integration Role
- Acts as the canonical fixture for this directory when running generic fsck image checks (Type-1 directory pattern, no `test.sh` override present).
- Participates in the pipeline:
  1. discovered by directory scan
  2. decompressed/restored
  3. checked for expected corruption detection
  4. repaired with `--repair --force`
  5. rechecked for clean state

## Risks
- Binary fixture opacity: behavioral intent is not self-describing without companion docs or reproduction script.
- Compression/restore tooling changes can affect reproducibility even if fixture bytes are unchanged.
- Small compressed size can mask significant semantic changes in the underlying filesystem state.

## Study Notes
- For deep debugging, inspect the restored image (`*.restored`) during a test run rather than the compressed blob.
- Keep this artifact stable unless intentionally updating the corruption scenario and expected fsck behavior.

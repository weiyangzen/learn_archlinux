# Research: sources/base-system/btrfs-progs/tests/misc-tests/053-receive-write-encoded/test.sh

## Purpose
This test validates Btrfs `send`/`receive` behavior for encoded writes when transparent compression is enabled. It specifically exercises three compression modes (`zlib`, `lzo`, `zstd`) and checks both encoded stream transfer (`--compressed-data`) and compatibility behavior (forced decompression and protocol v1 streams).

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: pulls in the test framework helpers and environment variables.
- Prereq gates:
  - `check_prereq mkfs.btrfs`
  - `check_prereq btrfs`
- Environment setup:
  - `setup_root_helper`
  - `prepare_test_dev`
- Kernel feature guard:
  - Reads `/sys/fs/btrfs/features/send_stream_version`
  - Skips test if stream version support is only `1` (needs `>1` for encoded writes).
- Local helpers:
  - `send_one(algorithm, stream_file, [send args...])`
  - `receive_one(stream_file, [receive args...])`
  - `test_one_write_encoded(algorithm, [receive args...])`
  - `test_one_stream_v1(algorithm, [receive args...])`
  - `test_mix_write_encoded()`

## Dependencies
- Runtime tools/binaries:
  - `mkfs.btrfs`, `btrfs`, `dd`, `grep`, `rm`
- Test harness functions from `common`:
  - `run_check_*` wrappers (`run_check`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`)
  - `_not_run`, `_fail`, `_mktemp_local`
- Privilege path:
  - `$SUDO_HELPER` for privileged filesystem operations.

## Integration Role
- Part of `btrfs-progs` misc tests, focused on send-stream semantics.
- Verifies end-to-end workflow:
  1. Create and mount test filesystem (optionally with `compress-force=<algo>`).
  2. Create subvolume and deterministic data files.
  3. Snapshot subvolume read-only.
  4. `btrfs send` to stream file (encoded, proto v1, or mixed scenarios).
  5. Recreate filesystem and `btrfs receive` stream.
- Covers matrix:
  - Encoded writes for each algo.
  - Encoded writes with `--force-decompress` on receive.
  - Legacy protocol (`--proto 1`) for each algo.
  - Mixed streams generated from different compression algorithms.

## Risks and Edge Cases
- Feature detection relies on string check `grep -q '1$'`; if kernel interface format changes, skip logic may misclassify support.
- Test emphasizes command success paths; it does not assert post-receive file content checksums or explicit compression-property verification.
- Uses fixed subvolume names per algorithm (`subv-*`, `snap-*`) and repeated mount/unmount cycles; harness isolation must be reliable to avoid residue across runs.
- Stream file cleanup occurs in `receive_one`; failed receives may leave artifacts for debugging but can affect reruns if not cleaned.

## Study Notes
- `send_one` takes variadic extra args, making it reusable for protocol and feature variants without duplicating setup logic.
- The test deliberately writes two file sizes (`1M`, `500K`) to exercise encoded-write handling beyond a single trivial extent pattern.
- `test_mix_write_encoded` validates receiver robustness across separately generated streams with different compression algorithms, approximating real-world heterogeneous backups.

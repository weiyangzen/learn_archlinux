# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/037-basic-compression/test.sh

Source group: `group-001130-7224e3efec73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/037-basic-compression/test.sh`

### Purpose
Validates `mkfs.btrfs --rootdir --compress` behavior across multiple compressors/levels by:
1. Building a real-world rootdir dataset (~128 MiB cap by script variable, despite comment saying ~256M).
2. Creating a filesystem image/device from that rootdir with different `--compress` values.
3. Running `btrfs check` and a mount/unmount cycle for each compression mode.

### Important symbols / configuration
- `source "$TEST_TOP/common"`: imports shared test harness functions and env vars.
- Prereq gates:
  - `check_prereq mkfs.btrfs`
  - `check_prereq btrfs`
  - `check_global_prereq du`
- Environment setup:
  - `setup_root_helper`
  - `prepare_test_dev`
- Dataset controls:
  - `tmp=$(_mktemp_dir mkfs-rootdir)`
  - `limit=$((128*1024*1024))`
  - Populates from `/usr/bin/[gx]*` then `/usr/lib*/lib[abcdef]*` until `du -sb "$tmp"` exceeds `limit`.
- Core test routine:
  - `run_test()` calls:
    - `run_check_mkfs_test_dev --rootdir "$tmp" --compress "$comp"`
    - `$TOP/btrfs check "$TEST_DEV"`
    - mount/size/unmount via harness helpers.
- Compression variants tested:
  - `lzo`, `zlib`, `zlib:1`, `zlib:9`, `zstd`, `zstd:1`, `zstd:15`.

### Dependencies
- External tools: `mkfs.btrfs`, `btrfs` CLI, `du`, `cp`, `awk`, shell globbing.
- Harness-provided functions/vars from `common` (`run_check*`, mount helpers, `$TEST_DEV`, `$TEST_MNT`, `$TOP`, `$SUDO_HELPER`).
- Host filesystem contents under `/usr/bin` and `/usr/lib*`.

### Integration role
Part of mkfs test suite (`mkfs-tests/037-basic-compression`), focused specifically on rootdir population + compression option coverage. It exercises an end-to-end path: dataset staging -> mkfs image creation -> fs metadata validation -> mountability check.

### Risks / caveats
- Non-hermetic input set: depends on host `/usr` contents and glob matches; coverage/data mix varies by distro.
- Comment/limit mismatch: comment says ~256M, code caps at 128 MiB.
- Compression levels are sampled, not exhaustive (e.g., only selected zlib/zstd levels).
- No direct assertion on achieved compression ratio; mostly checks correctness and mount/check success.

### Study notes
- Good reference for how btrfs tests build realistic rootdir datasets without fixed fixtures.
- `--update` and `--no-preserve=ownership,context` in `cp` reduce permission/context issues across environments.
- The pattern of `run_check_*` wrappers indicates failure-fast, standardized test logging from shared harness.


# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/041-hole-detection/test.sh

Source group: `group-001134-cb6aa86fd741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/041-hole-detection/test.sh`

### Purpose
Validates `mkfs.btrfs --rootdir` hole/sparse-file detection by ensuring:
- Sparse layouts are preserved after image creation + mount.
- Only expected data blocks are physically allocated.
- Behavior works with both `no-holes` enabled and disabled.

### Important Symbols / Configuration
- `source "$TEST_TOP/common"`: imports shared test harness helpers.
- Prereq gates:
  - `check_prereq mkfs.btrfs`
  - `check_prereq btrfs`
  - `check_global_prereq du`
- Kernel feature gates:
  - `/sys/fs/btrfs/features/supported_sectorsizes` must exist.
  - Runtime `blocksize` (`stat -f -c %S "$tmp"`) must be listed as supported.
- Test inputs created under temp rootdir:
  - `full_hole`: fully sparse (`truncate -s 1M`)
  - `middle_data`: one random block at `seek=16`, then truncated to 32 blocks
  - `middle_hole`: random block at start and another at `seek=16`
- Integrity baselines:
  - `md5sum` hashes captured before mkfs and compared after mount.
- Core test function `workload()`:
  - Runs `mkfs` on test dev with `-s "$blocksize" --rootdir "$tmp"`.
  - Runs filesystem check (`btrfs check`).
  - Mounts and verifies disk usage with `du -B "$blocksize"`.
  - Expects exactly `3` blocks used.
- Executed twice:
  - `workload -O no-holes`
  - `workload -O ^no-holes`

### Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `du`, `truncate`, `dd`, `md5sum`, `stat`, `awk`.
- Kernel sysfs feature reporting for supported sector sizes.
- Harness-provided env/functions (`run_check*`, mount helpers, device prep, failure/reporting helpers, sudo helper vars).

### Integration Role
This is a mkfs regression/behavior test in the `mkfs-tests` suite, specifically checking sparse-file import semantics and allocation accounting for rootdir population across two Btrfs feature modes (`no-holes` toggled).

### Risks / Fragility
- `du` behavior assumptions: expects root mount usage to equal exactly 3 blocks; metadata/accounting differences could make this environment-sensitive.
- Uses MD5 for integrity checks (acceptable for test equality, not cryptographic guarantees).
- Blocksize derived from temp filesystem (`$tmp` location) can vary; test intentionally skips if unsupported.
- Reliance on sysfs feature file presence may skip on older kernels/configs even if other paths might work.

### Study Notes
- Good example of sparse-file fixture construction with `dd ... seek` + `truncate`.
- The test couples logical content verification (hashes) with physical allocation verification (`du` block count), giving dual coverage.
- Running both `-O no-holes` and `-O ^no-holes` explicitly validates feature-flag invariance for hole detection outcome.


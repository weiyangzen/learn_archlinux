# diskspace.c Research

## Purpose
Performs mountpoint-aware disk space and read-only checks for downloads and package transactions.

## Important Symbols And Config
- Entry points: `_alpm_check_downloadspace`, `_alpm_check_diskspace`.
- Mount discovery across platform-specific APIs (`getmntent` / `getmnti-fo`).
- Accounting helpers: `calculate_removed_size`, `calculate_installed_size`, `check_mountpoint`.
- Safety cushion: roughly `min(5% filesystem blocks, 20MiB)`.

## Dependencies
- Conditional system mount/stat headers and filesystem APIs.
- Transaction add/remove package lists, package filelists.
- Uses logging/progress and noextract option checks.

## Integration Role
- Prevents transaction/download attempts when required free space is not available.
- Emits `ALPM_ERR_DISK_SPACE` failures before destructive operations begin.

## Risks
- Platform differences in mount APIs can affect reliability/accuracy.
- Estimation excludes some object classes by design (e.g., dir/symlink size accounting), so margins matter.
- If mountpoint detection fails, operations fail hard.

## Study Notes
- Mount list is sorted child-before-parent to improve path match correctness.
- Download-space check resolves cachedir with `realpath` when possible.

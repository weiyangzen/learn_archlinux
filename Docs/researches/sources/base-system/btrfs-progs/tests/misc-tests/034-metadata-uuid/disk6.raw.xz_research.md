# Research: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk6.raw.xz`

## File classification
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk6.raw.xz`
- Type: XZ-compressed binary disk image (`CRC64` checked stream)
- Size: `77552` bytes compressed
- Uncompressed payload size: `524288000` bytes (500 MiB)
- SHA-256: `eeed5ccc5756259103c0ef519fc8286ed0ca4f243cee324120a68875d6103afc`

## Purpose and integration role
- Companion fixture to `disk5.raw.xz` for multi-device failure-recovery tests in `test.sh`.
- Referenced in bidirectional pair tests through `failure_recovery` + `check_multi_fsid_change`.
- Script comments characterize `disk6` as stale/incomplete for the last change, with both `FSID_CHANGING` and `METADATA_UUID` flags present.

## Dependencies and runtime context
- Loaded as loop-backed device image in `failure_recovery_progs`.
- Validation chain checks both:
  - in-progress flag is cleared (`check_inprogress_flag`)
  - `METADATA_UUID` is present on both members (`check_completed`)

## Risks and study notes
- Binary-only artifact; internal state cannot be audited directly without executing low-level Btrfs inspection tooling.
- High coupling to `disk5` semantics: if either image changes independently, expected convergence behavior can break.
- Maintains coverage for partial-commit edge cases in metadata UUID transitions across multi-device filesystems.

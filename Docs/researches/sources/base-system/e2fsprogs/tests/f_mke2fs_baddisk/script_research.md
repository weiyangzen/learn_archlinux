# Research: sources/base-system/e2fsprogs/tests/f_mke2fs_baddisk/script

Source group: `group-001753-111790839185`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_mke2fs_baddisk/script`

### Purpose
This test verifies that `mke2fs` fails when run against a deliberately broken device-mapper block device (`/dev/mapper/bad_disk`) whose entire mapping target is `error`.

### Important symbols and configuration
- `test_description`: Human-readable expectation (`mke2fs ... should fail`).
- `OUT=$test_name.log`: Per-test log file capturing command output.
- `dmsetup create -v bad_disk --table '0 1148681097 error'`: Creates a DM device where all I/O returns errors.
- `$MKE2FS /dev/mapper/bad_disk`: Action under test.
- `status`: Reused to check both DM setup success and `mke2fs` result.
- `dmsetup remove --retry bad_disk`: Cleanup with retry behavior.
- Result markers:
  - `touch $test_name.ok` on skip/success.
  - `ln -f $test_name.log $test_name.failed` on unexpected success.

### Dependencies
- Shell test harness variables: `test_name`, `MKE2FS`.
- System tools: `dmsetup`, `sleep`, `ln`, `touch`.
- Kernel/device-mapper support and permission to create/remove DM devices.

### Integration role
This is a negative-path regression test in the e2fsprogs suite, ensuring `mke2fs` does not silently succeed on a completely failing block device. It strengthens failure-handling coverage for filesystem creation tooling.

### Risks and edge cases
- Environment-dependent skip: if `dmsetup create` fails, test is skipped, reducing coverage.
- Hardcoded DM table size (`1148681097`) may be arbitrary and could be brittle across constrained test environments.
- Fixed `sleep 1` before removal may hide timing-sensitive cleanup issues.
- Reusing `status` is simple but easy to misread during maintenance.

### Study notes
- The pass condition is inverted from normal “command success” tests: here, `mke2fs` must return non-zero.
- Skip behavior is explicit and treated as non-failure (`.ok` file), indicating test infrastructure expects missing DM capability in some environments.
- Failure artifact preserves the log via symlink for postmortem analysis.


# Research: sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negative/usermod.test

Source group: `group-008065-bde9e5f80f00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negative/usermod.test`

### Purpose
Negative test for `usermod`: verifies behavior when `-f` (inactive days) is given an invalid negative value (`-2`). It ensures:
- command fails,
- exit status is exactly `3`,
- stderr matches expected usage output,
- account database files remain unchanged.

### Important symbols / configuration
- `set -e`: fail fast on unexpected command failures.
- `log_start`, `log_status` from `../../../common/log.sh`: standardized test lifecycle logging.
- `save_config`, `change_config`, `restore_config` from `../../../common/config.sh`: snapshot/prepare/restore system account-file test state.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure marking on abnormal exit.
- Captured command:
  - `usermod -f -2 foo 2>tmp/usermod.err`
  - Success is treated as test failure (`&& exit 1`).
- Assertions:
  - `test "$status" = "3"`
  - `diff -au data/usermod.err tmp/usermod.err`
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- Shell + coreutils (`diff`, `cat`, `rm`, `test`).
- `usermod` binary from shadow utilities.
- Local harness files/scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
  - expected stderr fixture `data/usermod.err`.
- Writable `tmp/` directory for stderr capture.

### Integration role
Part of shadow’s usermod regression/validation suite, specifically invalid-argument handling for `-f`. It guards CLI contract (usage text + exit code semantics) and no-side-effect guarantees on authentication/account files.

### Risks / fragility
- Exit code `3` is implementation-specific; can break if project changes exit-code mapping.
- Full stderr `diff` is brittle to wording/formatting/localization changes.
- Assumes deterministic environment and fixture alignment (`data/usermod.err`).
- Test touches `/etc/*` via harness-managed config; cleanup correctness is critical.

### Study notes
- The idiom `cmd && exit 1 || { status=$?; }` intentionally captures failing status while rejecting unexpected success.
- This test validates both functional failure and safety property (no file mutation), which is stronger than message-only checks.



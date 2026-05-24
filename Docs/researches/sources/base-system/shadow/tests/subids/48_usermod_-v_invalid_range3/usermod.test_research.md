# Research: sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/usermod.test

Source group: `group-007166-1191feadcbfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config.txt`

### Purpose
Defines a synthetic account/group state used by this test case, especially inconsistencies across `/etc/group` vs `/etc/gshadow`, to validate that `usermod -v` parse failures do not mutate identity databases.

### Important symbols/configuration
- Repeated declarations for `user foo` across multiple group relationships:
  - member-only in `users` (only `/etc/group`)
  - member-only in `tty` (only `/etc/gshadow`)
  - member in `floppy`
  - admin in `disk`
  - admin+member in `fax`
  - admin+member in `cdrom` (only `/etc/gshadow`)
- Intentional “only in …” asymmetry is key test data for robustness against partial group metadata alignment.

### Dependencies
- Consumed indirectly by shared test harness (`change_config`) from `../../common/config.sh`.
- Paired with baseline files under `config/etc/*` used later for file immutability checks.

### Integration role
Acts as fixture input for the `usermod.test` script in this directory. It helps ensure the test environment is non-trivial so accidental writes to group/gshadow/subid files are detectable.

### Risks
- If fixture loading logic changes upstream, these asymmetries may no longer be applied as intended.
- Ambiguous human-readable format in this file may be brittle if parser expectations in harness scripts change.

### Study notes
- This fixture emphasizes negative-test discipline: even with complex group topology, invalid CLI input must fail early and leave all auth/subid state untouched.

---

## FILE: `sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/usermod.test`

### Purpose
Regression/negative test verifying `usermod -v '' foo` (empty subordinate-ID range) fails with the expected exit code and error output, and performs no file modifications.

### Important symbols/configuration
- `set -e`: fail fast on unexpected command errors.
- Harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle:
  - `save_config` → `change_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure
- Core assertion flow:
  - Run: `usermod -v '' foo 2>tmp/usermod.err`
  - Expect non-zero; capture `$status`; assert `"$status" = "3"`
  - Validate stderr via `diff -au data/usermod.err tmp/usermod.err`
- Immutability checks with `../../common/compare_file.pl` for:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`

### Dependencies
- System binary: `usermod` (shadow tools).
- Test harness functions from common scripts (`log_start`, `log_status`, config save/restore).
- Expected stderr golden file: `data/usermod.err`.
- Perl comparator script: `../../common/compare_file.pl`.
- Writable temp path: `tmp/usermod.err`.

### Integration role
Part of shadow’s subids test suite (`tests/subids`), specifically case `48_usermod_-v_invalid_range3`; enforces CLI validation contract and side-effect safety for subordinate UID/GID management paths.

### Risks
- Exit code `3` is an implementation contract; upstream behavioral/code changes could break this strict assertion.
- Error text diff is exact, so wording/localization changes may cause false negatives.
- Relies on harness-controlled `/etc/*` test redirection; if isolation fails, checks may become unsafe or flaky.

### Study notes
- Good example of negative testing pattern: check failure code, check message, then verify all related state files remain byte-equivalent.
- The `&& exit 1 || { status=$?; }` construct is deliberate to invert success/failure expectation under `set -e`.


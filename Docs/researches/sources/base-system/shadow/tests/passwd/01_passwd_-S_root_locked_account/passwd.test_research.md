# Research: sources/base-system/shadow/tests/passwd/01_passwd_-S_root_locked_account/passwd.test

Source group: `group-006835-97c8035b14da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/01_passwd_-S_root_locked_account/passwd.test`

### Purpose
Shell test validating that `passwd -S foo` reports account status correctly (scenario name indicates a locked account) and does not mutate account database files.

### Important symbols / configuration
- `set -e`: abort on first failing command.
- `cd $(dirname $0)`: forces relative paths to resolve from test directory.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test helpers.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `change_config` / `restore_config`: snapshot, apply test fixture config, then restore system state.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: exit trap ensures rollback and failure log unless explicitly cleared.
- Core check:
  - `passwd -S foo > tmp/passwd.out`
  - `diff -au data/passwd.out tmp/passwd.out` against golden output.
- Invariant checks:
  - `compare_file.pl` verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` match fixture copies (no unintended edits).

### Dependencies
- Runtime tools: `passwd`, `diff`, `cat`, `rm`, POSIX `sh`.
- Project helpers: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Test data/layout: `data/passwd.out`, `tmp/`, `config/etc/*`.

### Integration role
Part of Shadow’s passwd test suite; acts as a behavioral + non-regression test for status-reporting mode (`-S`) under root, while also guarding against accidental writes to account files.

### Risks / edge considerations
- Relies on exact text match of `passwd -S` output; may be brittle across locale or distro-specific format changes.
- Uses real `/etc/*` paths via helper-driven config switching; safety depends entirely on correctness of `save_config/change_config/restore_config`.
- Trap uses signal `0` (`EXIT`); if helper scripts fail early, restoration behavior is critical.

### Study notes
- This test combines output assertion and filesystem immutability checks, which is useful for read-only command modes.
- The explicit trap clear (`trap '' 0`) after success prevents double-restore side effects.
- Good reference pattern for legacy shell tests that need deterministic cleanup around privileged account tooling.


# Research: sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/usermod.test

Source group: `group-008188-466b40b9e14e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config.txt`
- **Purpose**: Declares test precondition state: user `foo` must already exist with UID `1000`.
- **Important symbols/configuration**: Single requirement line (`user foo exists, UID 1000`), likely consumed by the surrounding test harness/setup tooling.
- **Dependencies**: Depends on harness logic that interprets this config format.
- **Integration role**: Establishes baseline identity data before running `usermod -l bar foo`.
- **Risks**: If fixture provisioning fails or UID differs, later ownership/permission checks in the script can fail for reasons unrelated to mailbox-move behavior.
- **Study notes**: Confirm where this format is parsed (likely in `tests/.../common` tooling) to understand strictness (exact UID required vs advisory).

### FILE: `sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/test`
- **Purpose**: Opaque from provided content; contains only `toto`.
- **Important symbols/configuration**: No actionable test logic here.
- **Dependencies**: Unknown without harness documentation.
- **Integration role**: Possibly a marker/sentinel file for test discovery, but not provable from this snippet alone.
- **Risks**: Ambiguous intent; if harness expects structured metadata, malformed content could be ignored or cause subtle selection issues.
- **Study notes**: Inspect sibling test directories and harness loader rules to determine expected semantics of this `test` file.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/usermod.test`
- **Purpose**: End-to-end regression test for `usermod -l` renaming behavior, specifically mailbox migration from `/var/mail/foo` to `/var/mail/bar`.
- **Important symbols/configuration**:
  - Shell safety: `set -e`.
  - Shared harness includes: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Failure trap cleans config and mail files: `trap ... 0`.
  - Core operation: `usermod -l bar foo`.
  - Validation artifacts:
    - `/etc/passwd` vs `data/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `data/shadow`
    - `/etc/gshadow` vs `config/etc/gshadow`
    - mailbox existence/removal checks
    - mailbox perms via `stat --printf ...` diffed to `data/mailbox.perms`.
- **Dependencies**:
  - Root/system privileges to modify `/etc/*`, `/var/mail/*`, and run `usermod`.
  - Perl comparator `../../../common/compare_file.pl`.
  - GNU-style `stat --printf`, `diff`, `chown`, and valid `mail` group.
  - Pre-existing user `foo` (from `config.txt` fixture).
- **Integration role**: Verifies that rename updates account databases and performs filesystem mailbox move with expected ownership/mode, guarding against regressions in usermod mailbox-handling logic.
- **Risks**:
  - Environment sensitivity (mail spool path hardcoded to `/var/mail`, group naming `mail`, platform-specific `stat` output format).
  - Potential flakiness if prior state leaks or if trap cleanup is bypassed by external interruption.
  - Comparisons rely on exact expected files; unrelated distro defaults can fail test.
- **Study notes**:
  - Read `common/config.sh` to confirm how `/etc` is sandboxed or swapped for tests.
  - Inspect expected files under `data/` and `config/etc/` for exact deltas introduced by rename.
  - Compare with nearby `usermod` tests to map coverage boundaries (rename-only vs UID/home/mail behaviors).


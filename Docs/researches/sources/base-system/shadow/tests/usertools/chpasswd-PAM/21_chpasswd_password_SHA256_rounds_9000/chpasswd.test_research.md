# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/chpasswd.test

Source group: `group-007626-1d11e21fe242`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/chpasswd.test`

**Purpose**
- End-to-end PAM test verifying `chpasswd` can hash passwords with SHA256 and honor an explicit rounds value (`9000`).
- Confirms account DB consistency after password updates.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- `cd $(dirname $0)`: run relative to test directory.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Harness lifecycle calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure.
- Core command under test:
  - `chpasswd --crypt-method SHA256 -s 9000`
- Verification:
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixtures.
  - `grep` asserts `nobody` shadow entry contains `:$5$rounds=9000$` (`$5$` = SHA256 crypt id).

**Dependencies**
- Runtime tools: `chpasswd`, `grep`, `sh`.
- Test utilities: `compare_file.pl`, shared `config.sh`/`log.sh`.
- Test fixture files under `config/etc/*` and `data/shadow`.

**Integration role**
- Part of `chpasswd-PAM` test matrix, specifically scenario `21_*SHA256_rounds_9000`.
- Validates crypt-method/rounds option plumbing from CLI through PAM/shadow backend.

**Risks / fragility**
- Assumes `nobody` and `lp` accounts exist in the test environment fixture.
- Full-file shadow comparison can be brittle if salts/timestamps are nondeterministic (depends on harness behavior in unseen helpers).
- Relies on exact shadow format substring (`rounds=9000`) for verification.

**Study notes**
- This test checks both behavioral outcome (password change) and format-level crypt metadata.
- Good reference for expected SHA256 shadow prefix and how this suite performs environment-safe mutation + restore.


# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/19_chpasswd_password_SHA256/chpasswd.test

Source group: `group-007618-0919f160bcdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/19_chpasswd_password_SHA256/chpasswd.test`

**Purpose**
- Validates that `chpasswd` with PAM can update passwords using `--crypt-method SHA256`.
- Ensures only expected account databases are changed and match golden test fixtures.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh` for environment snapshot/restore and test config mutation.
  - `../../../common/log.sh` for structured test logging.
- `log_start`, `log_status`: mark lifecycle and pass/fail status.
- `save_config` / `restore_config` / `change_config`: isolate system file state for test safety.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default exit handler to report failure and restore state; cleared on success with `trap '' 0`.

**Dependencies**
- Runtime tools: `sh`, `chpasswd`, `echo`, `trap`.
- Project utility: `../../../common/compare_file.pl`.
- Fixture files:
  - `config/etc/passwd`
  - `config/etc/group`
  - `data/shadow`
  - `config/etc/gshadow`

**Integration role**
- Part of `shadow` utility PAM-focused regression tests (`chpasswd-PAM` suite).
- Specifically covers SHA-256 hash generation path and verifies consistency across `passwd/group/shadow/gshadow` after mutation.

**Risks / edge cases**
- Touches real `/etc/*` paths; relies heavily on test harness isolation correctness.
- Hash output in `/etc/shadow` may be sensitive to PAM/libcrypt behavior differences across environments; fixture strictness can cause portability flakes.
- Uses `echo` pipeline for credentials; whitespace/newline handling is shell-dependent but standard here.

**Study notes**
- This is a stateful integration test, not a unit test.
- Success condition is exact file comparison against fixtures, indicating deterministic expected post-state.
- The trap pattern is central: failure path restores config automatically; success path explicitly logs success, restores, then disables failure trap.


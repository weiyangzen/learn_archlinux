# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/18_chgpasswd_password_DES/chgpasswd.test

Source group: `group-005704-961074b34d70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/18_chgpasswd_password_DES/chgpasswd.test`

**Purpose**
- Regression/integration test verifying `chgpasswd` accepts `--crypt-method DES` and updates account passwords accordingly.
- Ensures only expected auth DB files change under test-managed config state.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- `cd $(dirname $0)`: runs relative paths from test directory.
- Sourced helpers:
  - `../../../common/config.sh` (environment setup, `save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Lifecycle control:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup + failure status on exit.
  - Explicit success path resets trap with `trap '' 0`.
- Core test action:
  - Pipes two user/password pairs to `chgpasswd --crypt-method DES`:
    - `nogroup:test`
    - `lp:test2`
- Assertions via `../../../common/compare_file.pl` against expected fixtures:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

**Dependencies**
- Runtime tools: `sh`, `chgpasswd`, Perl interpreter (for `compare_file.pl`), and writable test target files.
- Test framework internals: shared `config.sh`, `log.sh`, and fixture files under `config/` and `data/`.

**Integration role**
- Part of shadow suite’s `grouptools/chgpasswd` coverage.
- Validates crypt-method-specific behavior (DES) while also checking no unintended drift in passwd/group/shadow/gshadow content.

**Risks / caveats**
- DES behavior may vary if system/build disables legacy DES hashing support; test can fail due to platform policy rather than code regression.
- Uses real `/etc/*` paths as seen in script; correctness depends on test harness isolation/chroot/container redirection.
- Account names `nogroup`/`lp` assume fixture-controlled baseline; mismatched fixture state breaks determinism.

**Study notes**
- This test is fixture-driven end-to-end validation, not unit-level hashing verification.
- The strongest signal is full-file comparison after operation, which checks both targeted updates and non-target stability.
- Trap pattern is important: cleanup is guaranteed on failure and explicitly neutralized after success.


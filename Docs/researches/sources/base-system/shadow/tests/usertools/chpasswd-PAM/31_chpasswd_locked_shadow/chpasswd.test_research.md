# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/chpasswd.test

Source group: `group-007666-2e1f9096777e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/chpasswd.test`

### Purpose
Regression test for `chpasswd -e` behavior when `/etc/shadow` is locked (`/etc/shadow.lock` exists). It verifies that password updates are refused, an error is emitted, and account database files remain unchanged.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- `log_start`, `log_status` from `../../../common/log.sh`: test lifecycle logging.
- `save_config`, `change_config`, `restore_config` from `../../../common/config.sh`: snapshot/prepare/restore system account files.
- `trap '... restore_config; rm -f /etc/shadow.lock' 0`: cleanup and failure marking on exit.
- Test action:
  - `touch /etc/shadow.lock`
  - Pipe two encrypted-password entries to `chpasswd -e`
  - Capture stderr to `tmp/chpasswd.err`
  - Expect non-zero exit (`status` should be `1`)
- Output assertion: `diff -au data/chpasswd.err tmp/chpasswd.err`
- State assertions: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- Shell environment with permission to manipulate `/etc/*` and lock file.
- Shadow suite binaries (`chpasswd`).
- Test harness helpers under `tests/common/`.
- Expected stderr fixture: `data/chpasswd.err`.
- Perl comparator: `../../../common/compare_file.pl`.

### Integration role
Part of `chpasswd-PAM` tests, specifically case `31_chpasswd_locked_shadow`, validating lock-handling safety in the usertools path. It protects against partial writes or silent success while shadow is locked.

### Risks / fragility
- Requires privileged execution; unsafe outside isolated test env/container.
- Exact stderr diff can be brittle across localization/version message changes.
- Uses real `/etc` paths; correctness depends on harness isolation and reliable `restore_config`.
- Exit code assertion is strict (`1`); implementation changes in error codes could break test semantics.

### Study notes
- This test checks both behavior (`status`, stderr) and invariants (no file mutations), which is strong for safety-sensitive tooling.
- `trap` ensures cleanup even on failures; explicit `rm -f /etc/shadow.lock` before assertions avoids false positives from lingering lock state.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/config.txt`

### Purpose
No content provided (empty file). Likely a placeholder for per-test configuration in this suite layout.

### Important symbols / configuration
- None.

### Dependencies
- None directly from file contents.

### Integration role
May satisfy test harness conventions expecting a `config.txt` artifact in each case directory, even when no overrides are needed.

### Risks / fragility
- Empty file can be confusing if readers expect active config; low functional risk.

### Study notes
- Treat as structural metadata unless referenced elsewhere by harness code.


# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA512/02_chgpasswd.test

Source group: `group-005161-14305554f880`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA512/01_chpasswd.test`

### Purpose
Validates `chpasswd` behavior under the `login.defs_SHA512` test setup by piping a `user:password` pair and asserting expected `/etc/*` account database state.

### Important symbols / configuration
- `set -e`: fail fast on any non-zero command.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness helpers.
- `save_config` / `restore_config`: snapshot and rollback system config/files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures failure logging + cleanup on exit.
- `change_config`: applies test-specific configuration (likely SHA512-related via directory context).
- `echo nobody:test | chpasswd`: operation under test.
- `compare_file.pl` checks:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `01_chpasswd/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

### Dependencies
- Shadow utilities: `chpasswd`.
- Test harness scripts in `tests/common/` (`config.sh`, `log.sh`, `compare_file.pl`).
- Expected fixture files in `config/etc/*` and `01_chpasswd/shadow`.

### Integration role
Acts as a regression test in the crypto/password suite, confirming only expected files/fields change after password update input and that the resulting hash/state matches fixture expectations for this config profile.

### Risks / edge observations
- Log text says “Create user test1 (useradd test1)...” but command uses `nobody:test | chpasswd`; message and action are inconsistent.
- Test correctness depends on baseline account presence (`nobody`) and deterministic fixture alignment.
- Uses direct `/etc/*` comparisons, so environment isolation is critical.

### Study notes
- Compare this with sibling tests to confirm whether `change_config` enforces SHA512 globally.
- Verify whether mismatch in status message is intentional legacy text or stale copy/paste.

---

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA512/02_chgpasswd.test`

### Purpose
Checks group password update flow with `chgpasswd` in the same `login.defs_SHA512` configuration context, then verifies resulting account database files.

### Important symbols / configuration
- Same harness pattern as file 1: `set -e`, `save_config`, exit `trap`, `change_config`, success/failure logging.
- Operation under test: `echo nogroup:test | chgpasswd`.
- `compare_file.pl` checks:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `02_chgpasswd/gshadow` vs `/etc/gshadow` (primary expected delta)

### Dependencies
- Shadow utility: `chgpasswd`.
- Shared harness and fixtures (`config.sh`, `log.sh`, `compare_file.pl`, expected files).

### Integration role
Provides coverage for group-password handling (gshadow path) under the same crypt configuration family, complementing `chpasswd` user-password coverage.

### Risks / edge observations
- Relies on existence and expected state of `nogroup`.
- Full-file comparisons can be brittle if unrelated metadata ordering/format changes.
- As with other tests, direct `/etc/*` interaction requires controlled test environment.

### Study notes
- Good pair with `01_chpasswd.test`: together they separate user password (`/etc/shadow`) and group password (`/etc/gshadow`) mutation paths.
- If failures occur, inspect whether `change_config` altered hash method assumptions vs fixture expectations.


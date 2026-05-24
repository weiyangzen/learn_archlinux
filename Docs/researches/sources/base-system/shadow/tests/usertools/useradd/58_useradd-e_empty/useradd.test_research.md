# Research: sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/useradd.test

Source group: `group-007925-793a650c0a96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/config.txt`

### Purpose
Defines the initial account/group database state for test case `58_useradd-e_empty`, focused on `useradd -e ""` behavior.

### Important Symbols / Configuration
- Commented credential hints:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Group membership/admin matrix for user `foo`, intentionally split across files:
  - In `/etc/group` only: `users`
  - In `/etc/gshadow` only: `tty`
  - Member: `floppy`
  - Admin: `disk`
  - Admin + member: `fax`
  - Admin + member in `/etc/gshadow` only: `cdrom`

### Dependencies
- Consumed by the shared test harness (`change_config`/restore flow) from the `shadow` test framework.

### Integration Role
Acts as fixture metadata to validate consistency handling between `/etc/group` and `/etc/gshadow` when account creation is performed with an empty expiry argument.

### Risks
- Cross-file asymmetry (group vs gshadow) is deliberate but brittle; parser/harness assumptions could break if format changes.
- Password hints in plaintext comments are test-only and should never be reused outside isolated test environments.

### Study Notes
- This fixture stresses edge conditions in group database reconciliation, not just user creation.
- Useful for understanding expected behavior when group/admin entries exist in only one of the two group backends.

---

## `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/useradd.test`

### Purpose
Validates that `useradd` accepts an empty expiry value via `-e ""` and updates account databases exactly as expected.

### Important Symbols / Configuration
- `set -e`: fail fast on command errors.
- `log_start`, `log_status`: standardized test logging.
- `save_config`, `change_config`, `restore_config`: fixture lifecycle management.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on exit unless cleared.
- Core test action: `useradd -e "" foo`.
- Verification: `compare_file.pl` against expected `data/{passwd,group,shadow,gshadow}`.

### Dependencies
- `../../../common/config.sh`
- `../../../common/log.sh`
- `../../../common/compare_file.pl`
- System tools/accounts database: `useradd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Integration Role
Part of the `shadow` usertools regression suite; specifically guards CLI parsing and account DB side effects for empty expiry-date input.

### Risks
- Requires privilege/environment where modifying `/etc/*` is permitted; unsuitable for unprivileged or non-isolated runs.
- Exact-file comparison is strict; unrelated formatting or ordering changes can cause failures.
- `trap ... 0` pattern depends on correct trap reset (`trap '' 0`) to avoid false failure logs after success.

### Study Notes
- Good reference for “argument accepted but semantically empty” test design.
- Demonstrates full-state validation (all four account files), not just return code checking.



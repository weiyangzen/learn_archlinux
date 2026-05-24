# Research: sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/groupadd.test

Source group: `group-006102-b6aefe4cce5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/config.txt`

### Purpose
Defines the intended account/group state for this test scenario, especially nuanced membership/admin relationships across `/etc/group` and `/etc/gshadow`.

### Important Symbols / Configuration
- Credentials are documented in comments (root/myuser), with “no testsuite password”.
- User `foo` relationship matrix:
  - Member of `users` only in `/etc/group`
  - Member of `tty` only in `/etc/gshadow`
  - Member of `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only in `/etc/gshadow`

### Dependencies
- Depends on test harness conventions that consume `config/` fixture files (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`) used by the test.
- Semantically tied to shadow-utils handling of split authority between `group` and `gshadow`.

### Integration Role
Serves as scenario documentation/input context for `24_groupadd_2_groups`, ensuring the environment is non-trivial before running `groupadd` behavior checks.

### Risks
- Drift risk: comments and actual fixture files can diverge.
- Sensitive-looking password strings are present (even if test-only), which can be mistaken for real secrets.
- Mixed `/etc/group` vs `/etc/gshadow` membership/admin state may hide subtle assumptions in downstream comparisons.

### Study Notes
- This file is descriptive; verification is done by file comparisons in the `.test` script.
- The scenario appears designed to ensure unrelated complex group metadata is unchanged after a failing `groupadd` call.

---

## `sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/groupadd.test`

### Purpose
Validates that `groupadd` rejects creation when multiple group names are provided (`groupadd group1 group2`), with correct exit status and error output, and with no mutation of account databases.

### Important Symbols / Configuration
- `set -e`: fail fast for unexpected command failures.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle/control:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertions:
  - Command must fail; success path forces `exit 1`.
  - Captured `status` must equal `2`.
  - `tmp/groupadd.err` must match `data/groupadd.err` via `diff -au`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match expected fixtures using `compare_file.pl`.

### Dependencies
- Runtime tools: `groupadd`, `diff`, `cat`, shell builtins.
- Test framework scripts and helper Perl comparator.
- Fixture directories: `config/`, `data/`, `tmp/`.

### Integration Role
Acts as a regression/contract test in shadow’s `grouptools/groupadd` suite for argument validation and non-destructive failure behavior.

### Risks
- Hard-coded expected status `2` may vary if implementation/error-mapping changes.
- Exact stderr diff is brittle across wording/localization/version differences.
- Uses real `/etc/*` paths under test harness redirection; harness failure could make this unsafe outside controlled environment.

### Study Notes
- The echoed text mentions `-g 4294967295` but command actually tests multiple positional groups; message appears stale/copy-paste.
- Strong invariant: failed command must leave all auth/group databases unchanged, not just report an error.


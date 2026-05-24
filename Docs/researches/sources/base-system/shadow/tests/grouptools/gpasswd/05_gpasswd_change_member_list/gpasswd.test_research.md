# Research: sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/gpasswd.test

Source group: `group-005762-61508b3e6e63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/config.txt`

### Purpose
Defines the initial test fixture context for a `gpasswd` membership-change scenario.

### Important symbols / configuration
- Commented credential notes:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- State note:
  - `user foo, in group users`

These lines indicate expected baseline identities/group membership for the test environment, but no executable directives are present.

### Dependencies
- Consumed indirectly by the test harness/config tooling (likely via `change_config` in common scripts).
- Relies on external fixture-loading behavior not shown here.

### Integration role
Acts as human-readable fixture metadata paired with this test case directory, helping align expected account/group state before `gpasswd -M` is run.

### Risks
- Drift risk if comments no longer match actual fixture state.
- No machine-validated structure in this file itself; correctness depends on external setup scripts.

### Study notes
- Treat as declarative context, not logic.
- Verify where `change_config` reads/derives concrete `/etc/*` fixtures when tracing failures.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/gpasswd.test`

### Purpose
Executes and validates a regression test: `gpasswd` should replace a group member list (described as “2 -> 1 group”) using `gpasswd -M foo users`.

### Important symbols / configuration
- `set -e`: abort on first command failure.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle and safety:
  - `save_config`
  - `trap '... restore_config' 0` (restore on exit/failure)
  - `change_config`
  - explicit `restore_config` on success and `trap '' 0` to clear trap.
- Core action:
  - `gpasswd -M foo users`
- Assertions via file comparison:
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- External commands: `gpasswd`, shell utilities.
- Perl comparator: `../../../common/compare_file.pl`.
- Common test framework functions from sourced scripts (`log_start`, `log_status`, config save/restore/change functions).
- Requires privileged/system-level file manipulation (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`).

### Integration role
This is an end-to-end grouptools test in the shadow suite, validating both direct target files (`group`/`gshadow`) and non-target account files (`passwd`/`shadow`) for unintended changes.

### Risks
- Environment-sensitive: mutates real `/etc/*` during run; isolation is critical.
- Trap is only on signal `0` (EXIT); behavior on abrupt termination outside shell control may leave state dirty.
- Test title says “2 -> 1 group,” but fixture detail is sparse in this file; mismatch risk if setup assumptions change.
- Hardcoded relative paths make directory layout coupling strict.

### Study notes
- Useful pattern: assert non-regression by checking files expected to remain unchanged (`passwd`, `shadow`) alongside changed ones.
- To debug failures, inspect `data/group` and `data/gshadow` expected outputs first, then trace `change_config` fixture preparation.


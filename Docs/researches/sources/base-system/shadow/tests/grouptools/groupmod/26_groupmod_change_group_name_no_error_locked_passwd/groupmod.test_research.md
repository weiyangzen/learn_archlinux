# Research: sources/base-system/shadow/tests/grouptools/groupmod/26_groupmod_change_group_name_no_error_locked_passwd/groupmod.test

Source group: `group-006256-226ffc61a381`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/26_groupmod_change_group_name_no_error_locked_passwd/groupmod.test`

### Purpose
Validates that `groupmod` does **not** fail on a group-name-only change when `/etc/passwd` is locked.  
Specifically tests behavior for `groupmod -n bar foo`: rename group without changing passwd-related data.

### Important symbols / configuration
- `set -e`: aborts on first failing command.
- `log_start`, `log_status`: test lifecycle logging from shared helpers.
- `save_config` / `restore_config`: snapshot and restore system account files for isolation.
- `trap '... restore_config; rm -f /etc/passwd.lock' 0`: failure-safe cleanup and lock removal on exit.
- `change_config`: prepares fixture state before test actions.
- Lock simulation: `touch /etc/passwd.lock`.
- Assertion target:
  - `/etc/passwd` unchanged (`config/etc/passwd` vs `/etc/passwd`)
  - `/etc/group` updated (`data/group` expected)
  - `/etc/shadow` unchanged
  - `/etc/gshadow` updated (`data/gshadow` expected)

### Dependencies
- Shell + coreutils (`touch`, `rm`, `cd`, `echo`).
- Shadow tool under test: `groupmod`.
- Shared test infra:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- Requires permission to manipulate `/etc/*` test files/locks (typically controlled test environment).

### Integration role
Part of Shadow’s `grouptools/groupmod` regression suite, enforcing lock-check scope: passwd lock should matter only when passwd content would change. This protects behavior from overbroad lock handling in future code changes.

### Risks / fragility
- Uses real `/etc/passwd.lock`; unsafe outside isolated test environment.
- Assumes fixture entities (`foo` group, expected files under `config/` and `data/`) are correctly provisioned by `change_config`.
- `set -e` can hide later diagnostics after first failure.
- Trap logs `FAILURE` unless explicitly cleared at end; relies on final `trap '' 0`.

### Study notes
- This is a negative-lock-interference test: lock exists, operation still expected to succeed.
- Key invariant is selective file mutation:
  - rename affects `group`/`gshadow`
  - does not touch `passwd`/`shadow`
- Useful reference when reviewing code paths that gate `groupmod` on passwd lock checks.


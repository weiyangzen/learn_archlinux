# Research: sources/base-system/shadow/tests/grouptools/groupmod/01_groupmod_change_gid/groupmod.test

Source group: `group-006161-304895292f27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/01_groupmod_change_gid/config.txt`

### Purpose
Defines the initial fixture state for this test case: a group named `foo` with GID `1000`.

### Important Symbols / Configuration
- `group foo, GID 1000`: declarative input used by shared test setup (`change_config`) to materialize account database state.

### Dependencies
- Consumed indirectly by common test harness scripts in `tests/common` (not shown), likely transformed into `/etc/group` test data before execution.

### Integration Role
- Serves as the baseline precondition for `groupmod.test`, which then mutates `foo` to GID `1001` and validates file-level outcomes.

### Risks
- If fixture parsing rules in shared helpers change, this minimal line may silently stop producing expected system files.
- No explicit users or supplementary group memberships here, so it does not exercise GID-change side effects on related records.

### Study Notes
- Useful as a minimal reproducible fixture: single group, single mutable attribute (GID).
- Good anchor case when comparing against more complex `groupmod` tests (rename, non-unique GID, conflicting IDs).

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/01_groupmod_change_gid/groupmod.test`

### Purpose
End-to-end regression test verifying `groupmod -g` updates a group’s GID while leaving unrelated account database files unchanged.

### Important Symbols / Configuration
- `set -e`: hard-fail on command errors.
- `. ../../../common/config.sh` and `. ../../../common/log.sh`: imports environment mutation and logging helpers.
- `save_config` / `restore_config`: snapshot and rollback of account files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup + failure status on premature exit.
- `change_config`: applies test fixture (from `config.txt`).
- Core operation: `groupmod -g 1001 foo`.
- Assertions via `compare_file.pl`:
  - `/etc/passwd` vs `config/etc/passwd` (expected unchanged)
  - `/etc/group` vs `data/group` (expected changed)
  - `/etc/shadow` vs `config/etc/shadow` (expected unchanged)
  - `/etc/gshadow` vs `config/etc/gshadow` (expected unchanged)
- Success path ends with `log_status ... "SUCCESS"`, `restore_config`, and clears trap.

### Dependencies
- Runtime tools: `groupmod`, Perl compare helper (`compare_file.pl`), shell.
- Shared harness modules: `common/config.sh`, `common/log.sh`.
- Golden files under `config/` and `data/` directories in this test case.

### Integration Role
- Part of Shadow’s grouptools test suite; validates one atomic behavior of `groupmod`.
- Confirms both mutation correctness (`/etc/group`) and non-regression on adjacent auth databases.

### Risks
- Test mutates real `/etc/*` paths in its environment; relies heavily on harness isolation/chroot/container correctness.
- Uses strict full-file equality checks, so unrelated formatting/order differences can cause brittle failures.
- Does not verify secondary impacts (e.g., filesystems/ACLs keyed by numeric GID, existing memberships in other contexts).

### Study Notes
- Pattern demonstrates standard Shadow test lifecycle: `save -> change -> act -> compare -> restore`.
- The explicit unchanged-file checks are as important as the changed-file check; they encode non-interference guarantees.
- For deeper coverage, pair with tests for GID collisions (`-o` behavior), nonexistent groups, and in-use GID transitions.


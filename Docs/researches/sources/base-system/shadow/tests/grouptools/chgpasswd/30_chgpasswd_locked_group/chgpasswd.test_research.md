# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/chgpasswd.test

Source group: `group-005734-ff207860efbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/chgpasswd.test`

### Purpose
Validates that `chgpasswd -e` fails safely when `/etc/group` is lock-protected (`/etc/group.lock` exists), and that no account database files are modified on failure.

### Important symbols / configuration
- `set -e`: aborts on unexpected command failures.
- `log_start`, `log_status`: test lifecycle logging (from `../../../common/log.sh`).
- `save_config`, `change_config`, `restore_config`: test fixture setup/teardown for `/etc/{passwd,group,shadow,gshadow}` (from `../../../common/config.sh`).
- `trap '... restore_config; rm -f /etc/group.lock' 0`: guarantees cleanup on exit and marks failure unless explicitly cleared.
- Lock trigger: `touch /etc/group.lock`.
- Test command:
  - Input via stdin: two group entries (`nogroup:test`, `lp:test2`)
  - Execution: `chgpasswd -e 2>tmp/chgpasswd.err`
  - Expected: non-zero exit, captured as `status`, then asserted `status == 1`.
- Error validation: `diff -au data/chgpasswd.err tmp/chgpasswd.err`.
- State integrity checks: `compare_file.pl` compares live `/etc/*` files to saved config baselines.

### Dependencies
- Runtime tools: `chgpasswd`, `diff`, `touch`, `cat`, shell utilities.
- Test helpers: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
- Golden error file: `data/chgpasswd.err`.
- Writable `tmp/` path for stderr capture.

### Integration role
Part of Shadow’s grouptools `chgpasswd` test suite; specifically a negative-path regression test for lock-handling behavior and transactional safety (no partial updates when lock is present).

### Risks / edge cases
- Requires privileges and direct writes to `/etc`; unsafe outside isolated test environments.
- Hard-codes expected exit status `1`; may fail if upstream changes status conventions.
- Error-message diff is exact; can be brittle across localization/message wording changes.
- Trap initially logs `FAILURE` on any exit; success path must call `log_status ... "SUCCESS"` and clear trap (`trap '' 0`) to avoid false failure logging.

### Study notes
- Good example of lock-file fault injection plus post-failure invariants.
- Demonstrates robust cleanup pattern: restore config + remove lock even on abrupt exits.
- Shows test style used in this suite: explicit status assertion, stderr golden diff, and full-file integrity verification.

---

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config.txt`

### Purpose
No content provided; likely a placeholder for per-test configuration overrides in this directory pattern.

### Important symbols / configuration
- Empty file (no directives/settings).

### Dependencies
- None observable from file content.

### Integration role
Non-functional in current state; test behavior is driven entirely by `chgpasswd.test` and shared common scripts.

### Risks / study notes
- If harness expects `config.txt`, emptiness is intentional but implicit; absence of comments may reduce discoverability for future maintainers.


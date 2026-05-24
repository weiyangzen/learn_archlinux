# Research: sources/base-system/shadow/tests/failures/userdel/09_userdel_open_shadow_failure/userdel.test

Source group: `group-005556-f01dbb6505b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/09_userdel_open_shadow_failure/config.txt`

**Purpose**
- Declares a minimal group fixture: `group foo, GID 1000`.
- Feeds `change_config`/test setup with a deterministic group entry for user/group deletion checks.

**Important symbols / configuration**
- `group foo, GID 1000`: test-specific identity data; likely consumed by shared fixture tooling to generate `/etc/group` state.

**Dependencies**
- Indirectly depends on the shared test harness (`common/config.sh`) that interprets this config format.

**Integration role**
- Provides initial account database state so `userdel foo` has relevant group metadata to validate rollback/no-change behavior under failure.

**Risks**
- Very sparse fixture: if parser expectations change (format, required user stanza), this can fail indirectly.
- GID `1000` may collide with assumptions in broader test environments if isolation is weak.

**Study notes**
- Useful to inspect sibling `config.txt` files to confirm grammar and whether `foo` user creation is implied elsewhere.

---

### FILE: `sources/base-system/shadow/tests/failures/userdel/09_userdel_open_shadow_failure/userdel.test`

**Purpose**
- Negative-path regression test: verifies `userdel` reports failure and leaves system account files unchanged when `/etc/shadow` cannot be opened for read/write.

**Important symbols / configuration**
- `set -e`: abort on unexpected command failure.
- `save_config` / `restore_config`: snapshot and restore account files around test.
- `trap '...FAILURE...; restore_config' 0`: guarantees cleanup on exit unless replaced at success end.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/shadow`
  - Runs `userdel foo` with stderr captured in `tmp/userdel.err`.
- Expected exit status: `1`.
- Expected error text checked by `diff -au data/userdel.err tmp/userdel.err`.
- Postcondition checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` to ensure no mutation.

**Dependencies**
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Shared fault-injection library: `open_RDWR_failure.so`.
- Comparator utility: `../../../common/compare_file.pl`.
- Golden error output: `data/userdel.err`.
- Requires runnable `userdel` binary in test environment.

**Integration role**
- Part of `shadow` failure-suite coverage for `userdel`; enforces atomicity/safe-fail behavior when critical auth DB access fails.
- Ensures both UX contract (error message + status code) and data integrity contract (no partial edits).

**Risks**
- Error-message diff is brittle to wording/localization changes.
- Hardcoded status `1` may break if error code semantics evolve.
- Relies on `LD_PRELOAD` behavior; can be sensitive to libc/linker/security policy differences.
- Uses real `/etc/*` paths (mitigated by harness), so isolation correctness is critical.

**Study notes**
- Check how `change_config` maps fixture files to `/etc/*` in test sandbox.
- Compare with other `userdel` failure tests to identify shared expectations vs. case-specific assertions.



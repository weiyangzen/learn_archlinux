# Research: sources/base-system/shadow/tests/failures/chage/05_chage_rename_shadow_failure/chage.test

Source group: `group-005184-4fbbf260de41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chage/05_chage_rename_shadow_failure/chage.test`

### Purpose
Negative test for `chage`: verifies behavior when updating `/etc/shadow` fails during rename/write path. It expects `chage -I 12 bin` to fail cleanly, return status `1`, emit a specific error message, and leave account database files unchanged.

### Important symbols / configuration
- `set -e`: abort on unhandled errors; script manually captures expected failing command status.
- `trap '... restore_config; chmod g+s /usr/bin/chage' 0`: cleanup on exit (both success/failure), and logs failure unless cleared.
- `save_config` / `change_config` / `restore_config`: imported helpers managing test fixture state.
- `LD_PRELOAD=../../../common/rename_failure.so FAILURE_PATH=/etc/shadow`: fault injection hook to force rename failure specifically for `/etc/shadow`.
- `chmod g-s /usr/bin/chage` then restore `chmod g+s`: toggles setgid bit around test execution.
- `diff -au data/chage.err tmp/chage.err`: golden-output check for exact expected stderr.
- `compare_file.pl ...`: post-condition checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` immutability.

### Dependencies
- Shared test infra: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/rename_failure.so`, `../../../common/compare_file.pl`.
- System binary and files: `/usr/bin/chage`, `/etc/{passwd,group,shadow,gshadow}`.
- Expected-output fixture: `data/chage.err`.

### Integration role
Part of Shadow’s failure-path regression suite for `chage`. Ensures error handling/reporting and non-corruption guarantees when privileged account DB updates cannot be committed.

### Risks / fragility
- Requires permission to modify `/usr/bin/chage` mode and system account files; environment-sensitive.
- Hardcoded paths and side effects on host files imply poor isolation unless run in dedicated test container/VM.
- `set -e` + manual `&& exit 1 || { status=$?; }` pattern is subtle; future edits may accidentally break intended control flow.
- Exact stderr diff can be brittle across localization/message wording changes.

### Study notes
- Key behavior under test is transactional safety: failure must not partially mutate NSS account databases.
- Preload-based fault injection is central: inspect `rename_failure.so` for exact syscall interception semantics when extending similar tests.
- The setgid toggle suggests this scenario specifically targets non-setgid execution path for `chage`.

---

## FILE: `sources/base-system/shadow/tests/failures/chage/05_chage_rename_shadow_failure/config.txt`

### Purpose
Defines minimal test fixture data used by `change_config` setup for this case.

### Important symbols / configuration
- `group foo, GID 1000`: adds a group entry in fixture configuration.

### Dependencies
- Consumed indirectly by common config tooling (`config.sh` helpers), not by direct parsing in `chage.test`.

### Integration role
Provides deterministic account/group baseline so post-failure file comparisons are meaningful.

### Risks / fragility
- Sparse fixture means assumptions about existing users/groups (e.g., `bin`) must be satisfied elsewhere in shared setup.
- If parser format changes in common tooling, this line format could silently break fixture generation.

### Study notes
- Keep fixture minimal in failure tests to reduce unrelated diffs.
- Cross-check with generated `config/etc/*` snapshots when debugging compare failures.


# Research: sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/userdel.test

Source group: `group-007542-ec08ca570246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/config.txt`

### Purpose
Placeholder config file for this test case directory; no content is provided in the work item.

### Important symbols / configuration
No symbols, variables, or configuration entries are present.

### Dependencies
None visible from file content itself.

### Integration role
Likely exists to satisfy test layout conventions (directory completeness), but this cannot be confirmed from the empty content alone.

### Risks
- Empty file can hide missing intended setup if maintainers expect local overrides.
- Readers may assume it is intentionally blank vs. accidentally incomplete.

### Study notes
- Verify in neighboring tests whether `config.txt` is used by harness tooling or merely conventional scaffolding.
- If unused, consider documenting that explicitly in test docs to reduce ambiguity.

---

## `sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/userdel.test`

### Purpose
Shell regression test ensuring `userdel` fails safely when `/etc/gshadow` is lock-protected via `/etc/gshadow.lock`.

### Important symbols / configuration
- `set -e`: aborts on unhandled command failures.
- `log_start`, `log_status`: structured test logging from `../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: environment/file-state control from `../../common/config.sh`.
- `trap '... restore_config; rm -f /etc/gshadow.lock' 0`: cleanup-on-exit with failure default.
- Expected failure status: `10`.
- Expected stderr golden file: `data/userdel.err`.
- State integrity checks against:
  - `config/etc/passwd`
  - `config/etc/group`
  - `config/etc/shadow`
  - `config/etc/gshadow`

### Dependencies
- Runtime tools: `userdel`, `diff`, `cat`, `touch`, `rm`, POSIX shell.
- Project utilities: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Writable system-like files under `/etc` (real or test-isolated environment).

### Integration role
Negative-path test in shadow’s usertools suite:
- Simulates lock contention (`/etc/gshadow.lock`).
- Confirms `userdel foo` does not proceed.
- Verifies both error signaling (exit code + stderr text) and no mutation of account databases.

### Risks
- Uses hardcoded `/etc/gshadow.lock`; unsafe if test isolation is not strict.
- Exit code `10` is contract-sensitive; upstream behavior changes could break test even if semantics remain acceptable.
- stderr diff is exact-text based, making it brittle to wording/localization changes.
- `set -e` plus grouped failure capture is subtle; future edits can accidentally bypass intended status handling.

### Study notes
- The test validates both behavioral and data-integrity guarantees, which is strong coverage for lock-handling regressions.
- The trap initially logs failure by default; success path must explicitly clear trap and log success (which this script does).
- Useful as a template for other lock-file contention tests in account-management commands.


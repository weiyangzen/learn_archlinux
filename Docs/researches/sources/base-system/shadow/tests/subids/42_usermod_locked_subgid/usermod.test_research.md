# Research: sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/usermod.test

Source group: `group-007142-f4bee3280556`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config.txt`

- **Purpose**: No content provided; likely a placeholder for per-test configuration overrides.
- **Important symbols/config**: None in file (empty).
- **Dependencies**: Indirectly tied to the test harness convention that reads `config.txt` in each test directory (cannot confirm loader from this snippet alone).
- **Integration role**: For this work item, behavior appears driven entirely by `usermod.test`; this file contributes no explicit runtime data.
- **Risks**: Empty config can hide implicit reliance on defaults from shared harness scripts, making behavior less self-documenting.
- **Study notes**: Verify in shared test framework whether empty `config.txt` is intentional/no-op or expected to carry fixture metadata.

---

### FILE: `sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/usermod.test`

- **Purpose**: Validates that `usermod -w` fails when `/etc/subgid` is lock-blocked (`/etc/subgid.lock` present), and that no account/subid files are modified.
- **Important symbols/configuration**:
  - `set -e`: fail-fast execution.
  - Sources shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config`: fixture lifecycle around system account files.
  - `trap '... restore_config; rm -f /etc/subgid.lock' 0`: cleanup and failure logging on exit.
  - Core assertion flow:
    - Create `/etc/subgid.lock`.
    - Run `usermod -w 100000-100000 foo`, expect failure.
    - Capture exit code and assert `status == 18`.
    - Diff stderr against golden file `data/usermod.err`.
    - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` against baseline fixtures via `compare_file.pl`.
- **Dependencies**:
  - Runtime tools: `sh`, `usermod`, `diff`, `cat`, `touch`, `rm`, `test`.
  - Test utilities: `compare_file.pl`, logging/config helper scripts, fixture files under `config/etc/*` and expected stderr in `data/usermod.err`.
- **Integration role**: Regression test in Shadow’s subid suite ensuring lock-file contention is handled with the expected error code/message and atomic non-modification of related identity databases.
- **Risks**:
  - Assumes exit code `18` is stable across builds/platforms; brittle if upstream remaps error codes.
  - Uses real `/etc/subgid.lock` path; requires strong sandbox/isolation to avoid host contamination.
  - `trap` initially logs failure unconditionally, then is cleared on success; if interrupted mid-run, logs may indicate failure even for external interruption rather than assertion failure.
- **Study notes**:
  - Confirm meaning of status `18` in Shadow error-code definitions for `usermod`.
  - Review `data/usermod.err` to understand exact user-facing lock error contract.
  - Cross-check shared harness (`config.sh`) for how `change_config` redirects file operations safely during tests.


# Research: sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/usermod.test

Source group: `group-007138-ba5473ea12fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config.txt`

- **Purpose**: No content provided; likely a placeholder for per-test configuration overrides.
- **Important symbols/configuration**: None visible in this file.
- **Dependencies**: Indirectly tied to the test harness convention that expects a `config.txt` alongside tests.
- **Integration role**: In this work item, it contributes no runtime behavior by itself.
- **Risks**: Empty config can hide assumptions if readers expect explicit setup here.
- **Study notes**: Confirm in neighboring tests whether empty `config.txt` is standard or accidental.

### FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/usermod.test`

- **Purpose**: Verifies `usermod` fails safely when `/etc/subuid` is locked (`/etc/subuid.lock` exists), and that account databases remain unchanged.
- **Important symbols/configuration**:
  - `set -e`: hard-fail on command errors (except controlled failure path).
  - Sources `../../common/config.sh` and `../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config`: test fixture lifecycle.
  - `trap '... restore_config; rm -f /etc/subuid.lock' 0`: cleanup and failure logging on exit.
  - `usermod -v 100000-100000 foo`: operation under test.
  - Captures stderr to `tmp/usermod.err`, expects non-zero exit and exact `status=16`.
  - `diff -au data/usermod.err tmp/usermod.err`: validates expected error text.
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` unchanged.
- **Dependencies**:
  - Shadow test harness (`config.sh`, `log.sh`, `compare_file.pl`).
  - System tools: `touch`, `rm`, `diff`, shell, and `usermod`.
  - Test user/environment assumptions: user `foo` exists in fixture, writable test-controlled `/etc/*` snapshot context.
- **Integration role**: Regression/safety test in `subids` suite ensuring lock-file semantics prevent subuid modification and preserve system account files.
- **Risks**:
  - Uses real `/etc/subuid.lock` path; unsafe outside isolated test environment.
  - Exact stderr diff and exact exit code (`16`) are brittle across message/code changes.
  - `set -e` plus manual failure capture can be subtle; future edits may accidentally bypass intended control flow.
- **Study notes**:
  - This test checks both **failure signaling** and **no side effects**, which is strong for concurrency/locking behavior.
  - Exit code `16` is treated as contract here; check broader suite/docs to confirm global meaning and consistency.


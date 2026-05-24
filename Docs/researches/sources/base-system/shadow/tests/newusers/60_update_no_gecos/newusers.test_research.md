# Research: sources/base-system/shadow/tests/newusers/60_update_no_gecos/newusers.test

Source group: `group-006823-edc0f95fe649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/60_update_no_gecos/config.txt`

- **Purpose**
  - Declares the precondition for this test case: user `foo` already exists and has password `fooPass`.

- **Important symbols/configuration**
  - `foo`: target existing account for update behavior.
  - `fooPass`: baseline password expected to remain valid/unchanged unless test data says otherwise.

- **Dependencies**
  - Consumed by the surrounding shadow test harness (not directly executable itself).
  - Depends on harness logic that reads scenario config text and prepares system state.

- **Integration role**
  - Defines initial state for `newusers` update-path testing (existing user mutation instead of creation).

- **Risks**
  - Plaintext password in test artifact; acceptable in isolated tests but unsuitable outside fixtures.
  - If harness parsing changes, this free-form line could become brittle.

- **Study notes**
  - Treat this as scenario metadata, not assertion logic.
  - Cross-check with `data/newusers.list` and expected `data/passwd`/`data/shadow` to see what fields should change.

---

### FILE: `sources/base-system/shadow/tests/newusers/60_update_no_gecos/newusers.test`

- **Purpose**
  - End-to-end shell test verifying `newusers` updates an existing user record (specifically the GECOS path per test title) while preserving expected system files.

- **Important symbols/configuration**
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness helpers.
  - `save_config` / `restore_config`: snapshot and rollback `/etc` auth/account files.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on abnormal exit.
  - `change_config`: prepares test environment before execution.
  - `newusers data/newusers.list`: operation under test.
  - `../../common/compare_file.pl`: assertion helper comparing expected fixtures to live files.
  - Explicit checks:
    - `data/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `data/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`

- **Dependencies**
  - Shell runtime (`/bin/sh`), `newusers` binary from shadow suite, perl compare utility.
  - Local fixture files under `data/` and `config/etc/`.
  - Shared harness scripts in `../../common/`.

- **Integration role**
  - Part of `shadow`’s regression suite for `newusers`, validating update semantics against canonical file snapshots.
  - Confirms both intended changes (`passwd`/`shadow`) and non-regressions (`group`/`gshadow` unchanged).

- **Risks**
  - Touches real `/etc/*` paths; unsafe outside isolated/containerized test environments.
  - Reliance on exact file ordering/formatting may cause false negatives if tooling normalizes output differently.
  - `trap ... 0` pattern is shell-sensitive; behavior depends on harness conventions.

- **Study notes**
  - Test title says “update ... gecos,” but actual verified deltas must be inferred from fixture diffs; inspect `data/newusers.list` and expected files for exact field-level intent.
  - The script models a strong pattern for stateful system tests: snapshot → mutate → compare → restore.


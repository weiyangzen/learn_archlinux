# Research: sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/newusers.test

Source group: `group-006739-24ecba50a965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/config.txt`

- **Purpose**
  - Defines test preconditions for scenario `38_update_password_no_shadow_encrypted`.
  - States that user `foo` already exists with password `fooPass`, and `/etc/shadow` plus `/etc/gshadow` are removed.

- **Important symbols/configuration**
  - `foo`, `fooPass`: fixture identity/password baseline.
  - “shadow and gshadow will be removed”: key filesystem/state condition driving test behavior.

- **Dependencies**
  - Consumed by the surrounding test harness/docs conventions (not executable itself).

- **Integration role**
  - Human-readable scenario contract aligned with `newusers.test`, especially the no-shadow environment and password-update expectation.

- **Risks**
  - Ambiguity: text says `fooPass` but does not specify hash format/encryption details despite scenario name mentioning “encrypted”.
  - If fixture setup diverges from this note, test intent may be misunderstood.

- **Study notes**
  - Treat this as intent metadata; verify actual data source (`data/newusers.list`, expected passwd/group files) for authoritative behavior.

---

### `sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/newusers.test`

- **Purpose**
  - Validates that `newusers` can update an existing user password in `/etc/passwd` when shadow files are absent, using `-c NONE`.

- **Important symbols/configuration**
  - `set -e`: fail-fast behavior.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: shared harness utilities.
  - `save_config` / `restore_config`: snapshot and rollback of system account files.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on exit.
  - `change_config; rm -f /etc/shadow /etc/gshadow`: enforces no-shadow test state.
  - `newusers -c NONE data/newusers.list`: core operation under test.
  - `compare_file.pl`: asserts `/etc/passwd` and `/etc/group` exact expected contents.
  - `test ! -f /etc/shadow` and `test ! -f /etc/gshadow`: confirms files remain absent.

- **Dependencies**
  - External command: `newusers`.
  - Shared test scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Fixture files: `data/newusers.list`, `data/passwd`, `data/group`.
  - Requires permissions/environment allowing edits under `/etc`.

- **Integration role**
  - One scenario in Shadow’s `newusers` regression suite, targeting behavior without shadow databases and confirming no unintended file creation.

- **Risks**
  - High environment sensitivity: touching real `/etc/*` requires strict isolation (container/chroot); unsafe outside controlled test env.
  - `trap ... 0` relies on shell EXIT semantics; cleanup correctness depends on harness reliability.
  - Exact-file comparison can be brittle if unrelated formatting/order differences occur.

- **Study notes**
  - `-c NONE` is central: this scenario checks passwd-file path behavior, not shadow-hash workflows.
  - Success criteria are both content correctness (`passwd`, `group`) and non-existence invariants (`shadow`, `gshadow`).


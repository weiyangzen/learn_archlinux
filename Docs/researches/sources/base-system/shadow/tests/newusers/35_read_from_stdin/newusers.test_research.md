# Research: sources/base-system/shadow/tests/newusers/35_read_from_stdin/newusers.test

Source group: `group-006725-4666bd2b1922`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/35_read_from_stdin/config.txt`
- **Purpose**: Placeholder per-test config override file; currently empty.
- **Important symbols/configuration**: No entries, so this test case contributes no explicit config mutations through this file itself.
- **Dependencies**: Indirectly tied to the shared test harness behavior (`save_config`, `change_config`, `restore_config`) that may read per-test config artifacts.
- **Integration role**: Signals that test `35_read_from_stdin` runs without local config overrides (or with defaults defined elsewhere).
- **Risks**:
  - Easy to misread as accidental omission vs intentional “no overrides.”
  - If harness expects keys here in future, empty file may silently fall back to defaults.
- **Study notes**: Confirm in `../../common/config.sh` whether `change_config` consumes this file by convention and how empty content is handled.

### `sources/base-system/shadow/tests/newusers/35_read_from_stdin/newusers.test`
- **Purpose**: Verifies `newusers` accepts account data from **stdin** and produces expected updates to account databases.
- **Important symbols/configuration**:
  - `set -e`: hard-fail on first command error.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared config/log helpers.
  - `save_config` / `change_config` / `restore_config`: bracket system-state mutation for test isolation.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on abnormal exit.
  - `cat data/newusers.list | newusers`: core behavior under test (stdin ingestion).
  - `../../common/compare_file.pl ...`: validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixtures.
- **Dependencies**:
  - Runtime tools: `sh`, `newusers`, `cat`.
  - Test infra: shared shell libs and `compare_file.pl`.
  - Fixture files under `data/` plus writable `/etc/*` in test environment.
- **Integration role**: End-to-end regression test in Shadow’s `newusers` suite, covering stream-input path and full account DB side effects, not just return code.
- **Risks**:
  - Direct interaction with `/etc/*` requires strict isolation (container/chroot); unsafe on host.
  - Pipeline can mask argument-path differences (`newusers` stdin mode vs file mode behavior).
  - Comparison is whole-file based; fragile if unrelated baseline content differs.
- **Study notes**:
  - Check whether pipeline could be simplified to `newusers < data/newusers.list` for equivalent semantics.
  - Inspect fixtures to understand exact expected UID/GID/password/shadow field transformations.
  - Review trap behavior: success path clears trap (`trap '' 0`) after explicit restore, avoiding double-restore.


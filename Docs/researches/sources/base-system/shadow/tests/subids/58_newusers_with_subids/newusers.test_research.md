# Research: sources/base-system/shadow/tests/subids/58_newusers_with_subids/newusers.test

Source group: `group-007206-f590357c1724`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/58_newusers_with_subids/config.txt`

- **Purpose**
  - Appears to be a per-test configuration file for this test case directory, but it is currently empty.
- **Important symbols/configuration**
  - No keys, values, or directives are present.
- **Dependencies**
  - None visible from file content.
- **Integration role**
  - Likely consumed indirectly by shared test helpers (`config.sh`/`change_config` flow), but this cannot be confirmed from this file alone.
- **Risks**
  - Empty file may be intentional; if helper scripts expect settings here, behavior depends on defaults defined elsewhere.
- **Study notes**
  - Verify in `../../common/config.sh` whether empty `config.txt` is a valid “use defaults” signal or an accidental omission.

### FILE: `sources/base-system/shadow/tests/subids/58_newusers_with_subids/newusers.test`

- **Purpose**
  - End-to-end regression test asserting that `newusers` creates users/groups and subordinate ID mappings correctly.
- **Important symbols/configuration**
  - `set -e`: aborts on first failing command.
  - `cd $(dirname $0)`: runs relative to test directory.
  - Sources shared helpers:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Lifecycle and safety:
    - `save_config`, `change_config`, `restore_config`
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup on exit/failure.
  - Main action:
    - `newusers data/newusers.list`
  - Assertions via `../../common/compare_file.pl` against system files:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`
  - Success path:
    - `log_status "$0" "SUCCESS"`, `restore_config`, `trap '' 0`.
- **Dependencies**
  - Runtime tools/scripts: `newusers`, `compare_file.pl`, shell helpers in `../../common`.
  - Test fixtures under `data/` (`newusers.list`, expected account and subid files).
  - Writable/isolated `/etc/*` test environment managed by helper scripts.
- **Integration role**
  - Validates shadow suite behavior for subordinate ID allocation during batch user creation (`newusers`), including both traditional account DB files and subid files.
- **Risks**
  - High coupling to exact file contents/order; fragile if upstream formatting/defaults change.
  - Direct comparison against `/etc/*` means isolation is critical; misconfigured harness could affect host state.
  - `set -e` + trap gives fast fail and cleanup, but partial writes before failure still rely on `restore_config`.
- **Study notes**
  - Cross-check `data/newusers.list`, `data/subuid`, and `data/subgid` to understand expected subid allocation policy.
  - Review helper implementations (`save_config/change_config/restore_config`) to confirm sandboxing and rollback guarantees.


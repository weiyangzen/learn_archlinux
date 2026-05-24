# Research: sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/usermod.test

Source group: `group-008102-0753fce5abf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/config.txt`

- **Purpose**
  - Declares initial test preconditions: two existing users, `foo` (UID 1000) and `foo2` (UID 1001).
- **Important symbols/configuration**
  - `foo` is the target account for expiry-date mutation in the test.
  - Presence of `foo2` ensures multi-user state exists (not a single-account edge case).
- **Dependencies**
  - Consumed by the surrounding shadow test harness (exact parser/loader not shown here).
- **Integration role**
  - Provides deterministic fixture state for `usermod.test` and expected file comparisons.
- **Risks**
  - If harness setup does not actually materialize these users, test becomes invalid or flaky.
  - Minimal fixture description may hide other required account attributes.
- **Study notes**
  - Verify how `config.txt` is translated into `/etc/{passwd,shadow,group,gshadow}` in `common` scripts.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/usermod.test`

- **Purpose**
  - End-to-end test asserting `usermod -e` correctly sets account expiry date for user `foo`.
- **Important symbols/configuration**
  - `set -e`: abort on first failing command.
  - `log_start` / `log_status`: standardized test logging.
  - `save_config`, `change_config`, `restore_config`: test sandbox lifecycle.
  - `trap '...; restore_config' 0`: default failure cleanup/status; later cleared on success with `trap '' 0`.
  - Core action: `usermod -e 2011-12-12 foo`.
  - Validation via `../../../common/compare_file.pl` against:
    - `config/etc/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `data/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`
- **Dependencies**
  - Shell environment (`/bin/sh`), `usermod` binary.
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Perl comparator script: `../../../common/compare_file.pl`.
  - Expected fixture files under `config/` and `data/`.
- **Integration role**
  - Part of shadow’s `usertools/usermod` regression suite; validates expiry-date behavior without unintended changes to group/passwd/gshadow content.
- **Risks**
  - Hard-coded date (`2011-12-12`) assumes stable date parsing semantics.
  - Full-file comparisons can fail if unrelated metadata/order differs in environment.
  - Test correctness depends heavily on `change_config` isolation quality.
- **Study notes**
  - Inspect `data/shadow` expected line to confirm exact shadow field mapping for `-e` (days since epoch vs textual form handled internally).
  - Review `common/config.sh` to understand how host `/etc/*` files are redirected/snapshotted during test execution.


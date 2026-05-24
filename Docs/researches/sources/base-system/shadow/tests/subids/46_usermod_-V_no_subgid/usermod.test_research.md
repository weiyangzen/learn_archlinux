# Research: sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/usermod.test

Source group: `group-007158-b943a195cd24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config.txt`

- **Purpose**
  - Empty in provided snapshot; likely a placeholder because this test case does not require extra per-test config beyond shared harness defaults.

- **Important symbols/configuration**
  - No local variables or directives defined.
  - Effective configuration is inherited from `../../common/config.sh` and files under `config/etc/*` used by the test script.

- **Dependencies**
  - Indirect only: test harness reads this directory structure as part of Shadow test conventions.

- **Integration role**
  - Serves as structural companion file in the test-case folder; no runtime behavior on its own.

- **Risks**
  - Empty file can be misleading if future maintainers expect tunables here.
  - If harness behavior changes to require explicit keys in `config.txt`, this case may silently drift.

- **Study notes**
  - Verify in broader test framework whether empty `config.txt` is intentional pattern or legacy artifact.
  - Check neighboring `subids/*/config.txt` cases for consistency.

---

### FILE: `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/usermod.test`

- **Purpose**
  - Validates `usermod -V` failure behavior when `/etc/subuid` is missing.
  - Confirms command exits with expected status (`2`), emits expected error text, and does not mutate account databases.

- **Important symbols/configuration**
  - `set -e`: aborts on unhandled failures.
  - Harness imports:
    - `../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
    - `../../common/log.sh` (`log_start`, `log_status`)
  - Trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup/log on exit unless cleared.
  - Core action:
    - `rm -f /etc/subuid`
    - `usermod -V 100000-100000 foo`
  - Assertions:
    - Exit status must be `2`.
    - `tmp/usermod.err` must match golden file `data/usermod.err` via `diff -au`.
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid` must match baseline snapshots (`config/etc/*`) via `compare_file.pl`.
    - `/etc/subuid` must remain absent (`test ! -f /etc/subuid`).

- **Dependencies**
  - External command: `usermod` (Shadow suite target binary).
  - Test utilities: `compare_file.pl`, shared shell libs in `../../common/`.
  - Fixture files: `config/etc/*`, `data/usermod.err`.
  - Requires permissions/environment to manipulate `/etc/*` in test sandbox/chroot.

- **Integration role**
  - Negative-path regression test in Shadow `subids` suite.
  - Ensures subordinate ID operations fail safely when prerequisite file is missing.
  - Guards against partial writes/corruption of identity databases on error paths.

- **Risks**
  - Test name/message mismatch: directory mentions `no_subgid`, script actually removes/checks `/etc/subuid`; can confuse maintenance and triage.
  - Error-message diff is brittle to wording/localization changes.
  - Hardcoded expected status `2` assumes stable exit-code contract across versions.
  - Relies on global `/etc` mutation; isolation failures could impact host if harness misconfigured.

- **Study notes**
  - Clarify semantic intent of `-V` vs subordinate UID/GID files from Shadow docs/source.
  - Cross-check sibling tests for `/etc/subgid`-missing case to confirm this case is specifically `subuid`-missing.
  - Consider whether message should be asserted by pattern instead of full-file diff if upstream wording churn is common.


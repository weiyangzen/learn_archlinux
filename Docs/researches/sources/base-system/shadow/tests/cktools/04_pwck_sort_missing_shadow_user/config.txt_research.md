# Research: sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/config.txt

Source group: `group-004836-0427484024ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/config.txt`

- **Purpose**
  - Defines the test scenario metadata for a `pwck -s` case where passwd entries are sorted and a shadow-user mismatch is involved (`missing_shadow_user` in path name).
  - Documents intended account/password context via comments, plus one explicit account statement: `user foo, in group users`.

- **Important symbols/configuration**
  - Commented lines indicate expected credentials/state for `root` and `myuser` (documentation-only in this file).
  - `user foo, in group users` is the operative declarative input line likely consumed by shared test setup tooling.

- **Dependencies**
  - Indirect dependency on the cktools/common parsing logic that interprets this config format during `change_config`/fixture setup.
  - Paired with golden files in `data/` and `config/etc/` used by the shell test.

- **Integration role**
  - Serves as scenario input for the corresponding `pwck.test`, helping construct `/etc/{passwd,group,shadow,gshadow}` test fixtures before execution.

- **Risks**
  - Semantics are mostly implicit; if config parser rules change, this terse format can silently drift from intent.
  - Credential comments can be misleading if no longer aligned with actual fixture generation.

- **Study notes**
  - Verify how `../../common/config.sh` parses lines like `user ...` and whether comments are ignored or interpreted.
  - Confirm whether `foo` is intentionally absent from shadow input to trigger reconciliation behavior.

---

## FILE: `sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/pwck.test`

- **Purpose**
  - End-to-end regression test asserting that `pwck -s` sorts passwd entries correctly and preserves/produces expected account DB files.

- **Important symbols/configuration**
  - `set -e`: fail-fast on any command error.
  - `log_start`, `log_status`: standardized test logging.
  - `save_config` / `change_config` / `restore_config`: fixture lifecycle hooks from common scripts.
  - `trap '... restore_config' 0`: cleanup + failure status on any exit path until success path disarms trap.
  - Validation commands:
    - `compare_file.pl data/passwd /etc/passwd`
    - `compare_file.pl config/etc/group /etc/group`
    - `compare_file.pl data/shadow /etc/shadow`
    - `compare_file.pl config/etc/gshadow /etc/gshadow`

- **Dependencies**
  - Shell + core utils (`sh`, `cd`, `echo`).
  - Local shared helpers: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - System binary under test: `pwck`.
  - Expected fixture files in `data/` and `config/etc/`.

- **Integration role**
  - One scenario in the shadow/cktools suite validating `pwck` behavior with inconsistent/missing shadow-user state while sorting passwd.
  - Uses common harness conventions, so result reporting and config restoration are consistent with other tests.

- **Risks**
  - Touches real `/etc/*` paths; safe execution depends on harness isolation (chroot/container/test rootfs). Outside isolation this is high-risk.
  - Exact-file comparison is brittle to benign formatting/order differences not normalized by tooling.
  - `set -e` + trap gives strong safety, but partial writes before failure still rely on `restore_config` correctness.

- **Study notes**
  - Inspect `change_config` implementation to confirm how fixtures are staged into `/etc`.
  - Check expected files to understand the precise sort order and missing-shadow-user handling being asserted.
  - Confirm whether `pwck -s` is expected to mutate only `/etc/passwd` or also indirectly affects shadow/group consistency in this harness.


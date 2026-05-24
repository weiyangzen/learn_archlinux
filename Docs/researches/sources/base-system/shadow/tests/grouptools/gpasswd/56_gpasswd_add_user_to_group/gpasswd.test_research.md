# Research: sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/gpasswd.test

Source group: `group-005958-f6137ce42c22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/config.txt`

- **Purpose**
  - Declares the test scenario baseline for `gpasswd` add-user behavior: user `foo` is already in group `users`.
  - Documents credential assumptions used by the broader test harness image/setup (comments for `root` and `myuser` passwords).

- **Important symbols / configuration**
  - Human-readable fixture note: `user foo, in group users`.
  - Comments indicate no testsuite password and known account passwords, likely for manual/debug access during test runs.

- **Dependencies**
  - Consumed indirectly by shared test setup logic (`change_config`/fixture staging in common scripts), not executable itself.

- **Integration role**
  - Serves as metadata and fixture intent documentation for test case `56_gpasswd_add_user_to_group`.
  - Helps align expected `/etc/*` fixture files under `config/etc/` with the scenario.

- **Risks**
  - If fixture comments drift from actual staged files, debugging becomes misleading.
  - Plaintext password notes are acceptable for isolated test fixtures but unsafe if reused outside test context.

- **Study notes**
  - This file is descriptive, not enforcement logic; real assertions happen via file comparisons in the `.test` script.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/gpasswd.test`

- **Purpose**
  - Validates that `gpasswd -a foo bin` succeeds when adding an existing user to a target group, then verifies system account databases match expected fixtures.

- **Important symbols / configuration**
  - `set -e`: immediate failure on command errors.
  - `log_start`, `log_status`: test lifecycle logging from shared harness.
  - `save_config`, `change_config`, `restore_config`: environment snapshot/fixture swap/cleanup.
  - `trap '...FAILURE...; restore_config' 0`: guarantees restoration and failure logging on abnormal exit.
  - `gpasswd -a foo bin`: core operation under test.
  - `compare_file.pl` checks for:
    - `/etc/passwd`
    - `/etc/group`
    - `/etc/shadow`
    - `/etc/gshadow`

- **Dependencies**
  - Shell runtime (`/bin/sh`), `gpasswd` binary.
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Verification tool: `../../../common/compare_file.pl`.
  - Fixture files under `config/etc/*`.

- **Integration role**
  - One case in shadow’s grouptools/gpasswd regression suite.
  - Uses common harness conventions, so it participates in standardized setup/teardown and pass/fail reporting.

- **Risks**
  - Host/environment sensitivity: modifies real `/etc/*` unless isolated test root/chroot/container is properly used by harness.
  - `cd $(dirname $0)` is unquoted; paths with spaces could break.
  - Test name says “already member,” but command targets group `bin` while config note says membership in `users`; intent may be “user already exists,” not “already member of target group.”

- **Study notes**
  - Key verification strategy is full-file equality, not targeted field checks; this catches unintended side effects across account databases.
  - Success path explicitly clears trap (`trap '' 0`) after `restore_config`, preventing false failure logging on normal exit.


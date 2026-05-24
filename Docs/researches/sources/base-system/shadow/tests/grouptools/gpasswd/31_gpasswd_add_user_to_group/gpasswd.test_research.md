# Research: sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/gpasswd.test

Source group: `group-005858-527f5e1ec65b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/config.txt`

- **Purpose**
  - Human-readable fixture notes for this test case; documents credential assumptions and initial user/group state.

- **Important symbols / configuration**
  - Comments indicate test passwords are predefined in the environment:
    - root: `rootF00barbaz`
    - myuser: `myuserF00barbaz`
    - “no testsuite password” suggests this case does not rely on a separate suite-level password prompt.
  - Declares baseline identity state: `user foo, in group users`.

- **Dependencies**
  - Consumed indirectly by test setup conventions in the Shadow testsuite (not executable itself).
  - Must stay consistent with corresponding fixture files under `config/` and `data/`.

- **Integration role**
  - Serves as scenario metadata for `gpasswd.test`, helping maintainers understand preconditions before mutation (`gpasswd -a foo bin`).

- **Risks**
  - Drift risk: if documented user/group state or passwords diverge from real fixture files, debugging becomes misleading.
  - Security hygiene risk if copied outside test-only context, since plaintext passwords are documented.

- **Study notes**
  - Treat as declarative test intent, not an authoritative source of runtime state; validate against `config/etc/*` and `data/*` fixtures.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/gpasswd.test`

- **Purpose**
  - End-to-end functional test verifying `gpasswd -a foo bin` correctly updates group membership and only expected account DB files change.

- **Important symbols / configuration**
  - `set -e`: fail fast on any command error.
  - `cd $(dirname $0)`: ensures relative fixture/tool paths resolve from test directory.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle helpers:
    - `save_config`, `change_config`, `restore_config`
    - `trap '... restore_config' 0` for cleanup on exit/failure.
  - Core operation:
    - `gpasswd -a foo bin`
  - Post-checks:
    - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

- **Dependencies**
  - External command: `gpasswd`.
  - Perl checker: `../../../common/compare_file.pl`.
  - Shared shell libraries for test harness behavior.
  - Fixture directories: `config/etc/*` and `data/*`.
  - Requires permissions/environment allowing temporary modification of account database files (via harness redirection/sandboxing).

- **Integration role**
  - One case in Shadow’s grouptools regression suite; validates expected mutation scope after adding a user to a group.
  - Ensures both `group` and `gshadow` outputs match fixtures while passwd/shadow remain as expected.

- **Risks**
  - Environment-coupling: direct checks against `/etc/*` are sensitive to harness isolation; unsafe without proper test sandboxing.
  - Cleanup robustness depends on sourced helper functions; broken helpers could leave altered system state.
  - Minor shell portability/style risk from unquoted command substitution path (`$(dirname $0)`), though common in controlled test trees.

- **Study notes**
  - The test pattern is reusable: setup snapshot → mutate → compare all relevant account files → explicit success/failure logging.
  - Key assertion is not just success exit code from `gpasswd`, but exact file-level state transitions.


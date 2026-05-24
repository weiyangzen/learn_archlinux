# Research: sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/gpasswd.test

Source group: `group-005874-7341ed14f364`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/config.txt`

**Purpose**
- Scenario setup note for test case `35_gpasswd_remove_user_from_group`.
- Documents expected credentials/context and initial membership state: `foo` is in group `users`.

**Important symbols/configuration**
- Commented credential hints:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Initial condition line: `user foo, in group users`.

**Dependencies**
- Indirectly consumed by surrounding test harness/manual test prep.
- No executable logic in this file.

**Integration role**
- Serves as human-readable fixture metadata for the `gpasswd -d foo users` test.
- Aligns expectations for `/etc/group` and `/etc/gshadow` deltas validated in the test script.

**Risks**
- If this note drifts from actual fixture state, diagnosis becomes confusing.
- Password hints in repo test data can be sensitive if reused outside isolated test envs.

**Study notes**
- Treat as declarative test intent, not authoritative runtime config.
- Cross-check with `data/group` and `data/gshadow` for actual expected post-state.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/gpasswd.test`

**Purpose**
- Validates that `gpasswd -d foo users` removes only the target membership and leaves unrelated account files unchanged.

**Important symbols/configuration**
- `set -e`: hard-fail on first command error.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh` (environment/file swap helpers)
  - `../../../common/log.sh` (logging helpers)
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
- Failure-safe trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `gpasswd -d foo users`
- Assertions via `../../../common/compare_file.pl`:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `data/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - `/etc/gshadow` vs `data/gshadow`

**Dependencies**
- External command: `gpasswd` (from shadow utilities).
- Perl checker: `compare_file.pl`.
- Test harness shell libs in `tests/common/`.
- Requires permission to modify and read `/etc/*` within test environment.

**Integration role**
- One focused regression test in shadow’s grouptools suite.
- Confirms correctness and non-regression across both group databases and unrelated auth files.

**Risks**
- Test mutates system account files; unsafe outside isolated/chroot/containerized test env.
- Echo text says “group bin” while command uses `users` (message mismatch can mislead debugging).
- Log string typo (“usrs/groups”) suggests minor maintenance drift.

**Study notes**
- Good example of “act + full-file snapshot compare” style.
- Trap + explicit restore at success path ensures cleanup robustness.
- Compare coverage intentionally checks both target files and non-target files for unintended side effects.


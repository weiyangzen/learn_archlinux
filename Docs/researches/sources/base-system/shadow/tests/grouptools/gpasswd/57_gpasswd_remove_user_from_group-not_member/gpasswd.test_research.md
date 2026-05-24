# Research: sources/base-system/shadow/tests/grouptools/gpasswd/57_gpasswd_remove_user_from_group-not_member/gpasswd.test

Source group: `group-005961-ce5834c1dc1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/57_gpasswd_remove_user_from_group-not_member/config.txt`

**Purpose**
- Defines the fixture assumptions for a negative `gpasswd -d` test: user `foo` exists and is in `users`.
- Documents credential context used by the broader test harness (root/myuser passwords), even though this specific test does not prompt for passwords.

**Important symbols / configuration**
- `user foo, in group users`: critical precondition.
- Commented password notes:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- “no testsuite password” indicates no extra suite-level password gate expected.

**Dependencies**
- Consumed indirectly by harness helpers (`change_config`/`save_config`) via files under the test case `config/` tree.
- Relies on the shadow test framework’s environment preparation conventions.

**Integration role**
- Serves as human-readable fixture contract for test case `57_*`.
- Helps ensure the negative-path behavior is meaningful: target user/group state must make “not member” true for the operation under test.

**Risks**
- Text is descriptive rather than executable; drift between this note and actual `config/etc/*` fixture files is possible.
- Ambiguity in wording (“in group users”) could be misread unless cross-checked with group fixture files.

**Study notes**
- Verify this description against `config/etc/group` and `config/etc/gshadow` in the same test directory when auditing fixture correctness.
- Keep an eye on naming consistency: test name says “not_member”, so effective command/group choice must preserve that condition.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/57_gpasswd_remove_user_from_group-not_member/gpasswd.test`

**Purpose**
- Validates that removing a user from a group with `gpasswd -d foo users` fails correctly when the user is not a removable member in the tested scenario.
- Confirms both exit status and stderr message, and verifies no account database mutation occurs.

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command failures.
- Harness hooks:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion path:
  - `gpasswd -d foo users 2>tmp/gpasswd.err && exit 1 || status=$?`
  - Expected `status = 3` (`E_BAD_ARG`).
- Error output golden check:
  - `diff -au data/gpasswd.err tmp/gpasswd.err`
- State integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- External binary: `gpasswd`.
- Test framework scripts in `tests/common/`.
- Golden stderr file: `data/gpasswd.err`.
- Perl comparator: `../../../common/compare_file.pl`.
- Writable `tmp/` directory.
- Test host allows controlled writes to `/etc/*` via harness (sandboxed test environment assumption).

**Integration role**
- Part of Shadow’s grouptools regression suite; protects negative error handling semantics for `gpasswd`.
- Ensures CLI/API contract stability:
  - specific non-zero code (`3`)
  - expected human-facing error text
  - no side effects on identity databases.

**Risks**
- Test description/log text has inconsistencies (“group bin” in echo, command uses `users`; “remove … to …” grammar), which can confuse maintainers.
- Exit code expectation is tightly coupled to internal constant mapping (`E_BAD_ARG`); upstream behavior changes could break test even if behavior is acceptable.
- Full stderr diff is locale/message-fragile (translation or wording changes cause failure).
- Direct comparison of `/etc/*` fixtures assumes deterministic ordering/formatting and strict harness control.

**Study notes**
- Review sibling `gpasswd` tests to confirm exit-code taxonomy and whether `3` is consistently used for membership-related removal failures.
- Check whether the mismatch in log string (“group bin”) is a typo worth correcting to reduce maintenance ambiguity.
- If modernizing, consider resilient message matching (key substring) only if project policy permits less strict golden output checks.


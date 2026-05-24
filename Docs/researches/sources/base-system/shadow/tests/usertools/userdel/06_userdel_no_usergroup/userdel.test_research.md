# Research: sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/userdel.test

Source group: `group-007997-7725f71267e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/config.txt`

- **Purpose**: Declares the scenario setup for this test case: user `foo` exists, and membership in `users` is represented via `/etc/group` only.
- **Important symbols/configuration**:
  - `user foo`
  - `group users`
  - Phrase “according to /etc/group only” implies no same-name private user group (`foo`) is expected.
- **Dependencies**: Consumed by the surrounding test harness/scripts that materialize fixture state before running `userdel.test`.
- **Integration role**: Provides the semantic precondition for validating `userdel` behavior when user and group names differ.
- **Risks/edge cases**:
  - Ambiguity if fixture-generation logic interprets this text differently across environments.
  - If baseline fixtures are stale, the described state may diverge from actual `/etc/{passwd,group,shadow,gshadow}`.
- **Study notes**:
  - Confirm where `config.txt` is parsed and how it maps into concrete account/group entries.
  - Verify whether supplementary groups beyond `users` are intentionally excluded.

---

### `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/userdel.test`

- **Purpose**: Regression test asserting `userdel foo` removes the user account data but does **not** remove a differently named group (`users`).
- **Important symbols/configuration**:
  - `set -e`: fail-fast on command errors.
  - `log_start ... "userdel does not remove the user's group if it has a different name"`: explicit intent.
  - `save_config`, `change_config`, `restore_config`: fixture lifecycle from shared harness.
  - `trap '...FAILURE...restore_config' 0`: ensures cleanup + failure logging on premature exit.
  - `userdel foo`: operation under test.
  - `compare_file.pl data/{passwd,group,shadow,gshadow} /etc/...`: postconditions against golden files.
- **Dependencies**:
  - Shell helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - Validator: `../../../common/compare_file.pl`.
  - System command: `userdel`.
  - Expected-output fixtures under local `data/`.
- **Integration role**:
  - Fits into Shadow’s usertools test suite as a targeted behavior check for group-retention semantics during user deletion.
  - Validates all four account databases, not just `/etc/group`, increasing confidence in side-effect scope.
- **Risks/edge cases**:
  - Test assumes isolated/mocked `/etc/*`; unsafe if run against a real host without proper harness redirection.
  - `trap ... 0` (EXIT) can mark failure unless explicitly cleared; script does clear it at end (`trap '' 0`), so ordering is critical.
  - `compare_file.pl` strictness may cause portability noise (format/order differences) if environment normalization differs.
- **Study notes**:
  - Inspect `data/group` expected content to confirm exact retained entries for `users`.
  - Review `change_config` implementation to understand whether NSS backends or only flat files are in scope.
  - Cross-check adjacent `userdel` tests for contrasting behavior when user has same-name private group.


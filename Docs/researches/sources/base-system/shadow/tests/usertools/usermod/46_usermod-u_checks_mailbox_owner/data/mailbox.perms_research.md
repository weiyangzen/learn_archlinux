# Research: sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/data/mailbox.perms

Source group: `group-008199-da82fc3bce65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/data/mailbox.perms`
- **Purpose**: Fixture describing mailbox file metadata used by this `usermod` test case.
- **Important symbols/configuration**:  
  `7 -rw-r--r-- bar:mail \`/var/mail/foo'`
  - Owner/group is `bar:mail` while mailbox path is for user `foo`.
  - Mode is regular file with `0644`-style permissions.
- **Dependencies**: Consumed by the test harness/parser that materializes or validates mailbox ownership/permissions.
- **Integration role**: Creates the mismatch condition that should trigger a warning when running the `usermod -u` behavior under test.
- **Risks**: Format sensitivity (spacing, quoting, field order) can break parser expectations; changing owner to `foo` would invalidate the test intent.
- **Study notes**: Core signal is ownership mismatch on `/var/mail/foo`, not file mode.

### `sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/data/passwd`
- **Purpose**: Fixture passwd database for isolated test execution.
- **Important symbols/configuration**:
  - Target identities present: `foo:x:4242:1000:...` and `bar:x:1001:1001:...`.
  - System account `mail:x:8:8:...` exists, matching mailbox group in `mailbox.perms`.
  - Typical baseline system users included to resemble a realistic passwd file.
- **Dependencies**: Used with test-local NSS/passwd lookup during `usermod` invocation.
- **Integration role**: Provides canonical UID/username mapping so the test can assert mailbox owner mismatch against `foo`.
- **Risks**: Editing `foo`/`bar` entries, UIDs, or removing `mail` group-related context may change warning behavior and make assertions flaky.
- **Study notes**: `foo` is the account whose mailbox path is checked; `bar` is the conflicting owner used to trigger warning output.

### `sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/data/usermod.err`
- **Purpose**: Golden stderr expectation for this test.
- **Important symbols/configuration**:  
  `usermod: warning: /var/mail/foo not owned by foo`
- **Dependencies**: Compared by test framework against actual `usermod` stderr.
- **Integration role**: Verifies that mailbox ownership inconsistency is detected and reported as a warning.
- **Risks**: Exact-string matching can fail on minor wording/prefix/localization changes; this fixture encodes current user-facing diagnostic text.
- **Study notes**: Confirms behavior is non-fatal warning semantics (message starts with `warning:`), not hard failure.


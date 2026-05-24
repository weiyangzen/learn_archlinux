# Research: sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/data/mailbox.perms

Source group: `group-008203-6ac7c4b4b076`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/data/mailbox.perms`

**Purpose**
- Golden/expected mailbox metadata for the test case `47_usermod-u_default_maildir`.
- Encodes the target state of the user mailbox file at `/var/mail/foo`.

**Important symbols/configuration**
- Format appears to be: ``<mode> <owner>:<group> `<path>'``.
- Entry: `-rw-r--r-- foo:mail '/var/mail/foo'` (mode `0644`, owner `foo`, group `mail`).

**Dependencies**
- Relies on the `mail` group being present in fixture account/group data.
- Consumed by test harness logic that validates file ownership/mode after `usermod` actions.

**Integration role**
- Acts as a postcondition oracle for mailbox handling when changing user identity data (likely UID-related behavior in this test suite).

**Risks**
- Permission/ownership expectations may vary across platforms or local policy defaults.
- Quoting/backtick style is parser-sensitive; fragile if harness format rules change.

**Study notes**
- Cross-check with `passwd` fixture (`foo` user, `mail` system group context) to understand why group remains `mail` while owner is user-specific.


### `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/data/passwd`

**Purpose**
- Static `/etc/passwd` fixture used to build a deterministic test environment for `usermod` behavior.

**Important symbols/configuration**
- Includes standard system users plus test subject:
  - `foo:x:4242:1000::/home/foo:/bin/false`
- Relevant service accounts include `mail:x:8:8:mail:/var/mail:/bin/sh`, which anchors mailbox-group expectations.
- `foo` has non-system UID (`4242`) and disabled shell (`/bin/false`), typical for focused identity tests.

**Dependencies**
- Works with companion fixture files (`group`, mailbox expectations, etc.) in the same test directory.
- Parsed by test utilities simulating NSS/passwd state for `usermod`.

**Integration role**
- Provides pre-mutation account state for test 47; `usermod -u` operations are evaluated against this baseline.
- Supports verification that mailbox ownership updates target the correct account while respecting mail spool conventions.

**Risks**
- Hardcoded UID/GID assumptions can conflict with harness logic if fixture semantics change.
- Missing complementary group fixture context in this snippet means full UID/GID resolution depends on other test data.

**Study notes**
- Focus on relationship between:
  - `foo` user entry (UID change target),
  - `mail` account/group conventions,
  - expected mailbox ownership in `mailbox.perms`.
- This fixture is intentionally minimal in user-specific metadata, reducing noise in UID/maildir behavior tests.


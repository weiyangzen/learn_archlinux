# Research: sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/data/mailbox.perms

Source group: `group-008195-e8e403f8ddc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/data/mailbox.perms`

**Purpose**
- Fixture describing expected mailbox file metadata for test `45_usermod-u_change_mailbox_owner`.

**Important symbols / configuration**
- Single expected state entry: ``-rw-r--r-- foo:mail `/var/mail/foo'``
- Encodes:
  - Mode: `0644`
  - Owner user: `foo`
  - Owner group: `mail`
  - Path: `/var/mail/foo`

**Dependencies**
- Consumed by the shadow test harness (permission/ownership assertion logic).
- Depends on system-under-test behavior of `usermod -u` and mailbox ownership adjustment.

**Integration role**
- Acts as the post-condition reference: after UID change for `foo`, mailbox should still resolve to `foo:mail` with expected mode.

**Risks**
- Format sensitivity: quoting/backtick style is parser-dependent.
- Assumes mailbox path convention `/var/mail/<user>`; may vary across systems.
- Group expectation (`mail`) is distro/policy-coupled.

**Study notes**
- Verify whether assertion is name-based (`foo`) or UID-based after change.
- Check whether test also validates numeric ownership transitions, not only rendered names.

---

## `sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/data/passwd`

**Purpose**
- Synthetic `/etc/passwd` fixture used to set initial account database state for the same `usermod` mailbox-owner test.

**Important symbols / configuration**
- Target account: `foo:x:4242:1000::/home/foo:/bin/false`
  - Initial UID `4242` is key test input.
- Presence of `mail` system account: `mail:x:8:8:...:/var/mail:/bin/sh`
  - Supports mailbox/group context.
- Mostly standard Debian-like system users provide realistic baseline noise and UID namespace.

**Dependencies**
- Parsed by test environment/account DB mock used by shadow tools.
- Likely paired with group/shadow fixtures elsewhere in the test directory.

**Integration role**
- Establishes pre-mutation identity (`foo` with old UID) so test can run `usermod -u ... foo` and then check mailbox ownership update expectations from `mailbox.perms`.

**Risks**
- Hardcoded UID/GID values may assume fixture consistency with companion `group` data.
- If NSS/parsing behavior differs, account lookup by name/UID could affect test determinism.
- Shell `/bin/false` for `foo` is intentional but could mask unrelated login-shell assumptions in reused helpers.

**Study notes**
- Confirm companion group fixture maps GID `1000` and `mail` group correctly.
- Track whether mailbox chown logic keys off old UID scan or direct mailbox path derivation.


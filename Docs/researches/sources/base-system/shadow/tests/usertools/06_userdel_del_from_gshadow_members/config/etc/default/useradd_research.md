# Research: sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/config/etc/default/useradd

Source group: `group-007332-e290d67e2d66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` default configuration, used in a `usertools` test scenario tied to `userdel` and gshadow member cleanup.
- Provides deterministic non-system-default values so test behavior is explicit and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for created users in this test context.
- `GROUP=10`: default primary group when `useradd -n` is used (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

**Dependencies**
- Consumed by Shadow `useradd(8)` logic reading `/etc/default/useradd`.
- Behavior depends on test harness wiring this file into the test environment’s `etc/default/useradd`.
- Interacts indirectly with `userdel` test flow by shaping user records created earlier.

**Integration role**
- Establishes controlled account defaults before deletion-related assertions.
- In a `06_userdel_del_from_gshadow_members` test path, likely ensures user creation metadata is stable so gshadow membership deletion behavior can be isolated.

**Risks / edge concerns**
- `EXPIRE=2007-12-02` is long past; account-creation or aging behavior may differ if tools enforce/interpret expiration strictly.
- `SHELL=/bin/foobar` is likely nonexistent; if validation is enabled in some environments, user creation may fail.
- `HOME=/tmp` and `GROUP=10` are environment-sensitive assumptions; portability depends on isolated test root rather than host defaults.

**Study notes**
- The comments mirror real `useradd` semantics and are useful for mapping flags (`-n`, `-g`) to defaults.
- Distinguish test intent: this file is not production guidance; it is controlled input to provoke predictable account metadata in a deletion-focused test.


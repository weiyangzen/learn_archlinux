# Research: sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/config/etc/default/useradd

Source group: `group-007388-985b0a40875d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` user tools, providing `/etc/default/useradd` defaults in the scenario `20_usermod_rename_user_in_member_lists`.
- Establishes deterministic account-creation defaults so rename/membership behavior can be tested against known baseline values.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell to verify config parsing/application rather than relying on distro defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home root for new users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton dir for home initialization)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Consumed by `useradd(8)`/related shadow tooling that reads `/etc/default/useradd`.
- Behavior depends on shadow’s config-file parsing and test harness mounting this file at the expected path.
- Indirectly interacts with group/account databases used during user creation and later rename operations.

**Integration role in this test area**
- Serves as environment input for tests around `usermod` rename effects in member lists.
- Even though rename logic is the focus, stable `useradd` defaults control how test users are initially created (shell/group/home/expiry), preventing host-environment drift.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is historical; if test logic assumes account usability, expired defaults can unintentionally influence outcomes.
- `SHELL=/bin/foobar` may be intentionally invalid on real systems; useful for testing but fragile if any step requires executable login shell validation.
- `GROUP=10` is distro-specific in meaning; tests must avoid assuming semantic group name mapping unless explicitly created in fixture data.

**Study notes**
- Distinguish clearly between:
  - Defaults applied at **user creation time** (`useradd`) and
  - State mutations during **rename** (`usermod`).
- When reading related tests, check whether options like `-n`, `-g`, or explicit shell/home override these defaults; those flags can nullify this fixture’s effect.


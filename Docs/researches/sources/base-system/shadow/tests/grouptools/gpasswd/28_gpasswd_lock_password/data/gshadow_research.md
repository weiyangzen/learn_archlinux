# Research: sources/base-system/shadow/tests/grouptools/gpasswd/28_gpasswd_lock_password/data/gshadow

Source group: `group-005849-59a6d237ddc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/28_gpasswd_lock_password/data/group`

**Purpose**
- Test fixture for the non-secret group database (`/etc/group`) used by `gpasswd` lock-password test case `28_gpasswd_lock_password`.

**Important symbols / configuration**
- Record format is `group_name:passwd_field:GID:members`.
- Most system groups use `x` in `passwd_field`, indicating group password is managed in `gshadow`.
- Key test subject appears to be `users:x:100:foo`:
  - Group `users`, GID `100`, member `foo`.
- Also includes `foo:x:1000:` as a separate group, useful for distinguishing user/member name vs group name.

**Dependencies**
- Paired with the sibling `gshadow` fixture; semantic consistency between both files is required.
- Consumed by shadow test harness around `gpasswd` behavior.

**Integration role**
- Provides baseline public group metadata while password lock state is expected to be validated in `gshadow`, not here.

**Risks**
- Editing membership/GID without matching `gshadow` can create fixture inconsistency.
- Misreading `x` as a real password instead of shadow indirection can lead to incorrect test expectations.

**Study notes**
- In these tests, treat `group` as identity/membership source and `gshadow` as sensitive auth state source.
- Focus on whether `gpasswd` mutates this file at all for lock operations (often it should not).

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/28_gpasswd_lock_password/data/gshadow`

**Purpose**
- Secret-group database fixture (`/etc/gshadow`) for validating `gpasswd` group-password locking behavior.

**Important symbols / configuration**
- Record format is `group_name:passwd_field:admins:members`.
- Most groups use `*` (effectively unusable password).
- Key target entry: `users:!::foo`
  - `!` denotes locked password state.
  - Member list includes `foo`; admin list empty.
- Contrast cases:
  - `crontab:x::`
  - `Debian-exim:x::`
  These help ensure test logic does not overgeneralize one password marker semantics.

**Dependencies**
- Must align with corresponding `group` fixture (`users` group exists there with member `foo`).
- Read/written by `gpasswd` test path for lock-password scenario.

**Integration role**
- Primary source for asserting lock state transitions in this test case.
- Serves as expected-state baseline or input state depending on harness flow.

**Risks**
- Confusing `*`, `x`, and `!` semantics can cause false positives/negatives in assertions.
- Member/admin field drift from `group` fixture can mask real failures or create unrelated breakage.

**Study notes**
- For lock tests, watch specifically for `passwd_field` transitions on target group and verify non-target groups remain unchanged.
- Validate both structure and exact marker (`!`) rather than only “non-empty password field.”


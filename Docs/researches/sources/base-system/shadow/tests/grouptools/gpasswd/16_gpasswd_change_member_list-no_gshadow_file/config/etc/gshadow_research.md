# Research: sources/base-system/shadow/tests/grouptools/gpasswd/16_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow

Source group: `group-005807-9d02c093def5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`

**Purpose**
- Baseline group database fixture for `gpasswd` test case `16_gpasswd_change_member_list-no_gshadow_file`.
- Defines canonical `/etc/group` state before test actions mutate member lists.

**Important symbols / configuration**
- Format: `group_name:passwd_placeholder:GID:member_list`.
- Notable entries:
  - `users:x:100:bin` gives one explicit member (`bin`) to validate member-list replacement behavior.
  - `foo:x:1000:` provides a non-system group likely tied to test user `foo`.
  - Many standard Debian-like system groups (`root`, `daemon`, `sudo`, etc.) preserve realistic environment.
- `x` in password field implies group secret data expected in `/etc/gshadow`.

**Dependencies**
- Coupled with `config/etc/passwd` for valid member usernames and primary-group consistency.
- Coupled with `config/etc/gshadow` for shadow-group metadata.
- Consumed by shadow-utils test harness and `gpasswd` during read/modify/write flows.

**Integration role**
- Primary source of visible group membership state that `gpasswd` updates.
- Used to verify behavior when changing member lists, especially around synchronization with/without usable `gshadow`.

**Risks**
- Fixture/test-name mismatch: scenario says “no_gshadow_file” but a `gshadow` fixture exists; behavior may rely on deletion/absence at runtime rather than static fixture content.
- Any typo in member names/GIDs can create false negatives unrelated to `gpasswd` logic.

**Study notes**
- Key assertion anchor is likely whether `users` and/or `foo` membership lines are rewritten exactly as expected after command execution.

---

### FILE: `config/etc/gshadow`

**Purpose**
- Shadow group database fixture corresponding to `/etc/group`, used to test how `gpasswd` handles protected group metadata during member-list changes.

**Important symbols / configuration**
- Format: `group_name:passwd:admins:members`.
- Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`.
- `users:*::bin` mirrors `/etc/group` membership for `users`.
- `foo:*::` mirrors empty member list for `foo`.

**Dependencies**
- Must stay line-aligned by group name with `/etc/group`.
- Parsed by `gpasswd` and shadow library routines that coordinate updates between group files.

**Integration role**
- Secondary authority for group admins/members; `gpasswd` typically updates both group and gshadow representations.
- In this test family, presence/absence or usability of this file is central to behavior under test.

**Risks**
- Inconsistent membership between `/etc/group` and `/etc/gshadow` can produce ambiguity in expected outputs.
- If test truly simulates missing `gshadow`, this fixture may only be staging input and then removed; misunderstanding that step can misread test intent.

**Study notes**
- Track whether test checks graceful fallback to `/etc/group`-only operations and whether admin/member fields are preserved or ignored.

---

### FILE: `config/etc/passwd`

**Purpose**
- User account fixture supporting identity resolution for group membership operations in `gpasswd` tests.

**Important symbols / configuration**
- Format: `user:passwd:UID:GID:gecos:home:shell`.
- Contains system users plus test-relevant accounts:
  - `bin` (UID/GID 2) matches `users` supplementary membership in group fixture.
  - `foo` (UID/GID 1000, shell `/bin/false`) likely target/actor in test flow.
- `Debian-exim` and `foo` use non-login shells, indicating accounts exist for identity mapping, not interactive login.

**Dependencies**
- Cross-referenced by `/etc/group` member names.
- Paired with `/etc/shadow` for password/lock state completeness.

**Integration role**
- Ensures `gpasswd` can validate member usernames against known accounts when modifying group member lists.

**Risks**
- Missing user entries for referenced group members would make failures about account validity, not group-update logic.
- Primary GID relationships may affect edge-case expectations if test checks implicit membership semantics.

**Study notes**
- For this case, explicit supplementary membership (`users:...:bin`) is more important than primary-group mapping.

---

### FILE: `config/etc/shadow`

**Purpose**
- Password-shadow fixture completing account database realism for the test environment.

**Important symbols / configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a hash; most system users are `*` (no password login); `Debian-exim`/`foo` are `!` (locked).
- Aging fields are consistent and mostly uniform, reducing unrelated variability.

**Dependencies**
- Must align with usernames in `/etc/passwd`.
- Indirect dependency for tools that initialize NSS/account context during test commands.

**Integration role**
- Not the direct target of `gpasswd` member-list operations, but stabilizes auth/account lookup behavior in integration-style tests.

**Risks**
- Generally low for this specific test; drift from `/etc/passwd` usernames would break environment setup.
- If harness enforces strict file-permission semantics, shadow content/ownership expectations may still matter indirectly.

**Study notes**
- Treat this file as environmental scaffolding; focus analysis effort on `/etc/group` and `/etc/gshadow` diffs for behavioral assertions.


# Research: sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/config/etc/gshadow

Source group: `group-007395-0e2356721f03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/config/etc/group`

**Purpose**
Provides the primary group database fixture for this test case, defining baseline supplementary memberships before `usermod -a` behavior is exercised.

**Important symbols/configuration**
- Standard `/etc/group` format: `group_name:password_placeholder:GID:user_list`.
- `foo` user (UID/GID 1000 in related files) is already present in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- Mix of empty and populated member lists validates append semantics on both states.
- Contains both system groups and user-specific group `foo:x:1000:`.

**Dependencies**
- Must stay consistent with:
  - `/etc/passwd` for existing users (`foo`, `root`, system users).
  - `/etc/gshadow` for shadow-group metadata of same group names.

**Integration role**
Acts as one half of authoritative group membership state used by `usermod` tests; likely used to confirm no duplicate membership and correct append behavior for an already-member supplementary group.

**Risks**
- Drift vs `gshadow` can cause ambiguous or tool-dependent outcomes.
- Reordering or changing memberships can silently invalidate expected test assertions.
- Reusing realistic distro-like group set may hide which entries are actually assertion-critical.

**Study notes**
- Focus on groups where `foo` is already a member; those are the likely target conditions for “existing supplementary group.”
- Track membership transitions in both `group` and `gshadow` after test execution.

---

## FILE: `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/config/etc/gshadow`

**Purpose**
Shadow companion fixture for group security/admin/member data, paired with `/etc/group` in the same test scenario.

**Important symbols/configuration**
- `/etc/gshadow` format: `group:passwd:admins:members`.
- Many entries use `*` (locked/no usable group password), with selective admin/member assignments.
- Notable populated entries for `foo`:
  - `sys:*::root`
  - `adm:*::root,foo`
  - `tty:*::foo`
  - `fax:*:foo:foo`
  - `cdrom:*:foo:foo`
  - `floppy:*::foo`
- Some groups use `x` (`crontab`, `Debian-exim`) rather than `*`, useful as variation in parser/handling paths.

**Dependencies**
- Must align by group name with `/etc/group`.
- Member/admin usernames must exist in `/etc/passwd` for coherent fixture semantics.

**Integration role**
Ensures `usermod` group updates are validated against both visible group list (`group`) and shadow group metadata (`gshadow`), which some tools update together.

**Risks**
- Intentional mismatches vs `/etc/group` (e.g., `tty` has `foo` here but empty in `group`) can be either edge-case coverage or accidental inconsistency; test expectations must account for this.
- Admin/member duplication (`foo` in both fields for some groups) may trigger corner-case logic.

**Study notes**
- Compare pre/post behavior separately for `admins` and `members`; `usermod` should typically affect member lists, not admin lists.
- Flag any group where `group` and `gshadow` disagree before the test.

---

## FILE: `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/config/etc/passwd`

**Purpose**
User account fixture defining identities referenced by group files and targeted by `usermod`.

**Important symbols/configuration**
- `/etc/passwd` format: `user:x:UID:GID:gecos:home:shell`.
- Target user: `foo:x:1000:1000::/home/foo:/bin/false`.
- Includes common system accounts with canonical low UIDs.
- `foo` and `Debian-exim` use `/bin/false`, indicating non-login accounts (test focuses on account metadata edits, not interactive login).

**Dependencies**
- Primary GIDs must exist in `/etc/group` (e.g., `foo` GID 1000).
- Usernames referenced in `/etc/group` and `/etc/gshadow` should exist here.

**Integration role**
Provides authoritative user existence/UID/GID map so `usermod` operations can resolve and mutate membership for `foo`.

**Risks**
- Missing or altered `foo` entry would invalidate test preconditions.
- UID/GID changes can unintentionally shift expected behavior from supplementary-group logic to primary-group edge cases.

**Study notes**
- For this test, `foo` identity stability is critical; most other users are environmental realism.
- Confirm whether assertions care about shell/home fields (likely not).

---

## FILE: `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/config/etc/shadow`

**Purpose**
Password-aging/authentication fixture backing `/etc/passwd` users in the test environment.

**Important symbols/configuration**
- `/etc/shadow` format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `foo:!` and `Debian-exim:!` indicate locked password logins.
- Most system users use `*` (disabled auth), and standard aging values (`0:99999:7`) are present.
- `root` has an actual hash, likely for baseline realism.

**Dependencies**
- Username set must match `/etc/passwd`.
- Not directly tied to group membership, but required for coherent account database state in full shadow-utils flows.

**Integration role**
Completes account database fixture so tools under test operate in a realistic NSS/shadow environment, even when exercising group-only mutations.

**Risks**
- Inconsistent user lists with `/etc/passwd` can cause tool failures unrelated to the intended test objective.
- Password state (`!`, `*`, hash) could affect tests if any command path checks account validity beyond group edits.

**Study notes**
- Treat as supporting fixture; likely not assertion focus unless test harness invokes broader account validation.
- Keep username parity with `/etc/passwd` as the key invariant.


# Research: sources/base-system/shadow/tests/cktools/grpck/27_grpck_sort_no_gshadow_file/config/etc/gshadow

Source group: `group-004911-c9de3f07661e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Test fixture for `grpck` group-database validation/sort behavior in case `27_grpck_sort_no_gshadow_file`.
- Provides intentionally non-canonical ordering of group entries.

**Important symbols/config**
- Standard `group` format: `name:passwd:gid:members`.
- Entries are not strictly sorted (e.g., `root` with GID `0` appears after higher GIDs; `kmem` GID `15` precedes `sys` GID `3`).
- Contains both system groups and user groups (`users:x:100:foo`, `foo:x:1000:`).
- Includes `Debian-exim:x:102:` and `crontab:x:101:`.

**Dependencies / integration**
- Cross-checked by `grpck` against:
  - `passwd` (member usernames and primary GIDs),
  - `gshadow` (group presence and metadata alignment).
- Acts as the primary target for sort/consistency checks in this test scenario.

**Risks**
- Fixture assumptions are distro-flavored (Debian-style accounts/groups), reducing portability expectations.
- Ordering anomalies are intentional for test coverage but could be misread as data corruption outside test context.

**Study notes**
- Focus on how `grpck` handles unsorted records and whether it rewrites/sorts when companion `gshadow` is missing or inconsistent.
- Compare membership fidelity for `foo` across all account/group files.

---

## `config/etc/gshadow`
**Purpose**
- Companion secure group database fixture for `grpck` synchronization checks.

**Important symbols/config**
- Standard `gshadow` format: `name:passwd:admins:members`.
- Most entries use `*` (locked/disabled group password), but `crontab:x::` is an outlier.
- Present groups largely mirror `group`, but not fully (e.g., no `Debian-exim` entry).
- `users:*::` does not include member `foo` despite `group` having `users:x:100:foo`.

**Dependencies / integration**
- Must align with `group` on group-name set and membership/admin lists.
- Used by `grpck` for cross-file consistency diagnostics/fixes.

**Risks**
- Mismatched group set (`Debian-exim` missing) and member list drift (`users`) are likely intentional fault conditions.
- Test name says “no_gshadow_file” while fixture includes one; harness behavior likely controls final test condition.

**Study notes**
- Track whether test removes/ignores this file at runtime.
- Verify whether expected `grpck` output flags missing/misaligned entries versus sorting behavior only.

---

## `config/etc/passwd`
**Purpose**
- Account database fixture used to validate group membership and primary GID relationships.

**Important symbols/config**
- Standard `passwd` format: `user:passwd:uid:gid:gecos:home:shell`.
- Includes system users plus `foo:x:1000:1000:::/bin/false`.
- Primary GID mappings tie into `group` entries (e.g., `games`→`60`, `man`→`12`, `Debian-exim`→`102`).

**Dependencies / integration**
- Referenced by `grpck` to confirm:
  - member usernames in `group` exist,
  - user primary groups are coherent with group database.
- Linked with `shadow` for password-aging/auth fields.

**Risks**
- If `group` entries are altered during sorting/fixing, primary GID relationships must remain intact.
- Service-account-heavy fixture may hide edge cases for normal interactive users.

**Study notes**
- Check whether `foo` consistency is enforced across `passwd`, `group`, and `gshadow`.
- Confirm behavior for users whose primary group may be absent/incomplete in `gshadow`.

---

## `config/etc/shadow`
**Purpose**
- Secure password-aging/auth fixture paired with `passwd` for account completeness in the test environment.

**Important symbols/config**
- Standard `shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an actual hash; most system accounts are `*`; `Debian-exim` and `foo` are `!` (locked).
- Aging values are mostly uniform (`12977`/`99999`/`7`), reducing noise for grpck-focused tests.

**Dependencies / integration**
- Username set should mirror `passwd`.
- Not directly a group file, but part of coherent NSS/auth fixture used by test tooling.

**Risks**
- Hardcoded legacy hash/aging values are test artifacts, not security guidance.
- Divergence from `passwd` usernames would indicate fixture breakage affecting broader tool checks.

**Study notes**
- For this work item, `shadow` is mostly support context; primary research focus remains `group`↔`gshadow` consistency and sort behavior.


# Research: sources/base-system/shadow/tests/log/faillog/45_faillog-m-u_open_range/config/etc/gshadow

Source group: `group-006469-484d2387fb6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
Provides the primary group database fixture for a shadow/faillog test scenario (inferred from path `.../faillog/45_faillog-m-u_open_range/...`).

**Important symbols/configuration**
- Standard `/etc/group` format: `name:passwd_placeholder:GID:members`.
- Mix of system GIDs (`0..102`) and regular groups (`users:100`, `foo:1000`).
- `foo` appears in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`), useful for membership-related behavior checks.
- Includes service groups like `crontab:101`, `Debian-exim:102`.

**Dependencies**
- Parsed with `/etc/passwd` + `/etc/gshadow` by libc/NSS and shadow tools.
- Group membership resolution depends on matching usernames existing in `passwd`.

**Integration role**
- Defines canonical group IDs and supplementary memberships that test code can query while exercising UID/user-range operations.

**Risks**
- Potential intentional mismatch with `gshadow` memberships (e.g., `users`/`tty`) can cause divergent behavior across tools.
- If reused outside test fixtures, weak/insecure conventions could be unsafe.

**Study notes**
- Cross-check every group entry against `gshadow` for parity; mismatches are likely deliberate edge-case inputs.

---

### `config/etc/gshadow`
**Purpose**
Companion secure group database fixture for the same test.

**Important symbols/configuration**
- `/etc/gshadow` format: `name:passwd:admins:members`.
- Most entries use `*` (locked/no group password), but `crontab` and `Debian-exim` use `x`.
- Explicit admin/member assignments for some groups (`fax`, `cdrom`, `disk`, `tty`) that do not always mirror `/etc/group`.

**Dependencies**
- Must align with `/etc/group` group names/GIDs for consistent resolution.
- Consumed by shadow-aware tools for privileged group operations.

**Integration role**
- Adds secure-group metadata (admins/password field) to the base group fixture, enabling tests of dual-file group state handling.

**Risks**
- Membership/admin drift from `/etc/group` can expose parser/merging edge cases.
- `x` vs `*` password markers may trigger branch-specific behavior in utilities.

**Study notes**
- Compare groups with explicit admins/members (`tty`, `disk`, `users`, `fax`, `cdrom`) to understand intended inconsistency coverage.

---

### `config/etc/passwd`
**Purpose**
User account fixture for the faillog test case, including system and regular users across an “open” UID range.

**Important symbols/configuration**
- `/etc/passwd` format: `user:x:UID:GID:gecos:home:shell`.
- Regular users: `foo(1000)`, `bar(1001)`, `baz(1002)`; likely central to `-u` range testing.
- Mixed shells (`/bin/sh`, `/bin/bash`, `/bin/false`) and service accounts.
- Entry order is not strictly UID-sorted (`bar` appears early), useful for iteration-order robustness.

**Dependencies**
- References groups by primary GID; must match `/etc/group`.
- Authentication/lock state comes from `/etc/shadow`.

**Integration role**
- Supplies target users and UID distribution for faillog operations over ranges, including service/system accounts and ordinary users.

**Risks**
- Non-sorted entries can break code that incorrectly assumes monotonic UID order.
- Reuse outside tests would be unsafe without hardened passwords/shadow policy.

**Study notes**
- Focus on UID window `1000–1002` and interactions with users absent/present in supplemental groups.

---

### `config/etc/shadow`
**Purpose**
Secure password-aging/auth-state fixture paired with `passwd` for this test.

**Important symbols/configuration**
- `/etc/shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an MD5-style hash (`$1$...`), many service users have `*` (non-login), some have `!` (locked: `bar`, `Debian-exim`).
- `foo:a` and `baz:b` are intentionally weak/nonstandard-looking values for test behavior.
- Aging values mostly uniform (`12977:0:99999:7`), with `root` slightly different (`12991`).

**Dependencies**
- Must map exactly to usernames in `/etc/passwd`.
- Evaluated by shadow utilities and PAM/authentication paths during account operations.

**Integration role**
- Enables testing of faillog/user-range handling across varied auth states: hashed, locked, disabled, and unusual password fields.

**Risks**
- Plain/weak entries (`a`, `b`) and legacy hash style are insecure outside controlled tests.
- Inconsistencies with passwd users would cause hard failures; current set appears aligned.

**Study notes**
- Classify users by password marker (`$1$`, `*`, `!`, simple token) to map expected tool behavior under mixed account states.


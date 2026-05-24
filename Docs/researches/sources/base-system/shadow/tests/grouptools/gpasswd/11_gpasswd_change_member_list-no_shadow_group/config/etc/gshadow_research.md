# Research: sources/base-system/shadow/tests/grouptools/gpasswd/11_gpasswd_change_member_list-no_shadow_group/config/etc/gshadow

Source group: `group-005787-05d461da8cec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**  
Primary group database fixture for the `gpasswd` test case `11_gpasswd_change_member_list-no_shadow_group`. It defines baseline groups and the target membership state to mutate/validate.

**Important symbols / configuration**  
- `users:*:100:foo,bin` is the key record: GID `100`, members `foo,bin`, and group password field `*` (locked/no usable group password).
- `foo:x:1000:` exists as a separate group matching user `foo`’s private group style setup.
- Most system groups are standard Debian-like defaults and provide realistic noise/context for parser behavior.

**Dependencies**  
- Consumed with `/etc/gshadow` for shadow-group metadata consistency checks.
- Relies on `/etc/passwd` identities (`foo`, `bin`) for meaningful membership entries.

**Integration role**  
Acts as the authoritative pre-state for member-list operations; likely the file expected to change when `gpasswd` rewrites group members.

**Risks**  
- `bin` is listed as a member in `users` but there is no `bin` account in provided `/etc/passwd` (only a system user named `bin` exists here, so this is valid; risk is mainly semantic confusion).
- Mismatch risk with `gshadow` because no `users` entry exists there.

**Study notes**  
The test name strongly suggests behavior when a group exists in `/etc/group` but not in `/etc/gshadow`; this file is central to that condition.

---

### `config/etc/gshadow`
**Purpose**  
Shadow-group fixture paired with `/etc/group`, intentionally incomplete for this scenario.

**Important symbols / configuration**  
- Contains many groups with `*::` (no admins, no member list in gshadow).
- Includes `crontab:x::` and `Debian-exim:x::` variants.
- **Notably missing**: no `users` entry, despite `users` existing in `/etc/group`.

**Dependencies**  
- Parsed jointly with `/etc/group` by `gpasswd`/group-management logic.
- File format expectations come from shadow-utils grouptools behavior.

**Integration role**  
Creates the negative condition (“no shadow group”) required by the test: group record present in `/etc/group` but absent in `/etc/gshadow`.

**Risks**  
- Tool behavior may differ by policy: auto-create missing gshadow entry vs error/failure.
- Any strict consistency checker would flag this as database divergence.

**Study notes**  
This omission is likely deliberate and is the key trigger for the test’s edge-case path.

---

### `config/etc/passwd`
**Purpose**  
User account fixture to support group membership and identity resolution during `gpasswd` operations.

**Important symbols / configuration**  
- `foo:x:1000:1000:::/bin/false` provides a non-login regular user used in membership tests.
- System accounts (`root`, `daemon`, `www-data`, etc.) create realistic environment context.
- `bin:x:2:2:...` exists, matching membership reference in `users` group.

**Dependencies**  
- Mapped with `/etc/group` member names.
- Indirectly tied to `/etc/shadow` for account password state.

**Integration role**  
Provides valid principals so group-member mutations can be validated against existing usernames.

**Risks**  
- `/bin/false` shells prevent interactive login but do not block group DB edits; low risk for this test.
- If test tooling assumes writable/home-present users, `foo` has empty gecos/home fields which may matter in unrelated tests.

**Study notes**  
For this case, presence of `foo` is the critical part; most other entries are environmental scaffolding.

---

### `config/etc/shadow`
**Purpose**  
Password-shadow fixture enabling authentication/account-state context for the same test environment.

**Important symbols / configuration**  
- `root` has a hash; most system users are locked with `*`.
- `Debian-exim` and `foo` use `!` (explicitly locked passwords).
- Standard aging fields (`12977`/`12991`, `0:99999:7`) are populated.

**Dependencies**  
- Complements `/etc/passwd` account definitions.
- May be consulted if `gpasswd` path requires credential verification for caller/user operations.

**Integration role**  
Supplies coherent account security metadata so the grouptools test runs in a realistic shadow-enabled setup.

**Risks**  
- If a test path needs password-based auth for `foo`, `!` lock would prevent it.
- Historical day counts are synthetic; safe unless tests assert exact aging semantics.

**Study notes**  
This file appears mostly infrastructural; the main edge condition for this work item remains the `/etc/group` vs `/etc/gshadow` asymmetry.


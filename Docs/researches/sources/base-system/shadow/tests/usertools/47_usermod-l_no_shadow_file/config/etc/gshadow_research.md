# Research: sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/config/etc/gshadow

Source group: `group-007495-dacd937e716b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/config/etc/group`
- **Purpose**: Static fixture for a `usermod` test case; defines baseline primary/supplementary UNIX groups before mutation.
- **Important symbols/config**:
  - Canonical system groups (`root`, `daemon`, `sudo`, etc.) with Debian-like GIDs.
  - Test user/group `foo` appears as:
    - User-private group: `foo:x:1000:`
    - Supplementary memberships: `adm`, `lp`, `fax`, `floppy`, `users`.
- **Dependencies**:
  - Must align with `passwd` GIDs (`foo` primary GID `1000`) and partially with `gshadow` membership/admin fields.
- **Integration role**:
  - Input state for verifying whether `usermod -l` updates name references in `/etc/group`-style membership lists.
- **Risks**:
  - Membership drift vs `gshadow` is present; tests may rely on this exact inconsistency, so “cleanup” can invalidate expected behavior.
- **Study notes**:
  - Field layout: `name:passwd-placeholder:gid:member1,member2,...`.

### `sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture used to validate behavior when group security metadata exists.
- **Important symbols/config**:
  - Entries use `*`/`x` password markers; admin/member lists are explicitly set for some groups.
  - `foo` appears in admin/member fields for `fax` and `cdrom`; `tty` includes `foo` here though `group` has no `tty` members.
  - `users` has no members here, while `/etc/group` lists `foo`.
- **Dependencies**:
  - Coupled with `/etc/group` by group name; tooling may need to keep both files in sync on rename operations.
- **Integration role**:
  - Lets the test detect whether `usermod` touches only passwd/shadow, or also reconciles group-shadow metadata.
- **Risks**:
  - Intentional mismatch with `/etc/group` can cause false assumptions in code that expects strict synchronization.
- **Study notes**:
  - Field layout: `name:passwd:admins:members`; empty admins/members are meaningful.

### `sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/config/etc/passwd`
- **Purpose**: Core account database fixture for the test scenario.
- **Important symbols/config**:
  - `foo:blahblahblah:1000:1000::/home/foo:/bin/false` is the target-like non-system account.
  - Most system users use `x` in passwd field (expecting shadow), but `foo` has inline placeholder (`blahblahblah`), which is atypical and likely deliberate.
- **Dependencies**:
  - `foo` UID/GID (`1000/1000`) must match `/etc/group` `foo` group.
  - Username linkage to `/etc/shadow` entry `foo:...`.
- **Integration role**:
  - Primary object for `usermod -l` rename semantics; other files should reflect rename side effects.
- **Risks**:
  - Mixed password storage style (`x` vs literal token) may exercise edge paths; changing it may alter test intent.
- **Study notes**:
  - Field layout: `name:passwd:uid:gid:gecos:home:shell`.

### `sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/config/etc/shadow`
- **Purpose**: Account password-aging/lock fixture paired with `passwd`.
- **Important symbols/config**:
  - `root` has an MD5-style hash (`$1$...`); many system accounts use `*` (non-login), while `Debian-exim` and `foo` use `!` (locked).
  - Uniform aging values (`12977/12991`, min `0`, max `99999`, warn `7`) reduce variance.
- **Dependencies**:
  - Names must match `/etc/passwd` for account-level operations.
- **Integration role**:
  - Supports validation of whether rename logic updates shadow entries (or behavior when shadow handling is constrained by test setup).
- **Risks**:
  - Security semantics (`*` vs `!` vs hash) are behaviorally significant; altering markers changes login-lock expectations.
- **Study notes**:
  - Field layout: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `!` typically indicates locked password state.


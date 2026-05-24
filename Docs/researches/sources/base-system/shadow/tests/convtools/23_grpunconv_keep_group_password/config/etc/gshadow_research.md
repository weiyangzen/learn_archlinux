# Research: sources/base-system/shadow/tests/convtools/23_grpunconv_keep_group_password/config/etc/gshadow

Source group: `group-005094-370fa50416b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/convtools/23_grpunconv_keep_group_password/config/etc/group`
- **Purpose:** Primary group database fixture for test case `23_grpunconv_keep_group_password`; provides pre-conversion group state.
- **Important symbols/config:**
  - `group` format: `name:passwd:GID:members`.
  - Most system groups use `x` in password field (shadowed group password model).
  - `users:x:100:foo` links user `foo` as a supplementary member.
  - `foo:$1$foogroupPassword:1000:` is the key case: group `foo` has an explicit hash-like password in `/etc/group`.
- **Dependencies:** Paired with `gshadow` for group password/admin metadata; `foo`/GID `1000` also aligns with `passwd` user/group IDs.
- **Integration role:** Baseline input to validate how `grpunconv` handles existing `/etc/group` password content when `/etc/gshadow` also has data.
- **Risks:** Conflicting password sources (`group` vs `gshadow`) can cause nondeterministic expectations if tool behavior is misunderstood.
- **Study notes:** This file suggests the test asserts preservation of group-side password data for at least one group (`foo`).

## `sources/base-system/shadow/tests/convtools/23_grpunconv_keep_group_password/config/etc/gshadow`
- **Purpose:** Shadowed group database fixture used alongside `/etc/group`.
- **Important symbols/config:**
  - `gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (non-usable password).
  - `crontab:x::` and `Debian-exim:x::` explicitly use `x`.
  - `foo:fooshadowpass::` gives `foo` a separate gshadow password value (different from `/etc/group`).
- **Dependencies:** Directly coupled to same group names in `/etc/group`; especially `foo`.
- **Integration role:** Provides conflicting password source to exercise conversion precedence/retention logic.
- **Risks:** `foo` value is plain-looking text, not hash-formatted; if consumed literally, security semantics differ from hashed entries.
- **Study notes:** This is the critical contrast file for “keep_group_password” behavior.

## `sources/base-system/shadow/tests/convtools/23_grpunconv_keep_group_password/config/etc/passwd`
- **Purpose:** User account fixture completing a realistic `/etc` test environment.
- **Important symbols/config:**
  - `passwd` format: `name:passwd:UID:GID:gecos:home:shell`.
  - System users mostly use `x` placeholders; `foo:foopass:1000:1000:::/bin/false` is intentionally non-shadowed-looking.
  - `foo` UID/GID `1000` matches `foo` group in `/etc/group`.
- **Dependencies:** Logical pair with `/etc/shadow`; identity linkage with group DB via UID/GID.
- **Integration role:** Likely control context to ensure group conversion tooling does not accidentally alter user account files.
- **Risks:** Mixed shadowing style (`x` vs direct password text) can hide assumptions in tools/tests if user DB handling leaks into group conversion paths.
- **Study notes:** `foo` is a cross-file anchor (same principal in passwd/shadow/group/gshadow).

## `sources/base-system/shadow/tests/convtools/23_grpunconv_keep_group_password/config/etc/shadow`
- **Purpose:** Shadow password fixture for user accounts.
- **Important symbols/config:**
  - `shadow` format: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has `$1$...` hash-like value; most service users use `*`; `Debian-exim` uses `!` (locked style).
  - `foo:fooshadowpasswd:...` differs from `passwd`’s `foopass`, intentionally inconsistent.
- **Dependencies:** Paired with `/etc/passwd`; users align with group principals.
- **Integration role:** Supplies full account context while the test target is group conversion; helps catch unintended side effects.
- **Risks:** Intentional inconsistency between passwd/shadow and group/gshadow may confuse test readers unless they focus on the specific conversion domain.
- **Study notes:** Treat as environmental fixture, not the primary assertion surface; main behavioral signal remains `group` vs `gshadow` for `foo`.


# Research: sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/config/etc/gshadow

Source group: `group-006378-4adc9fb4f898`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/config/etc/group`

**Purpose**
Fixture group database for a Shadow test case (`faillog/22_faillog_removed_user`). It defines the group-side account topology used when the test runs account/log maintenance logic.

**Important symbols/config**
- Format: `group_name:password_placeholder:GID:member_list`.
- System groups `0..102` plus `nogroup:65534`.
- User-facing entries:
  - `foo:x:1000:` (primary group for user `foo`).
  - `users:x:100:foo` plus multiple supplemental memberships for `foo` (`adm`, `lp`, `fax`, `floppy`).
- Notable integrity signal: `bar`/`baz` users (seen in `passwd`) have GIDs `1001`/`1002`, but no matching group entries here.

**Dependencies**
- Paired with `/etc/gshadow` for shadowed group auth/admin metadata.
- Consumed by Shadow tools (`userdel`, `group*`, possibly `pwck`/`grpck`) and NSS/glibc account lookups during tests.

**Integration role**
Provides deterministic group membership/ownership context so faillog-related operations can be validated against realistic account state.

**Risks**
- Cross-file inconsistency risk (missing groups for existing primary GIDs).
- Membership drift risk vs `gshadow` (some entries differ there), which may be intentional for negative-path validation.

**Study notes**
- In this fixture family, treat `group`+`gshadow` as a coupled test surface; mismatches are likely test stimuli, not accidental noise.

---

## `sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/config/etc/gshadow`

**Purpose**
Shadow group fixture complementing `etc/group`, carrying encrypted/administrative group metadata for the same test scenario.

**Important symbols/config**
- Format: `group_name:passwd:admins:members`.
- Most entries use `*` (locked/no direct group password).
- `crontab` and `Debian-exim` use `x` placeholder.
- Explicit admin/member settings for `foo` in some groups:
  - `fax:*:foo:foo`
  - `cdrom:*:foo:foo`
  - `tty:*::foo`, `floppy:*::foo`, etc.
- Several memberships differ from `group` (e.g., `tty`/`cdrom` member exposure differs).

**Dependencies**
- Must align logically with `etc/group` for normal operation; Shadow consistency check tools may flag divergence.
- Used by group-management code paths in Shadow tests.

**Integration role**
Lets the test exercise behavior when secret/admin group metadata exists and may not perfectly mirror plain group membership files.

**Risks**
- Intentional or accidental desync with `group` can change tool behavior (warnings/errors/repair actions).
- Password field semantics (`*`, `x`) matter for auth-related edge cases.

**Study notes**
- For this test set, differences between `group` and `gshadow` are likely valuable signals to observe in command output.

---

## `sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/config/etc/passwd`

**Purpose**
Primary account database fixture for the faillog removed-user scenario.

**Important symbols/config**
- Format: `login:passwd_placeholder:UID:GID:GECOS:home:shell`.
- Includes standard system accounts plus normal users:
  - `foo` (`1000:1000`), `bar` (`1001:1001`), `baz` (`1002:1002`).
- Security/behavior markers:
  - `Debian-exim` shell `/bin/false`.
  - Many service users use `/bin/sh`.
- Data-shape anomaly: groups `1001` and `1002` are not present in provided `etc/group`.

**Dependencies**
- Coupled with `etc/shadow` for password state.
- Referenced by faillog/account tools to resolve UID/account existence.

**Integration role**
Defines which users are “existing” when faillog cleanup/inspection logic runs; critical for detecting stale log entries tied to missing accounts.

**Risks**
- Primary GID missing from `group` can trigger validation issues or non-standard behavior in account tools.
- If the test expects a “removed user,” it may rely on external faillog data not shown here.

**Study notes**
- `bar`/`baz` presence with unmatched groups is likely intentional fixture stress, not production-valid layout.

---

## `sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/config/etc/shadow`

**Purpose**
Password-aging/auth state fixture corresponding to `etc/passwd` for the same test.

**Important symbols/config**
- Format: `login:hash_or_marker:lastchg:min:max:warn:inactive:expire:reserved`.
- Marker usage:
  - `root` has MD5-style hash (`$1$...`).
  - Many system users use `*` (non-login/locked).
  - `bar` and `Debian-exim` use `!` (locked).
  - `foo` and `baz` have simple placeholders `a`/`b` (test data, not real secure hashes).
- Aging values mostly uniform: `12977:0:99999:7` (except root `12991`).

**Dependencies**
- Must map 1:1 by username with `passwd` entries.
- Consumed by authentication/account-management code in Shadow test runs.

**Integration role**
Allows faillog-related logic to run against accounts with mixed lock/password states, while preserving deterministic aging metadata.

**Risks**
- Weak placeholder hashes (`a`, `b`) are test-only and unsafe outside fixtures.
- Username mapping drift with `passwd` would invalidate many account operations.

**Study notes**
- For removed-user faillog tests, shadow state is mostly control data; stale-entry behavior is usually driven by UID/account existence comparisons against `passwd`.


# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/config/etc/gshadow

Source group: `group-007675-730f607ecde1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/config/etc/group`
- **Purpose**: Static group database fixture for the `chpasswd` PAM test case (`33_chpasswd-e_invalid_user`), providing baseline GID/group-membership state.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus test user group `foo:x:1000:`.
  - Membership for `foo` appears in several groups (`adm`, `lp`, `fax`, `floppy`, `users`), giving nontrivial supplemental-group coverage.
  - Uses classic `name:x:gid:members` layout.
- **Dependencies**:
  - Must align with `passwd` user names (e.g., `foo`, `root`, `Debian-exim`) and with `gshadow` group names.
  - Consumed by NSS/libc account lookup during `chpasswd`-related user validation paths.
- **Integration role**: Supplies group-side identity context while the test exercises password-change behavior for valid/invalid usernames.
- **Risks**:
  - Any drift vs `gshadow` membership/admin fields can produce ambiguous failures.
  - Changing group membership of `foo` may alter PAM/NSS side effects and break test assumptions.
- **Study notes**:
  - Confirm group-name parity with `gshadow` and user-name parity with `passwd`.
  - Track whether test logic depends only on existence vs membership details.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/config/etc/gshadow`
- **Purpose**: Shadowed group credential/admin fixture paired with `group` for the same test environment.
- **Important symbols/config**:
  - Mostly `*` in password field (group password disabled), with a few `x` entries (`crontab`, `Debian-exim`).
  - Includes admin/member lists (e.g., `adm:*::root,foo`, `fax:*:foo:foo`, `cdrom:*:foo:foo`).
  - Format is `group:passwd:admins:members`.
- **Dependencies**:
  - Must match group names from `group`.
  - Used by shadow-group tooling/libshadow when group security data is read.
- **Integration role**: Completes account database realism so PAM/shadow code paths see both public and shadow group metadata.
- **Risks**:
  - Inconsistencies with `group` (admins/members not mirrored) can create fixture fragility.
  - Non-default password markers (`x` vs `*`) may unintentionally affect parsing/behavior in strict checks.
- **Study notes**:
  - Verify whether the target test asserts only `chpasswd` exit status or also file integrity after run.
  - If debugging failures, inspect group/gshadow synchronization first.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/config/etc/passwd`
- **Purpose**: User account fixture defining valid login names and UID/GID mappings for the invalid-user `chpasswd -e` scenario.
- **Important symbols/config**:
  - Contains core system accounts plus `foo:x:1000:1000::/home/foo:/bin/false`.
  - No plaintext passwords here (`x` placeholder points to `shadow`).
  - Mix of shells (`/bin/sh`, `/bin/false`, `/bin/bash`) gives realistic heterogeneity.
- **Dependencies**:
  - Must align with `shadow` (same usernames) and primary group IDs from `group`.
  - PAM/NSS lookup during `chpasswd` user resolution depends on this file.
- **Integration role**: Canonical source of which usernames are valid; critical for testing rejection path when input references a non-existent user.
- **Risks**:
  - Removing/renaming `foo` or changing UID/GID can invalidate test expectations.
  - Missing parity with `shadow` causes failures unrelated to target behavior.
- **Study notes**:
  - In this fixture, `foo` exists but is non-login (`/bin/false`), useful to separate “exists” from “interactive login capability.”
  - Check that all `passwd` users needing shadow entries are present in `shadow`.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/config/etc/shadow`
- **Purpose**: Shadow password-aging fixture used by the same test sandbox.
- **Important symbols/config**:
  - `root` has an actual hash (`$1$...`, MD5-crypt style), many system users are `*` (no login), `foo` and `Debian-exim` are `!` (locked).
  - Aging fields use stable values (`12977/12991`, `0:99999:7`), typical for deterministic test fixtures.
  - Format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- **Dependencies**:
  - Must mirror usernames from `passwd`.
  - Parsed by shadow utilities and PAM account modules during password update/validation flows.
- **Integration role**: Provides actual password state/lock state so `chpasswd -e` can be tested against realistic shadow semantics while focusing on invalid-user handling.
- **Risks**:
  - Hash/lock marker edits (`*`, `!`, hashed value) can shift code paths and mask the intended invalid-user assertion.
  - Aging-field format errors can cause parser failures that look like PAM failures.
- **Study notes**:
  - For this test, account existence likely matters more than hash correctness, but parser-valid shadow syntax is still essential.
  - If failures occur early, verify shadow line structure and username parity before PAM deep-dive.


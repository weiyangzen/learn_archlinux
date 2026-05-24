# Research: sources/base-system/shadow/tests/convtools/24_grpunconv_no_gshadow_entry/config/etc/gshadow

Source group: `group-005097-313793f5247a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/24_grpunconv_no_gshadow_entry/config/etc/group`

- **Purpose**: Test fixture for canonical `/etc/group` input in a `grpunconv` edge-case scenario (`no_gshadow_entry`).
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:member_list`.
  - Most entries use `x` in password field (shadowed group password model).
  - `users:x:100:foo` gives `foo` supplementary membership in `users`.
  - Contains groups not present in paired `gshadow` fixture (notably `mail`, `utmp`), and no `bar` group.
- **Dependencies**: Parsed with `/etc/gshadow` by Shadow conversion tools; identity relationships also tie to `/etc/passwd` users and primary/supplementary groups.
- **Integration role**: Baseline group database the test mutates/validates during conversion behavior when gshadow entries are missing/misaligned.
- **Risks**:
  - Group↔gshadow name mismatch can cause dropped/unchanged password/admin/member metadata during conversion.
  - Fixture realism can hide which missing group is the actual assertion target unless checked against expected outputs.
- **Study notes**: Compare with expected post-run artifacts to confirm whether missing gshadow entries are tolerated, synthesized, or treated as errors.

## FILE: `sources/base-system/shadow/tests/convtools/24_grpunconv_no_gshadow_entry/config/etc/gshadow`

- **Purpose**: Shadow-group companion fixture used to trigger “no gshadow entry” behavior.
- **Important symbols/config**:
  - Format: `group_name:passwd:admins:members`.
  - Most groups use `*` (locked/disabled group password), while `crontab` and `Debian-exim` use `x`.
  - Includes extra `bar:*::` entry with no matching group in `/etc/group`.
  - Missing entries for some `/etc/group` names (e.g., `mail`, `utmp`).
- **Dependencies**: Consumed with `/etc/group` by `grpconv`/`grpunconv` tooling; semantic mapping is by group name.
- **Integration role**: Injects intentional inconsistency (both missing and extra entries) to test robustness of conversion logic.
- **Risks**:
  - Extra gshadow-only entries may be ignored or trigger warnings depending on tool behavior/version.
  - Password token differences (`*` vs `x`) can affect expected transformed group password field values.
- **Study notes**: Check testcase assertions for expected handling of unmatched gshadow rows (`bar`) versus unmatched group rows (`mail`/`utmp`).

## FILE: `sources/base-system/shadow/tests/convtools/24_grpunconv_no_gshadow_entry/config/etc/passwd`

- **Purpose**: User account fixture providing UID/GID context for group conversion tests.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Service/system accounts plus `foo` (`UID/GID 1000`, shell `/bin/false`).
  - `foo` primary group is `1000` and also supplementary member of `users` in `/etc/group`.
- **Dependencies**: Links logically to `/etc/group` by GID and member names; shadow passwords live in `/etc/shadow`.
- **Integration role**: Ensures test environment has coherent user/group references while conversion tools operate on group databases.
- **Risks**:
  - If group `1000` naming is absent or mismatched in `/etc/group`, identity consistency is partial (still valid for parser tests, but semantically odd).
  - Non-login shells reduce login-path side effects, which is good for deterministic tests.
- **Study notes**: Useful to verify that conversion behavior is independent of login/password account semantics.

## FILE: `sources/base-system/shadow/tests/convtools/24_grpunconv_no_gshadow_entry/config/etc/shadow`

- **Purpose**: Password-shadow fixture for user accounts, mostly orthogonal but needed for complete passwd/shadow test config.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`), many service users `*` (locked), `Debian-exim`/`foo` use `!` (locked).
  - Common aging values (`12977`, `0:99999:7`) standardize account policy across fixture.
- **Dependencies**: Paired with `/etc/passwd`; not the direct target of `grpunconv` but part of full account database state.
- **Integration role**: Stabilizes account-auth context so group conversion tests run without unrelated account parsing failures.
- **Risks**:
  - Hash algorithm/token semantics can vary by platform policy, but fixture is test-local and deterministic.
  - If any tool under test unexpectedly touches shadow state, locked markers could influence side behavior.
- **Study notes**: Treat as supporting fixture; primary assertions for this work item should remain in group/gshadow transformation outcomes.


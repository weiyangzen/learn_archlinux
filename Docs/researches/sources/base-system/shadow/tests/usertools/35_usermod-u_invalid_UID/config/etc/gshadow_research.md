# Research: sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/config/etc/gshadow

Source group: `group-007447-90e82463d1eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `usermod -u` invalid-UID test case; defines baseline supplementary groups before the test mutates or validates account state.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `nogroup`, etc.) with fixed low GIDs.
  - Test-relevant users/groups: `foo` (uid/gid context around `1000`), `foo2` (`1001`), plus memberships like `adm`, `lp`, `fax`, `floppy`, `users`.
  - Format: `group:password_placeholder:gid:member_list`.
- **Dependencies / integration role**:
  - Must align with `passwd` primary GIDs and with `gshadow` group names.
  - Consumed by shadow-utils test harness as input state for `usermod` behavior checks.
- **Risks**:
  - Any drift in usernames/GIDs vs `passwd` can invalidate expected test behavior.
  - Membership mismatches with `gshadow` can obscure whether failures come from UID logic vs fixture inconsistency.
- **Study notes**:
  - Focus on `foo`/`foo2` identity and memberships; these are likely the mutation targets or comparison anchors.

### `sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/config/etc/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture providing secure-group metadata for the same invalid-UID test scenario.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Mostly `*`-locked entries; some use `x` (`crontab`, `Debian-exim`) to mirror varied real-world states.
  - Includes explicit admin/member assignments (e.g., `fax`, `cdrom`, `disk` admin field).
- **Dependencies / integration role**:
  - Must share group namespace with `/etc/group`; shadow tools may read/update both files together.
  - Acts as integrity counterpart when user/group updates are attempted.
- **Risks**:
  - Visible divergence from `/etc/group` membership in several entries may be intentional but can complicate debugging.
  - If test assertions assume strict sync between files, this fixture can create false positives/negatives.
- **Study notes**:
  - Check whether this test expects “no write on failure”; if so, preexisting inconsistencies are part of baseline, not regression.

### `sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/config/etc/passwd`
- **Purpose**: `/etc/passwd` baseline for user database state used by `usermod -u` invalid UID tests.
- **Important symbols/config**:
  - System users plus test users:
    - `foo:x:1000:1000::/home/foo:/bin/false`
    - `foo2:x:1001:1001::/home/foo2:/bin/false`
  - Primary UID/GID mappings are explicit and conventional for fixture-driven tests.
  - Non-login/system shells mostly `/bin/sh`; test users disabled with `/bin/false`.
- **Dependencies / integration role**:
  - Cross-file key with `/etc/shadow` (same usernames) and `/etc/group` (primary/supplementary group coherence).
  - Likely the primary file `usermod -u` attempts to change; others validate side effects.
- **Risks**:
  - If invalid UID validation boundaries change upstream, fixture coverage may miss edge classes (negative, overflow, duplicate UID).
  - Hardcoded service accounts can differ across distros, reducing portability if reused outside this harness.
- **Study notes**:
  - Track expected invariants: on invalid UID input, `foo`/`foo2` UID fields should remain unchanged.

### `sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/config/etc/shadow`
- **Purpose**: `/etc/shadow` authentication-aging fixture paired with `passwd` for the invalid-UID `usermod` test.
- **Important symbols/config**:
  - Format: `user:password_hash_or_marker:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`); most system users are `*`; test/service users (`foo`, `foo2`, `Debian-exim`) are `!`-locked.
  - Aging values (`12977`, `99999`, `7`) are fixed test constants.
- **Dependencies / integration role**:
  - Username set must match `/etc/passwd`; usermod workflows may touch both files depending on operation.
  - Serves as non-UID data integrity check: invalid UID operations should not corrupt auth metadata.
- **Risks**:
  - Legacy hash format/date constants can look stale; accidental normalization by tooling may break golden outputs.
  - Any username mismatch with `passwd` can trigger unrelated account resolution errors.
- **Study notes**:
  - In this scenario, shadow content is mainly a stability oracle: verify failed `usermod -u` does not alter lock/hash/aging fields.


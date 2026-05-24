# Research: sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negativ/config/etc/gshadow

Source group: `group-008062-f943482b2017`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negativ/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `usermod` negative-usage test case (`bad -f` by directory name). It defines group namespace and GIDs the tool should parse.
- **Important symbols/configuration**:
  - Format is `name:x:GID:members`.
  - Mostly system-style groups (`root`, `daemon`, `sudo`, `users`, `nogroup`).
  - No explicit member lists; all trailing member fields are empty.
  - Includes `crontab` and `Debian-exim` with GIDs `101` and `102`, matching Debian-like layouts.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs.
  - Paired with `gshadow` for shadow-group metadata.
- **Integration role**:
  - Provides deterministic group DB input so `usermod` argument-validation behavior can be tested without host system variance.
- **Risks**:
  - Debian-specific ID map may not reflect other distro defaults.
  - Empty member lists can hide supplementary-group edge cases.
- **Study notes**:
  - Verify whether the test expects *no mutation* of this file on invalid `-f`.
  - Check sibling test driver for assertions on exit code vs file-diff behavior.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negativ/config/etc/gshadow`

- **Purpose**: Shadow-group companion fixture to `/etc/group`, used to keep group security metadata coherent during test execution.
- **Important symbols/configuration**:
  - Format is `name:passwd:admins:members`.
  - Most entries use `*` (locked/unused group password field).
  - `crontab` and `Debian-exim` use `x`, mirroring systems where password pointer semantics are preserved.
  - Admin/member fields are empty for all groups.
- **Dependencies**:
  - Entry names must match `/etc/group` 1:1 to avoid parser/update failures.
- **Integration role**:
  - Ensures `usermod`/libshadow code paths that sync group files can run safely even in a negative test.
- **Risks**:
  - If tooling expects strict `*` or strict `!` semantics, mixed `*`/`x` may be a subtle portability point.
- **Study notes**:
  - Confirm whether test harness checks `gshadow` integrity after failed option parsing.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negativ/config/etc/passwd`

- **Purpose**: User account fixture defining login identities, UIDs/GIDs, homes, and shells for the negative `usermod` scenario.
- **Important symbols/configuration**:
  - Format is `name:x:UID:GID:GECOS:home:shell`.
  - Includes root and standard daemon/service users.
  - `nobody` uses UID/GID `65534`; `Debian-exim` uses `/bin/false`.
  - Password field is `x` for all entries, delegating auth data to `/etc/shadow`.
- **Dependencies**:
  - Primary GIDs should exist in `/etc/group`.
  - Names must map to `/etc/shadow` entries.
- **Integration role**:
  - Gives `usermod` a realistic account DB to parse while validating bad CLI usage.
- **Risks**:
  - No regular non-system human user entry; some `usermod` paths may be unexercised.
- **Study notes**:
  - Identify which username the test targets and whether that user exists here or is created during test setup.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negativ/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture backing `/etc/passwd` for the same test sandbox.
- **Important symbols/configuration**:
  - Format is `name:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - `root` has an MD5-crypt hash (`$1$...`), others mostly `*` (disabled), and `Debian-exim` has `!` (locked).
  - Aging values are consistent (`0:99999:7`) across most accounts.
- **Dependencies**:
  - Account names should align with `/etc/passwd`.
  - `passwd` `x` markers rely on this file being present/parseable.
- **Integration role**:
  - Maintains complete NSS-style local auth dataset so failures in test are attributable to CLI misuse, not missing account metadata.
- **Risks**:
  - Legacy MD5 hash marker for root is old-style and potentially policy-incompatible in stricter environments.
  - Subtle distinction between `*` and `!` can affect lock-state logic if the test accidentally reaches account-update code.
- **Study notes**:
  - For this negative usage case, confirm whether shadow file is expected untouched and whether timestamp fields are part of assertions.


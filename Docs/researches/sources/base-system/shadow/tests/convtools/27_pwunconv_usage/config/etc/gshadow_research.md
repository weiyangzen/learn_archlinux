# Research: sources/base-system/shadow/tests/convtools/27_pwunconv_usage/config/etc/gshadow

Source group: `group-005106-53934fb2005a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/27_pwunconv_usage/config/etc/group`

- **Purpose**: Static test fixture for Unix group database entries (`/etc/group`) in a `shadow` convtools test scenario.
- **Important symbols/configuration**:
  - Format: `group_name:passwd_placeholder:GID:members`.
  - Most entries use `x` in password field, implying group secrets are externalized to `gshadow`.
  - Includes system groups (`root`, `daemon`, `sudo`, `shadow`, etc.) plus Debian-specific groups (`Debian-exim`).
  - Mostly empty member lists, so membership is implicit/primary via user GID or managed elsewhere.
- **Dependencies**:
  - Must align with `gshadow` by group name and ordering assumptions used by tools/parsers.
  - GIDs here should match user primary GIDs in `passwd` where applicable (`www-data` 33, `backup` 34, etc.).
- **Integration role**:
  - Provides the non-secret group metadata baseline while `gshadow` carries protected group auth/admin fields.
- **Risks**:
  - Name/GID drift from `gshadow` can break conversion or consistency checks.
  - Missing members may hide secondary-group behavior if test expects explicit memberships.
- **Study notes**:
  - Useful to validate parser behavior for many low-number system groups and high GID `65534` (`nogroup`).

## FILE: `sources/base-system/shadow/tests/convtools/27_pwunconv_usage/config/etc/gshadow`

- **Purpose**: Protected group database fixture (`/etc/gshadow`) paired with `group`.
- **Important symbols/configuration**:
  - Format: `group_name:passwd:admins:members`.
  - Most entries use `*` (locked/no valid password).
  - Two entries (`crontab`, `Debian-exim`) use `x` instead of `*`, which is unusual and likely intentional for edge-case handling.
  - Empty admin/member fields throughout.
- **Dependencies**:
  - Must be synchronized with `/etc/group` group names.
  - Conversion tools may assume 1:1 mapping and compatible password-marker semantics.
- **Integration role**:
  - Supplies sensitive group auth state for convtools behavior under `pwunconv`-related usage tests.
- **Risks**:
  - Nonstandard markers (`x` here) may expose parser/tool differences.
  - If tooling expects `*`/`!` only, these rows can trigger divergent behavior.
- **Study notes**:
  - Compare handling of `*` vs `x` in group-password field across shadow utilities.

## FILE: `sources/base-system/shadow/tests/convtools/27_pwunconv_usage/config/etc/passwd`

- **Purpose**: Public account database fixture (`/etc/passwd`) for the conversion test.
- **Important symbols/configuration**:
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - Password field is `x` for all accounts, indicating hashes are in `/etc/shadow`.
  - Mix of service/system users and one privileged account (`root`).
  - Login shells vary (`/bin/bash`, `/bin/sh`, `/bin/false`, `/bin/sync`), giving account usability diversity.
- **Dependencies**:
  - Username set must match `/etc/shadow`.
  - UID/GID references should map to valid groups in `/etc/group`.
- **Integration role**:
  - Baseline account metadata that `pwunconv` typically rewrites by moving hashes back from `shadow` into this file (inferred from tool name/path).
- **Risks**:
  - Any mismatch with `shadow` entries can cause conversion failure or partial updates.
  - Service accounts with disabled shells should remain non-login after conversion.
- **Study notes**:
  - Includes sentinel account patterns (`nobody`, service daemons) useful for regression checks.

## FILE: `sources/base-system/shadow/tests/convtools/27_pwunconv_usage/config/etc/shadow`

- **Purpose**: Secure password-aging database fixture (`/etc/shadow`) paired with `passwd`.
- **Important symbols/configuration**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt hash (`$1$...`), others mostly `*` (locked/no password), `Debian-exim` uses `!` (locked).
  - Aging policy mostly uniform: `min=0`, `max=99999`, `warn=7`.
- **Dependencies**:
  - Usernames must match `/etc/passwd` exactly for conversion/linking.
  - Semantics of `*` vs `!` matter to auth behavior and should be preserved by tools.
- **Integration role**:
  - Core input for `pwunconv`-related behavior: source of password state to be merged/translated back into `passwd` (inferred).
- **Risks**:
  - Hash algorithm (`$1$` MD5) is legacy; good for compatibility testing but weak for real security.
  - Incorrect transformation of `*`/`!` could accidentally unlock or alter account state.
- **Study notes**:
  - Good fixture to test conversion of mixed password states (valid hash, locked, disabled) under uniform aging metadata.


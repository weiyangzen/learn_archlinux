# Research: sources/base-system/shadow/tests/subids/01_useradd_no_subids/data/gshadow

Source group: `group-006981-44be6e2017e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `group` (tests/subids/01_useradd_no_subids/data/group)

- **Purpose**: Static `/etc/group` fixture for a `useradd` subids test case where no subordinate ID behavior should be triggered.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, etc.) with expected low GIDs.
  - `foo:x:1000:` provides a regular, non-system group aligned to test user namespace.
  - Presence of both `users:x:100:` and `nogroup:x:65534:` supports typical distro defaults.
- **Dependencies**:
  - Must stay consistent with `gshadow` group name set.
  - `foo` GID (`1000`) should match `passwd` primary GID for `foo`.
- **Integration role**: Baseline group DB consumed by shadow tools during test execution; validates account/group creation logic independent of subid allocation.
- **Risks**:
  - Name/GID drift vs `passwd`/`gshadow` can cause false failures unrelated to subids.
  - Adding/removing groups may alter behavior in implicit “next free ID” logic in adjacent tests.
- **Study notes**: This fixture emphasizes realistic Debian-like group population to avoid edge-case-only behavior.

## `gshadow` (tests/subids/01_useradd_no_subids/data/gshadow)

- **Purpose**: Companion `/etc/gshadow` fixture matching `group`.
- **Important symbols/config**:
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`; `foo:!::` explicitly locked.
  - Empty admin/member lists (`::`) across entries.
- **Dependencies**:
  - Group names must align 1:1 with `group`.
  - Shadow suite parsers expect valid 4-field gshadow syntax.
- **Integration role**: Ensures group-shadow lookup succeeds while testing `useradd` behavior under no-subids conditions.
- **Risks**:
  - Mismatch with `group` can break tools before reaching subid-related assertions.
  - Small password-marker changes (`*`, `!`, `x`) may affect auth/group-management branches.
- **Study notes**: `foo` being locked in gshadow is intentional and avoids accidental credential semantics affecting test intent.

## `passwd` (tests/subids/01_useradd_no_subids/data/passwd)

- **Purpose**: `/etc/passwd` fixture defining existing users before test actions.
- **Important symbols/config**:
  - System accounts with canonical homes/shells.
  - `foo:x:1000:1000::/tmp/foo:/bin/foobar` is the key regular user fixture entry.
  - `nobody`/`nogroup` style high-ID account present for compatibility realism.
- **Dependencies**:
  - `foo` UID/GID must align with `group` (`foo` GID 1000).
  - User set should align with `shadow` entries.
- **Integration role**: Input state for `useradd`/NSS-style account checks; controls whether code paths treat account as system vs regular.
- **Risks**:
  - Nonexistent shell (`/bin/foobar`) may fail if a test unexpectedly validates shell executability.
  - UID/GID collisions or edits can shift allocation logic and mask subid-specific behavior.
- **Study notes**: The fixture appears designed to test account DB handling rather than login viability.

## `shadow` (tests/subids/01_useradd_no_subids/data/shadow)

- **Purpose**: `/etc/shadow` fixture for password-aging and lock-state context in the same no-subids scenario.
- **Important symbols/config**:
  - Most service users are locked (`*`), `Debian-exim` and `foo` use `!`.
  - `foo:!:@TODAY@:0:99999:7:12:13849:` includes `@TODAY@` token placeholder for date normalization in test harness.
  - Standard aging tuple pattern (`min=0`, `max=99999`, `warn=7`) across entries.
- **Dependencies**:
  - Must map to `passwd` usernames exactly.
  - Requires harness/template substitution support for `@TODAY@`.
- **Integration role**: Stabilizes password/aging-related code paths so subid test assertions aren’t polluted by unrelated account-expiry effects.
- **Risks**:
  - If `@TODAY@` substitution is skipped, parser failures or wrong age calculations can occur.
  - Changing lock markers can alter account-state branches in user-management tools.
- **Study notes**: This file is the strongest indicator the fixture is templated, not purely literal test data.


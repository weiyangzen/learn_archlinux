# Research: sources/base-system/shadow/tests/convtools/08_grpunconv_no_gshadow_file/config/etc/gshadow

Source group: `group-005051-1d8870a3b729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for a `shadow` convtools test case (`08_grpunconv_no_gshadow_file`), representing the non-secret group view (`name:passwd:GID:members`).
- **Important symbols/configuration**:
  - Most groups use `x` in field 2, meaning credentials are expected to be managed via `/etc/gshadow`.
  - `users:x:100:foo` explicitly ties supplementary membership for `foo`.
  - `foo:x:1000:` creates a private primary group matching user `foo` (UID/GID 1000 pattern).
  - Includes typical Debian-style system groups (`sudo`, `www-data`, `nogroup`, `Debian-exim`, etc.).
- **Dependencies**:
  - Must align with `/etc/gshadow` group names.
  - Must align with `/etc/passwd` primary GIDs for account consistency.
- **Integration role**:
  - Acts as the baseline/expected public group state during conversion-tool testing (likely `grpunconv` behavior validation).
- **Risks**:
  - Drift with `/etc/gshadow` (missing/extra groups) can expose conversion edge cases or failures.
  - Using `x` requires the shadow-group backend to exist and be synchronized.
- **Study notes**:
  - Compare this file against `gshadow` for one-to-one group coverage and member propagation.
  - Pay attention to entries where membership is only present on one side.

### `config/etc/gshadow`
- **Purpose**: Shadow group database fixture (`group:passwd:admins:members`) used to test conversion/sync logic with `/etc/group`.
- **Important symbols/configuration**:
  - Most entries use `*` (no valid group password).
  - `crontab:x::` and `Debian-exim:x::` are notable exceptions using `x`.
  - `bar:*::` exists here but has no matching group entry in `/etc/group`.
  - `foo:*::` exists and should map to `/etc/group` `foo`.
- **Dependencies**:
  - Strongly coupled to `/etc/group`; each gshadow group should usually have a group counterpart.
- **Integration role**:
  - Provides secret/admin/member metadata source for convtools reconciliation paths.
- **Risks**:
  - `bar` orphan entry is an intentional inconsistency candidate; conversion tools may warn, drop, or fail depending on policy.
  - Mixed password markers (`*` vs `x`) exercise parser/normalization branches.
- **Study notes**:
  - This file is key for edge-case coverage: mismatched inventory and password-marker handling.
  - Verify expected behavior when gshadow has extra groups not present in group.

### `config/etc/passwd`
- **Purpose**: Account identity fixture (`name:passwd:UID:GID:gecos:home:shell`) providing user-to-group linkage context.
- **Important symbols/configuration**:
  - `foo:x:1000:1000::/home/foo:/bin/false` aligns with group `foo` GID 1000.
  - System/service accounts use low UIDs and non-login shells (`/bin/sh`, `/bin/false`).
  - `nobody` uses `65534` paired with `nogroup`.
- **Dependencies**:
  - Depends on `/etc/group` for valid primary GID resolution.
  - Password lock/auth status delegated to `/etc/shadow`.
- **Integration role**:
  - Supplies user/group consistency constraints around conversion tests (even if test target is group tooling).
- **Risks**:
  - GID mismatches would create ambiguous ownership semantics during validation.
  - Service-user shells and homes should remain untouched by group conversion tools.
- **Study notes**:
  - Use this file to confirm primary-group integrity while investigating group/gshadow conversion outcomes.

### `config/etc/shadow`
- **Purpose**: Secret password-aging fixture (`name:hash:lastchg:min:max:warn:inactive:expire:reserved`) for account auth state.
- **Important symbols/configuration**:
  - `root` has a hash (`$1$...`, MD5-crypt style legacy test value).
  - Most system users use `*` (non-login via password auth).
  - `Debian-exim` and `foo` use `!` (locked accounts).
  - Aging fields are populated uniformly (`min=0`, `max=99999`, `warn=7`).
- **Dependencies**:
  - Must correspond one-to-one with `/etc/passwd` usernames.
- **Integration role**:
  - Primarily environmental completeness for user/group database test fixtures; not the direct target of `grpunconv`, but needed for realistic NSS/auth state.
- **Risks**:
  - Legacy hash format for root is acceptable in fixture context but weak in production.
  - Any username drift vs `/etc/passwd` can break account-tool assumptions in broader test flows.
- **Study notes**:
  - Treat this as control data ensuring account-layer consistency while focusing analysis on group/gshadow conversion behavior.


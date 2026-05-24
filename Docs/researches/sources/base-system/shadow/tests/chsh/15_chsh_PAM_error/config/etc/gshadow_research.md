# Research: sources/base-system/shadow/tests/chsh/15_chsh_PAM_error/config/etc/gshadow

Source group: `group-004825-12c152e08bc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Static `/etc/group` fixture for the `chsh/15_chsh_PAM_error` test environment; provides deterministic GID/name resolution.
- **Important symbols/config:** Standard system groups plus custom `myuser:x:424242:`. No explicit member lists are populated.
- **Dependencies:** Parsed through NSS/group lookup (`getgrnam`, `getgrgid`) by shadow-utils and PAM-aware tools.
- **Integration role:** Aligns with `/etc/passwd` primary GID `424242` for `myuser1..myuser7`, preventing group-resolution noise while testing PAM error behavior.
- **Risks:** Minimal custom-group complexity; no supplemental memberships means group-membership edge cases are not exercised. Any GID drift versus `/etc/passwd` would break fixture consistency.
- **Study notes:** Verify one-to-one name continuity with `/etc/gshadow`, especially `myuser` and other non-default entries.

### `config/etc/gshadow`
- **Purpose:** Shadowed group database companion to `/etc/group` in the same test fixture.
- **Important symbols/config:** Most entries use `*` (locked/no usable group password); `crontab`, `Debian-exim`, and `myuser` use `x`; admin/member fields are empty across entries.
- **Dependencies:** Used by group-shadow aware tooling (`gshadow` parsers in shadow-utils). Must stay synchronized with `/etc/group` entry names.
- **Integration role:** Supplies complete group metadata so tests run in a realistic account database layout, even if group passwords are not central to this case.
- **Risks:** `x` in password field is unusual in `gshadow` and may behave differently across implementations; empty admin/member fields avoid testing delegated group admin paths.
- **Study notes:** Confirm entry count/order/name parity with `/etc/group`; mismatches can cause parser/tool failures unrelated to PAM.

### `config/etc/passwd`
- **Purpose:** User account fixture for the PAM-error `chsh` scenario.
- **Important symbols/config:** Custom users `myuser1..myuser7` with UIDs `424242..424248`, shared primary GID `424242`, shell `/bin/bash`, home `/home`; service/system users mostly `/bin/sh` or non-login shells.
- **Dependencies:** Core identity source for libc/NSS (`getpwnam`, `getpwuid`), consumed by `chsh` and PAM modules during account lookup.
- **Integration role:** Provides multiple near-identical test principals likely paired with varied `/etc/shadow` aging states, enabling auth/account-policy matrix testing without changing base identity fields.
- **Risks:** Shared home path `/home` is synthetic and may hide per-user home ownership/path issues; shell diversity for custom users is not covered.
- **Study notes:** Ensure all passwd usernames have corresponding `/etc/shadow` entries and that GID `424242` exists in `/etc/group`.

### `config/etc/shadow`
- **Purpose:** Authentication and password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config:**  
  - Root/custom users use `$1$...` hashes (MD5-crypt style).  
  - Many system users are locked with `*`; `Debian-exim` uses `!`.  
  - `myuser2` differs in aging (`min=1`, `max=99996`, `warn=5`).  
  - `myuser3`/`myuser4` set explicit account-expire field (`0`/`1`).  
  - `myuser5`/`myuser6`/`myuser7` vary inactive-days field (`0`/`1`).
- **Dependencies:** Interpreted by shadow-utils/PAM account management (`getspnam`, PAM `account` checks), not just password verification.
- **Integration role:** Encodes edge-case aging/expiry combinations that can trigger account-management decisions, useful when validating `chsh` behavior under PAM error/denial paths.
- **Risks:** Expire/inactive edge values (`0`, `1`) are implementation-sensitive and can behave differently across PAM/policy stacks; MD5 hashes are legacy-grade and purely fixture-oriented.
- **Study notes:** This file appears to carry the main policy-variation matrix; cross-map each `myuserN` row to expected PAM account outcomes before interpreting `chsh` test results.


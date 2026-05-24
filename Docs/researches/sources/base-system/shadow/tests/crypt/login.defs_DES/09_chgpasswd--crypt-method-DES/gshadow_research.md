# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/09_chgpasswd--crypt-method-DES/gshadow

Source group: `group-005137-8f7e62e1e832`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` (`.../09_chgpasswd--crypt-method-DES/group`)
- **Purpose**: Test fixture for `/etc/group` input state in a `shadow` crypt-method test scenario.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:members`.
  - Mostly `x` in password field (delegated group password handling).
  - Contains broad Debian-like system groups plus `users`, `nogroup`, `crontab`, `Debian-exim`.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - GIDs should align with primary GIDs referenced in `passwd`.
- **Integration role**:
  - Provides baseline group database used by `chgpasswd` test harness under `login.defs_DES`.
- **Risks**:
  - Fixture drift if group names exist here but not in `gshadow` (or vice versa).
  - Unexpected members field changes can alter test behavior.
- **Study notes**:
  - Verify whether the test expects any group password/member changes, or only user password hashing behavior.

### `gshadow` (`.../09_chgpasswd--crypt-method-DES/gshadow`)
- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) for the same scenario.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (locked/no group password).
  - `crontab` and `Debian-exim` use `x`.
  - `nogroup:@PASS_DES test@::` stands out as a tokenized/special value likely used by test substitution.
- **Dependencies**:
  - Must mirror group names from `group`.
  - Test harness likely interprets placeholder token(s) such as `@PASS_DES ...@`.
- **Integration role**:
  - Enables testing of how password/group update tools interact with secure group entries while crypt method config is DES.
- **Risks**:
  - Placeholder syntax can be brittle; accidental escaping/editing may break harness parsing.
  - Inconsistent `x/*` semantics may cause false positives if parser behavior changes.
- **Study notes**:
  - Confirm whether `@PASS_DES test@` is expected pre-substitution literal or generated content marker.

### `passwd` (`.../09_chgpasswd--crypt-method-DES/passwd`)
- **Purpose**: `/etc/passwd` fixture describing account metadata for the test.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - Password field is `x` for shadow-backed auth.
  - Includes system/service accounts; `Debian-exim` has `/bin/false`.
- **Dependencies**:
  - Usernames must match `shadow`.
  - UID/GID relationships should correspond to groups in `group`.
- **Integration role**:
  - Supplies non-secret account layer while `shadow` holds hashes/aging fields; consumed by `chgpasswd` test run.
- **Risks**:
  - Missing users present in `shadow` or GID mismatches can invalidate test assumptions.
  - Shell/home changes can affect side effects in broader integration tests.
- **Study notes**:
  - Compare target accounts modified by test vectors against this file to ensure account existence and expected primary groups.

### `shadow` (`.../09_chgpasswd--crypt-method-DES/shadow`)
- **Purpose**: Secure password/aging fixture (`/etc/shadow`) used to validate hashing behavior under DES configuration.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` uses `$1$...` (MD5-crypt) initially.
  - Many accounts are `*` (locked), `Debian-exim` is `!` (disabled login).
  - Aging defaults mostly `0:99999:7`.
- **Dependencies**:
  - Must align with `passwd` users.
  - `chgpasswd` + `login.defs` crypt settings determine how updated hashes should be written.
- **Integration role**:
  - Primary verification surface for this test: whether password updates are re-hashed with DES as configured.
- **Risks**:
  - Starting with MD5 hash for `root` can confuse analysis unless test intent is “method migration on update only.”
  - Misreading `*` vs `!` semantics can lead to incorrect expected outcomes.
- **Study notes**:
  - Focus on post-test hash prefix/length for changed accounts (DES hashes do not use `$id$` prefixes like `$1$`).


# Research: sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/config/etc/gshadow

Source group: `group-005065-44c5abf43e3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/config/etc/group`

- **Purpose**: Group database fixture for a `convtools` negative test (`pwunconv`-related scenario).
- **Important symbols/config**:
  - Standard `name:x:GID:members` pattern for most groups.
  - `users:x:100:foo` references member `foo` even though no `foo` user exists in `passwd`.
  - `foo:$1$foogroupPassword:1000:` stores a real group password hash directly in `/etc/group` (non-shadowed style).
- **Dependencies**:
  - Must be interpreted together with `gshadow` for group password authority.
  - Member references should align with `passwd` users; here they intentionally do not fully align.
- **Integration role**:
  - Creates mixed/edge-state group metadata (shadowed entries + one unhashed/legacy-style password location) to stress conversion/error handling.
- **Risks**:
  - Inconsistency with `gshadow` (`foo` missing there) can trigger parser/check failures.
  - Group password hash in world-readable group file is insecure outside test context.
- **Study notes**:
  - Verify whether test expects failure due to group DB inconsistency being detected during conversion workflow.
  - Check whether tool ignores or validates orphan group members (`foo`).

---

### `sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/config/etc/gshadow`

- **Purpose**: Shadow-group companion fixture for the same conversion test case.
- **Important symbols/config**:
  - Most entries are `*` (disabled group password).
  - `crontab:x::` and `Debian-exim:x::` use `x` in gshadow password field, atypical but syntactically valid test input.
  - No `foo` entry, despite `foo` existing in `/etc/group`.
- **Dependencies**:
  - Must correspond 1:1 with `/etc/group` names in normal systems; here mismatch is deliberate.
- **Integration role**:
  - Provides a partially shadowed group state to exercise robustness of account/group conversion checks.
- **Risks**:
  - Missing `foo` may be treated as database corruption.
  - Semantic ambiguity of `x` in gshadow password field may expose edge-path behavior.
- **Study notes**:
  - Confirm how `convtools` resolves authority when group exists only in `/etc/group`.
  - Trace whether failure classification is “passwd locked” vs broader DB inconsistency.

---

### `sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/config/etc/passwd`

- **Purpose**: Primary account database fixture before `pwunconv`.
- **Important symbols/config**:
  - Password field is uniformly `x` (shadowed passwords expected in `/etc/shadow`).
  - System-account-heavy dataset; no regular login users.
  - `Debian-exim` present with shell `/bin/false` (service account posture).
  - No `foo` user (contrasts with group membership reference).
- **Dependencies**:
  - Password/auth material must come from `/etc/shadow`.
  - UID/GID mappings should align with `/etc/group`.
- **Integration role**:
  - Baseline shadowed passwd file for conversion/unconversion test path.
- **Risks**:
  - Cross-file mismatch (`foo` absent) can impact strict validation stages.
  - If `pwunconv` writes back locked markers, service account lock semantics must be preserved.
- **Study notes**:
  - Check whether test asserts rollback/no-write on failure.
  - Inspect code path handling users with non-interactive shells during unshadowing.

---

### `sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/config/etc/shadow`

- **Purpose**: Shadow password/aging fixture; likely the key trigger for the “passwd_locked” error case.
- **Important symbols/config**:
  - Root has an MD5-style hash (`$1$...`).
  - Most system users are `*` (no usable password).
  - `Debian-exim:!:` is explicitly **locked**.
  - Aging fields are populated (`lastchg`, `min`, `max`, `warn`).
- **Dependencies**:
  - Must align with `/etc/passwd` usernames.
  - `pwunconv` would normally merge this password state back into `/etc/passwd`.
- **Integration role**:
  - Supplies locked-password edge condition in shadow data while passwd remains shadow-placeholder (`x`).
- **Risks**:
  - Locked marker (`!`) handling may differ by implementation; conversion may fail, warn, or preserve lock.
  - Aging metadata can be partially lost in `pwunconv` flows, so test may guard behavior around that.
- **Study notes**:
  - Focus review on exact lock-marker transfer rules during `pwunconv`.
  - Validate whether expected failure is specifically tied to `!` or to combined DB inconsistencies across files.


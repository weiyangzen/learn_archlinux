# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/02_chpasswd--crypt-method-MD5/passwd.new

Source group: `group-005131-fa866483b49b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group`
- **Purpose:** Baseline `/etc/group` fixture for the `chpasswd --crypt-method MD5` test case.
- **Important symbols/configuration:** Standard Debian-style system groups with fixed GIDs; `crontab` and `Debian-exim` use `x` in group-password field while most are `x` as well (normal placeholder behavior).
- **Dependencies:** Must stay consistent with `gshadow` group-name list and with primary GIDs referenced in `passwd`.
- **Integration role:** Provides group database context so test execution focuses on password-hash behavior rather than account/group creation.
- **Risks:** Any group-name/order drift against `gshadow` can cause parser/consistency failures unrelated to crypto logic.
- **Study notes:** No per-user supplementary memberships are defined; this is a minimal, stable fixture.

### `gshadow`
- **Purpose:** Baseline `/etc/gshadow` fixture paired with `group`.
- **Important symbols/configuration:** Most entries are locked (`*`), while `crontab` and `Debian-exim` are marked with `x`; no admins/members listed.
- **Dependencies:** Must mirror `group` one-for-one by group name.
- **Integration role:** Ensures shadow-group data exists and is structurally valid during test runs.
- **Risks:** Mismatch with `group` can fail account-db checks and mask the intended `chpasswd` crypto assertion.
- **Study notes:** Empty admin/member fields indicate this fixture is not testing group membership semantics.

### `passwd`
- **Purpose:** Input `/etc/passwd` fixture before `chpasswd` action.
- **Important symbols/configuration:** Password field is `x` for shadowed accounts; contains system users plus `Debian-exim`; shells include non-login (`/bin/false`) and service shells.
- **Dependencies:** UID/GID values should align with `group`; password material is expected in `shadow`.
- **Integration role:** Confirms `chpasswd` should not alter account identity/profile fields while updating password hashes in `shadow`.
- **Risks:** If test logic accidentally writes `passwd` instead of `shadow`, this fixture helps catch regression.
- **Study notes:** No dedicated normal interactive user entry besides root; scenario is intentionally system-account heavy.

### `passwd.new`
- **Purpose:** Expected post-run `/etc/passwd` state (or staging output), used for comparison.
- **Important symbols/configuration:** Byte-for-byte equivalent to `passwd` in this fixture.
- **Dependencies:** Tied to test harness diff/assert step against produced output.
- **Integration role:** Encodes invariant: `chpasswd --crypt-method MD5` should not modify `/etc/passwd` metadata.
- **Risks:** If template tooling rewrites formatting/order, false negatives can occur even when behavior is correct.
- **Study notes:** Presence of `.new` strongly suggests golden-file comparison workflow.

### `shadow`
- **Purpose:** Core expected `/etc/shadow` content validating hash-method behavior.
- **Important symbols/configuration:**  
  - `root` has MD5 hash prefix `$1$...` (explicit marker for MD5 crypt).  
  - `nobody` uses placeholders `@PASS_MD5 test@` and `@TODAY@` for runtime substitution.  
  - Service accounts remain locked (`*` or `!`), preserving non-login semantics.
- **Dependencies:** Depends on test harness macro expansion (`@...@`) and date injection; relies on `passwd` usernames matching shadow entries.
- **Integration role:** Primary assertion target for this case: despite `login.defs_DES` context, `--crypt-method MD5` should produce MD5-format hashes.
- **Risks:**  
  - MD5/DES are legacy/weak; acceptable only in regression tests.  
  - Unexpanded placeholders will cause false failures.  
  - Date-sensitive field (`@TODAY@`) can break if harness epoch/day logic changes.
- **Study notes:** This file carries the real behavioral signal for the test; other files are mostly structural scaffolding.


# Research: sources/base-system/shadow/tests/cktools/pwck/31_pwck_shadow_entry_passwd_no_x/config/etc/gshadow

Source group: `group-005023-97966b29ceba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for `pwck` test fixture `31_pwck_shadow_entry_passwd_no_x`; provides GID namespace and named groups referenced by users.
- **Important symbols/config:** Standard system groups plus test-local `foo:x:1000:`. `nogroup` uses GID `65534`.
- **Dependencies:** Must align with `passwd` primary GIDs (e.g., `foo` user GID `1000`, `sync`/`nobody` GID `65534`).
- **Integration role:** Context file for account-db consistency checks in the test harness; mainly supports identity mapping rather than the core password-field fault.
- **Risks/edge cases:** Some groups have no matching passwd user (normal), but missing GIDs used by passwd would cause extra noise in checks.
- **Study notes:** Key test-relevant linkage is that `foo` group exists, preventing unrelated “missing group” failures.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion file for `group`; included for full `/etc` fixture completeness.
- **Important symbols/config:** Most entries use `*` (locked/no group password); `crontab`, `Debian-exim`, `foo` use `x`.
- **Dependencies:** Name-level alignment with `group` expected.
- **Integration role:** Secondary context; `pwck` primarily validates passwd/shadow, but this file helps keep fixture realistic for broader cktools runs.
- **Risks/edge cases:** Any name mismatch vs `group` could introduce unrelated group-shadow diagnostics.
- **Study notes:** No member/admin lists set (`::`), so this fixture focuses on password-token semantics, not membership.

### `config/etc/passwd`
- **Purpose:** Primary user database under test.
- **Important symbols/config:** Most users have password field `x` (shadow-indirection). **`foo:pass:1000:1000::/home:/bin/sh` is the intentional anomaly**.
- **Dependencies:** Should correspond to `shadow` user entries; primary GIDs should exist in `group`.
- **Integration role:** Core trigger surface for this case: test name indicates a passwd entry lacking `x` while a shadow entry exists.
- **Risks/edge cases:** `foo` having literal `pass` in passwd can be treated as insecure/legacy direct hash field and inconsistent with shadow usage.
- **Study notes:** Expected `pwck` behavior is likely a warning/error about `foo` passwd password field not being `x` despite presence in `shadow`.

### `config/etc/shadow`
- **Purpose:** Shadow password database paired with `passwd`.
- **Important symbols/config:** Contains entries for all passwd users including `foo`. `foo:!:` and `Debian-exim:!:` are locked; many system accounts use `*`.
- **Dependencies:** Username parity with `passwd` is critical for `pwck` checks.
- **Integration role:** Provides the conflicting condition with passwd: `foo` exists in shadow but passwd uses `pass` instead of `x`.
- **Risks/edge cases:** Mixed lock markers (`*` vs `!`) are valid but semantically different; not the primary test fault.
- **Study notes:** This file confirms the case is not “missing shadow entry”; it is specifically “shadow entry exists + passwd password token incorrect.”


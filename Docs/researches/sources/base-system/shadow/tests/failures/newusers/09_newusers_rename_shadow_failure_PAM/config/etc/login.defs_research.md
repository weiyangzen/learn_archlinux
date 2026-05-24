# Research: sources/base-system/shadow/tests/failures/newusers/09_newusers_rename_shadow_failure_PAM/config/etc/login.defs

Source group: `group-005401-4d31f36fa061`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `newusers` failure scenario (`09_newusers_rename_shadow_failure_PAM`), defining system and local groups before the operation.
- **Important symbols/config:** Standard Debian-like system groups, plus `foo:x:1000:` and service groups like `crontab`/`Debian-exim`.
- **Dependencies:** Must stay aligned with `/etc/gshadow` by group name; GIDs should align with primary GIDs referenced in `/etc/passwd`.
- **Integration role:** Input state for shadow-utils group resolution during `newusers`; participates in consistency checks and write/rollback behavior when account updates fail.
- **Risks:** Cross-file drift can mask or shift failure mode. `foo` group presence may interact with user creation logic and ID allocation edge cases.
- **Study notes:** Compare group-name parity with `gshadow`; verify whether test expects unchanged group DB after shadow rename failure.

### `config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `group` for the same failure test.
- **Important symbols/config:** Mostly `*`-locked group passwords; `crontab` and `Debian-exim` use `x`; includes `foo:*::`.
- **Dependencies:** 1:1 group-name mapping with `/etc/group` is expected by shadow tools.
- **Integration role:** Validates that group-shadow data remains coherent while `newusers` exercises failure/rollback paths centered on shadow file handling.
- **Risks:** Any missing/extra entry versus `group` can create unrelated errors, reducing test isolation.
- **Study notes:** Confirm this file is intentionally stable across the test and not the primary mutation target.

### `config/etc/login.defs`
- **Purpose:** Policy/config fixture consumed by shadow utilities and PAM-adjacent account tools in test execution.
- **Important symbols/config:** `UID_MIN 1000`, `GID_MIN 100`, `PASS_MAX_DAYS 99999`, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, Debian-style `ENV_PATH`/`ENV_SUPATH`.
- **Dependencies:** Read by shadow utilities (`newusers`, `useradd`-family behavior); interacts with PAM stack expectations noted in comments.
- **Integration role:** Stabilizes default account-creation/aging/group policy so the test focuses on rename failure behavior rather than policy variance.
- **Risks:** Policy changes can alter generated account attributes and make failure signatures non-reproducible.
- **Study notes:** For debugging, track which `login.defs` keys `newusers` actually reads in this test path versus PAM-managed behavior.

### `config/etc/passwd`
- **Purpose:** Public account database fixture representing pre-test user state.
- **Important symbols/config:** System users only; `Debian-exim` present; no `foo` user entry; root shell `/bin/bash`; most passwords set to `*` (shadow-managed/locked).
- **Dependencies:** Must align with `/etc/shadow` by username and UID, and with `/etc/group` by primary GID.
- **Integration role:** One half of passwd/shadow coherence used by `newusers`; baseline for detecting whether failure handling preserves original state.
- **Risks:** Notable mismatch: `/etc/shadow` contains `foo`, but `/etc/passwd` does not. If intentional, it stresses robustness; if accidental, it can confound expected failure cause.
- **Study notes:** Check test assertions for this asymmetry and whether it is part of the crafted failure precondition.

### `config/etc/shadow`
- **Purpose:** Secure password-aging fixture and likely focal file for rename-failure injection.
- **Important symbols/config:** Root has an MD5-style hash (`$1$...`); many accounts locked (`*`); `Debian-exim` and `foo` set to `!`; includes `foo` without matching passwd entry.
- **Dependencies:** Username parity with `/etc/passwd` is normally required; aging fields follow `login.defs` defaults.
- **Integration role:** Primary target of shadow-utils update/rename logic; this test likely verifies behavior when shadow rename fails under PAM-related conditions.
- **Risks:** `shadow`/`passwd` mismatch and legacy hash format can trigger side behaviors; failure tests must ensure these are intentional and controlled.
- **Study notes:** Inspect the test driver for injected rename failure mechanism and verify post-failure rollback of `shadow` plus absence of partial writes.


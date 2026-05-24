# Research: sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/config/etc/gshadow

Source group: `group-008193-252985f2198b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/config/etc/group`

- **Purpose**: Group database fixture for the `usermod` test case `45_usermod-u_change_mailbox_owner`.
- **Important symbols/config**:
  - Standard system groups (`root`, `mail`, `sudo`, etc.) with expected low GIDs.
  - `foo:x:1000:` defines primary group for test user `foo`.
  - `mail:x:8:` is relevant to mailbox conventions (`/var/mail` ownership/group behavior in many systems).
- **Dependencies**:
  - Must align with `passwd` GID assignments (`foo` has GID `1000` there).
  - `gshadow` should contain matching group names.
- **Integration role**:
  - Provides stable group resolution context when `usermod -u` changes UID and test checks ownership side effects (especially mailbox file ownership).
- **Risks**:
  - Any mismatch with `passwd`/`gshadow` can make failures ambiguous (identity vs mailbox-owner logic).
  - Environment-specific mailbox policy may differ even with this fixture.
- **Study notes**:
  - Track `foo`’s UID/GID transitions and whether test expects only UID owner change or also group behavior.

---

### `sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/config/etc/gshadow`

- **Purpose**: Secure group metadata counterpart to `group` fixture.
- **Important symbols/config**:
  - Same group set as `group`; mostly locked (`*`) passwords.
  - `crontab` and `Debian-exim` use `x` marker entries; still structurally valid for fixture realism.
  - `foo:*::` confirms presence of test user’s primary group in secure group DB.
- **Dependencies**:
  - Name parity with `/etc/group` is required for coherent group tooling behavior.
- **Integration role**:
  - Ensures `usermod` and related library calls see a consistent NSS-style group environment, not just plain `/etc/group`.
- **Risks**:
  - Divergence from `/etc/group` could trigger parser/lookup failures unrelated to UID-change/mailbox logic.
- **Study notes**:
  - For this test theme, `gshadow` is mostly background consistency; no explicit admin/member lists are under test.

---

### `sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/config/etc/passwd`

- **Purpose**: Primary account fixture defining users, UIDs/GIDs, homes, shells.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the target test account.
  - `mail:x:8:8:mail:/var/mail:/bin/sh` and other service users provide realistic baseline.
  - Many system accounts mirror Debian-like defaults, reducing accidental edge-case behavior.
- **Dependencies**:
  - UID/GID links to `group` (`foo`↔GID 1000).
  - Password field delegation to `shadow` (`x` marker).
- **Integration role**:
  - Core input for `usermod -u`; test likely verifies that changing `foo` UID also updates mailbox owner state.
- **Risks**:
  - `foo` shell is `/bin/false`; if helper scripts assume interactive shell, setup may fail.
  - If mailbox path assumptions differ (e.g., `/var/spool/mail` vs `/var/mail`), test portability can suffer.
- **Study notes**:
  - Focus on pre/post UID mapping for `foo` and any ownership checks tied to username-to-mailbox path resolution.

---

### `sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture matching `passwd` users.
- **Important symbols/config**:
  - `foo:!:` and `Debian-exim:!:` are locked accounts.
  - Most system users use `*` (non-login/disabled password semantics).
  - Includes realistic aging fields (`12977`, `0`, `99999`, `7`) for parser completeness.
- **Dependencies**:
  - Must match usernames in `passwd` exactly.
- **Integration role**:
  - Supports complete account DB behavior so `usermod` runs in a realistic shadow-enabled context.
  - Not the direct mailbox-owner target, but essential for end-to-end account modification flow.
- **Risks**:
  - Username mismatch with `passwd` would break account operations before mailbox ownership checks.
- **Study notes**:
  - In this test family, `shadow` content is mainly structural; UID-change behavior is driven by `passwd` + filesystem ownership effects.


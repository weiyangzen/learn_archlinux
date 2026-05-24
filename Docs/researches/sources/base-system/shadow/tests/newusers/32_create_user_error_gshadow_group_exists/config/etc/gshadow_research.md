# Research: sources/base-system/shadow/tests/newusers/32_create_user_error_gshadow_group_exists/config/etc/gshadow

Source group: `group-006715-66f4971d7175`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` database for this `newusers` negative test fixture.
- **Important symbols/configuration:** Standard system groups with fixed GIDs; includes `crontab` (101) and `Debian-exim` (102). Notably **does not include `bar`**.
- **Dependencies:** Must stay aligned with `/etc/gshadow` group-name set in normal cases; consumed with `/etc/passwd` for primary GID resolution.
- **Integration role:** Provides the “group file side” of account/group state before test execution.
- **Risks:** Cross-file mismatch is intentional here; accidental extra edits to GIDs or system groups could change failure mode and make test less specific.
- **Study notes:** This file establishes that `bar` is absent in `group`, which is key when contrasted with `gshadow`.

### `config/etc/gshadow`
- **Purpose:** Baseline `/etc/gshadow` for secure group metadata in the same fixture.
- **Important symbols/configuration:** Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`; includes **`bar:*::`**.
- **Dependencies:** Should normally mirror `/etc/group` names one-to-one.
- **Integration role:** Creates the target inconsistency: `bar` exists in `gshadow` but not in `group`, supporting the test scenario implied by `32_create_user_error_gshadow_group_exists`.
- **Risks:** If `bar` is added to `/etc/group`, this negative-path test likely stops exercising the intended error; if removed here, same issue.
- **Study notes:** `bar` is the standout trigger artifact; this is the primary anomaly file.

### `config/etc/passwd`
- **Purpose:** Baseline `/etc/passwd` user account database for the fixture.
- **Important symbols/configuration:** System users only; classic `name:x:uid:gid:gecos:home:shell` format; includes `Debian-exim` with `/bin/false`.
- **Dependencies:** GIDs reference `/etc/group`; usernames must align with `/etc/shadow`.
- **Integration role:** Supplies a stable pre-test user set so `newusers` behavior is isolated to creation/error logic under the crafted group/gshadow state.
- **Risks:** UID/GID drift or added users can introduce unrelated failures (collisions, policy changes).
- **Study notes:** No obvious anomaly here; this appears intentionally conventional.

### `config/etc/shadow`
- **Purpose:** Baseline `/etc/shadow` password-aging/authentication metadata for users in `passwd`.
- **Important symbols/configuration:** `*` for disabled logins on system accounts, `!` for locked `Debian-exim`, aging fields populated (`lastchg:min:max:warn` style).
- **Dependencies:** One-to-one username mapping with `/etc/passwd`.
- **Integration role:** Completes account database consistency so test focus remains on group/gshadow inconsistency, not user-shadow integrity.
- **Risks:** Missing or extra shadow entries could cause `newusers` failures unrelated to the intended gshadow-group conflict.
- **Study notes:** This file is a control baseline; unlike group data, it appears internally consistent with `passwd`.


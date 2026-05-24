# Research: sources/base-system/shadow/tests/failures/usermod/13_usermod_-v_open_subuid_failure/config/etc/login.defs

Source group: `group-005633-c9e5253294de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for this `usermod` failure fixture.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:` and `users:x:100:`; `nogroup` at GID `65534`.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Lets `usermod` resolve account/group relationships while testing `-v` behavior; confirms group-side state is otherwise normal.
- **Risks:** Any UID/GID mismatch with `passwd` can create unrelated failures and hide the intended `subuid` open-error path.
- **Study notes:** `foo` has its own private group (`1000`), matching common useradd defaults.

### `config/etc/gshadow`
- **Purpose:** Shadowed group metadata companion to `group`.
- **Important symbols/config:** Entries mirror `group`; most passwords disabled (`*`), some set to `x` (e.g., `foo`, `crontab`, `Debian-exim`).
- **Dependencies:** Name-for-name alignment with `group` is required by shadow tools.
- **Integration role:** Ensures group-auth backend is present so `usermod` failure signal is isolated to subordinate-ID handling.
- **Risks:** Divergence from `group` can trigger parser/consistency errors before reaching the target failure.
- **Study notes:** No listed admins/members in gshadow fields, keeping fixture minimal.

### `config/etc/login.defs`
- **Purpose:** Global shadow/login policy config used by account-management tools.
- **Important symbols/config:** `UID_MIN 1000`, `GID_MIN 100`, password aging defaults, `USERGROUPS_ENAB yes`, standard `ENV_PATH`/`ENV_SUPATH`.
- **Dependencies:** Consumed by `useradd/usermod/userdel` for defaults and constraints.
- **Integration role:** Provides realistic policy context while not explicitly defining subordinate-ID allocation knobs here.
- **Risks:** Policy changes (especially UID/GID bounds or user-group behavior) could alter fixture assumptions.
- **Study notes:** No explicit `SUB_UID_*`/`SUB_GID_*` keys in this file snapshot; subordinate-ID behavior is likely driven directly by `/etc/subuid` and `/etc/subgid` plus command flags.

### `config/etc/passwd`
- **Purpose:** Primary account database for the fixture.
- **Important symbols/config:** Target account `foo:x:1000:1000::/home/foo:/bin/false`; mostly service/system accounts; `nobody` at `65534`.
- **Dependencies:** Must align with `shadow` (same usernames) and `group` (primary GIDs).
- **Integration role:** Supplies the user record that `usermod -v` would modify/inspect during subordinate UID operations.
- **Risks:** If `foo` is missing or IDs differ from group/shadow, test may fail for the wrong reason.
- **Study notes:** `foo` uses non-login shell (`/bin/false`), indicating this fixture is account-management focused, not interactive-login focused.

### `config/etc/shadow`
- **Purpose:** Password-aging/authentication metadata for users in `passwd`.
- **Important symbols/config:** Locked service users (`*`/`!`); `foo:!` locked; long max-age defaults; root has legacy hash entry.
- **Dependencies:** Username alignment with `passwd` is mandatory.
- **Integration role:** Keeps authentication layer coherent so `usermod` path reaches subordinate-ID file handling.
- **Risks:** Inconsistent user sets with `passwd` can trigger validation errors unrelated to `subuid` open failure.
- **Study notes:** Presence of real-looking root hash is test-fixture legacy data; functionally the key point is structural validity.

### `config/etc/subgid`
- **Purpose:** Subordinate GID mapping database fixture input.
- **Important symbols/config:** Empty file content.
- **Dependencies:** Read/written by shadow tools when subordinate ranges are managed.
- **Integration role:** Minimal baseline for subordinate-ID logic; in this scenario, failure focus is on subuid open path, but subgid remains part of expected environment.
- **Risks:** Empty-but-present file behaves differently from missing/unreadable file; harness behavior outside this snapshot likely determines the actual failure trigger.
- **Study notes:** Keep distinction clear during debugging: file existence/permissions matter as much as content for “open failure” tests.

### `config/etc/subuid`
- **Purpose:** Subordinate UID mapping database targeted by `usermod -v`.
- **Important symbols/config:** Empty file content.
- **Dependencies:** Core dependency for `usermod` subordinate UID operations (`-v` flow).
- **Integration role:** Central artifact for this case name (`open_subuid_failure`); fixture prepares path/state for open/read/write error-path testing.
- **Risks:** With empty content alone, open may still succeed; the failure condition is likely injected via file state/permissions/runtime setup not visible here.
- **Study notes:** When tracing this test, inspect harness setup for chmod/chown/removal or namespace/chroot path differences that force `open()` failure.


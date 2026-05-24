# Research: sources/base-system/shadow/tests/failures/usermod/10_usermod_-p_time_0/config/etc/gshadow

Source group: `group-005621-130a72af01a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for a `usermod` failure test fixture (`10_usermod_-p_time_0`), providing expected group membership context before command execution.
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; notable test user entries include `foo:x:1000:` and membership of `foo` in `adm`, `lp`, `fax`, `floppy`, `users`.
- **Dependencies:** Must stay consistent with `gshadow` for group members/admins and with `passwd` for primary GIDs (e.g., `foo` uses GID `1000`).
- **Integration role:** One of the four authoritative identity files that `usermod` updates transactionally.
- **Risks:** Deliberate member mismatches vs `gshadow` can expose sync/update bugs; malformed merge logic could drop or duplicate memberships.
- **Study notes:** Track whether `usermod -p` touches group files unexpectedly; verify post-run group↔gshadow reconciliation behavior.

### `config/etc/gshadow`
- **Purpose:** Secure group metadata fixture (`/etc/gshadow`) paired with `group` to test consistency handling during `usermod` failure paths.
- **Important symbols/config:** Format `group:passwd:admins:members`; mostly `*` locked group passwords; some explicit admin/member content (`fax`, `cdrom`, `adm`, etc.).
- **Dependencies:** Strongly coupled to `/etc/group`; parser/writer logic in shadow utilities must preserve both files coherently.
- **Integration role:** Validates whether account modifications that should be password-only still preserve group security metadata.
- **Risks:** Visible inconsistencies with `group` (e.g., `tty`, `users`) are likely intentional stress cases; poor tooling may “normalize” unexpectedly and mask failures.
- **Study notes:** Compare pre/post member lists for drift and confirm admin/member fields are not reordered or erased by unrelated updates.

### `config/etc/passwd`
- **Purpose:** Primary account record fixture for the test; defines user identities, UIDs/GIDs, homes, shells.
- **Important symbols/config:** Standard `name:passwd:UID:GID:GECOS:home:shell`; `foo:blahblahblah:1000:1000::/home/foo:/bin/false` is key (non-`x` password field despite presence of shadow).
- **Dependencies:** Must align with `/etc/shadow` for password semantics and with `/etc/group` for primary group existence.
- **Integration role:** `usermod -p` may alter password-related fields; this file reveals whether code path respects shadow-enabled setups.
- **Risks:** Inconsistent password storage model (`foo` has value in passwd while shadow has `!`) can trigger edge-case behavior in migration/sync logic.
- **Study notes:** Confirm whether test expects passwd field preservation, replacement with `x`, or failure due to mixed-state account data.

### `config/etc/shadow`
- **Purpose:** Sensitive password/aging fixture for testing `usermod -p` behavior under failure scenario named with `time_0`.
- **Important symbols/config:** Format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has MD5-style hash, most system users `*`, `Debian-exim`/`foo` locked with `!`; `lastchg` values around `12977`.
- **Dependencies:** Tied to `passwd` account set; aging fields depend on time calculations in `usermod`.
- **Integration role:** Primary target for password update logic; likely central to this test’s regression trigger.
- **Risks:** If time handling reaches zero/epoch edge, `lastchg` computation may underflow, reject update, or write invalid aging data.
- **Study notes:** Focus on expected `lastchg` outcome when clock/time source is forced to `0`; verify lock markers (`!`, `*`) and hash replacement semantics after attempted `-p` update.


# Research: sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/login.defs

Source group: `group-005508-aeb1abddf4c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the failure test environment.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `sudo`, etc.), plus `crontab` (GID 101) and `Debian-exim` (GID 102). No regular custom groups.
- **Dependencies:** Must stay consistent with `/etc/gshadow` entries and primary GIDs referenced by `/etc/passwd`.
- **Integration role:** Lets `useradd` resolve group state during test setup while isolating the failure to subid handling.
- **Risks:** Any mismatch with `gshadow` or missing GIDs referenced in `passwd` can cause unrelated failures that mask the intended subuid/subgid failure path.
- **Study notes:** This is a Debian-like minimal system-group snapshot, useful as stable input for deterministic account-management tests.

### `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/gshadow`
- **Purpose:** Secure group database companion to `/etc/group`.
- **Important symbols/config:** Mostly `*` locked group-password fields; `crontab` and `Debian-exim` use `x`. No listed admins or members.
- **Dependencies:** Mirrors `/etc/group` group names; consumed by shadow utilities when group password/admin metadata is needed.
- **Integration role:** Ensures group-security files are present/parseable so test focus remains on subordinate ID file open behavior.
- **Risks:** Divergence from `/etc/group` can trigger validation errors before reaching target failure logic.
- **Study notes:** Empty member/admin columns indicate membership is expected to come from other account state, not explicit gshadow lists.

### `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/login.defs`
- **Purpose:** Global policy fixture for shadow tools (`useradd`, `userdel`, `login`, etc.).
- **Important symbols/config:** `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`, `USERGROUPS_ENAB yes`, default paths, password aging defaults, logging toggles.
- **Dependencies:** Parsed by `useradd`; interacts with passwd/group databases and subordinate ID logic.
- **Integration role:** Provides deterministic account-creation policy so the failure test can target subuid/subgid file-opening behavior rather than policy ambiguity.
- **Risks:** No explicit `SUB_UID_*`/`SUB_GID_*` keys in this file; behavior depends on tool defaults/compile-time settings, which can vary across versions.
- **Study notes:** This appears to be a Debian-style template with many comments and PAM-obsoleted options retained for compatibility context.

### `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/passwd`
- **Purpose:** Baseline account database fixture.
- **Important symbols/config:** Only system/service accounts plus `nobody`; no normal user (UID >= 1000) entries yet.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; password state delegated to `/etc/shadow`.
- **Integration role:** Starting point for `useradd` mutation in test; clean baseline helps isolate failing write/open path for subordinate IDs.
- **Risks:** If new test users are added without synchronized shadow/group updates, failures can become non-specific.
- **Study notes:** Service shells mostly `/bin/sh`, with `Debian-exim` using `/bin/false`, matching typical non-login service account posture.

### `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/shadow`
- **Purpose:** Secure password-aging/state fixture corresponding to `/etc/passwd`.
- **Important symbols/config:** `root` has an old MD5-style hash (`$1$...`), most system users locked with `*`, `Debian-exim` locked with `!`; standard aging values.
- **Dependencies:** One-to-one account alignment with `/etc/passwd`.
- **Integration role:** Ensures authentication metadata exists so `useradd` execution reaches subordinate ID handling in a realistic environment.
- **Risks:** Weak legacy hash format is fine for fixtures but unsuitable for production; mismatched account rows would cause unrelated failures.
- **Study notes:** Lock markers (`*`/`!`) indicate non-interactive accounts, reducing side effects during tests.

### `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/subgid`
- **Purpose:** Subordinate GID allocation file fixture.
- **Important symbols/config:** File is present but empty.
- **Dependencies:** Used by `useradd` when subordinate ID allocation is enabled/attempted.
- **Integration role:** Empty state gives deterministic “no pre-existing ranges” baseline for failure-path testing.
- **Risks:** Whether empty means “allocate from defaults” vs “skip” can be version/config dependent; failure may rely on external permission/open-error setup not shown here.
- **Study notes:** Presence of an empty file is materially different from missing file; open/parse code paths can differ.

### `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/subuid`
- **Purpose:** Subordinate UID allocation file fixture.
- **Important symbols/config:** File is present but empty.
- **Dependencies:** Critical input for `useradd` subordinate UID management.
- **Integration role:** Central to this test case name (`open_subuid_failure`); likely target file for induced open failure in harness/runtime setup.
- **Risks:** If test harness does not enforce the intended open failure (e.g., permission/FD error), empty content alone may not trigger the expected failure.
- **Study notes:** Investigate surrounding test driver/script for chmod/chroot/mount tricks that convert this benign empty file into an `open()` failure scenario.


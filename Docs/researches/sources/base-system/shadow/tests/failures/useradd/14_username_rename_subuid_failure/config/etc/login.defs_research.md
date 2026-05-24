# Research: sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/config/etc/login.defs

Source group: `group-005516-7744cab9d255`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for a failure test (`useradd/14_username_rename_subuid_failure`), simulating a Debian-like `/etc/group`.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with fixed low GIDs; no regular human users/groups.
- **Dependencies:** Must remain consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Input state consumed by shadow tools during user creation/rename logic; provides deterministic group namespace.
- **Risks:** Any mismatch with `gshadow` or `passwd` can cause unrelated failures and mask the intended subuid/subgid rename failure path.
- **Study notes:** Presence of `users:x:100` and many service groups indicates this fixture targets realistic distro defaults, not minimal synthetic data.

### `config/etc/gshadow`
- **Purpose:** Secure group-shadow fixture matching `/etc/group`.
- **Important symbols/config:** Most entries locked with `*`; `crontab` and `Debian-exim` use `x`; no listed admins/members.
- **Dependencies:** Name-level parity with `/etc/group` is critical; field format must stay valid for shadow parsers.
- **Integration role:** Ensures group-password metadata exists so tests run through normal shadow code paths.
- **Risks:** Divergence from `/etc/group` can trigger parser/consistency errors unrelated to username/subid rename behavior.
- **Study notes:** Empty member/admin lists simplify test state and reduce confounding membership effects.

### `config/etc/login.defs`
- **Purpose:** Policy/config fixture for shadow utilities (`useradd`, `userdel`, etc.).
- **Important symbols/config:**  
  `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`, `USERGROUPS_ENAB yes`, `MAIL_DIR /var/mail`, password aging defaults.
- **Dependencies:** Parsed by shadow tools at runtime; interacts with passwd/group allocation logic but not directly with existing account entries.
- **Integration role:** Defines deterministic account-creation policy for the test environment so useradd behavior is reproducible.
- **Risks:** If changed, UID/GID allocation or side behavior may shift and alter test expectations; many options are PAM-obsoleted, so behavior can differ across builds if PAM interaction is involved.
- **Study notes:** No explicit `SUB_UID_*`/`SUB_GID_*` ranges here; subid behavior in this test likely comes from tool defaults and/or explicit test harness setup.

### `config/etc/passwd`
- **Purpose:** Base account database fixture.
- **Important symbols/config:** Only system/service users plus `root`; no regular UID>=1000 users; shells mostly `/bin/sh`, some non-login (`/bin/false`).
- **Dependencies:** UID/GID references must align with `/etc/group`; usernames must align with `/etc/shadow`.
- **Integration role:** Starting state before `useradd`/rename attempts; defines occupied names/UIDs and primary group linkage.
- **Risks:** Inconsistency with `shadow` can cause authentication/account validation failures that hide target failure mode.
- **Study notes:** Lack of existing normal users keeps focus on creation/rename and subordinate-ID file handling.

### `config/etc/shadow`
- **Purpose:** Password aging/authentication shadow fixture corresponding to `/etc/passwd`.
- **Important symbols/config:** `root` has hash; most system users locked (`*`); `Debian-exim` locked with `!`; standard aging tuple (`0:99999:7`).
- **Dependencies:** Username parity with `/etc/passwd` required.
- **Integration role:** Completes realistic account metadata so user management tools run under normal shadow-aware assumptions.
- **Risks:** Username drift vs `/etc/passwd` would create non-target breakage; hash/lock markers can affect code paths if login/auth checks are indirectly invoked.
- **Study notes:** This fixture is focused on structural validity, not credential semantics.

### `config/etc/subgid`
- **Purpose:** Subordinate GID allocation file fixture.
- **Important symbols/config:** Empty file.
- **Dependencies:** Used by shadow subid handling (`newgidmap`/`useradd` rename/update paths depending on build/options).
- **Integration role:** Critical to this failure scenario: empty initial state can exercise rename/update logic when expected mappings are absent or cannot be rewritten.
- **Risks:** Ambiguity without harness context: empty may mean “no mappings yet” or intentional trigger for failure branch; behavior can vary by shadow version/config.
- **Study notes:** Given test name (`username_rename_subuid_failure`), this file is likely part of a paired subid edge-case setup.

### `config/etc/subuid`
- **Purpose:** Subordinate UID allocation file fixture.
- **Important symbols/config:** Empty file.
- **Dependencies:** Consumed by shadow subid management during user add/rename operations.
- **Integration role:** Primary artifact for the named failure case; empty state likely influences rename/update failure expectations.
- **Risks:** Version-dependent behavior for missing/empty mappings could make test brittle across shadow releases.
- **Study notes:** Correlate with test driver/assertions to confirm whether failure is expected from missing entry, rename atomicity, or write/update error handling.


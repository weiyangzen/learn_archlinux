# Research: sources/base-system/shadow/tests/system/tests/test_chgpasswd.py

Source group: `group-007269-06ef4b2fe04b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/system/tests/test_chage.py`
- **Purpose:** Validates `chage` handling of last-change date (`-d`) and account expiry (`-E`) for valid, invalid, and “empty” values.
- **Important symbols/config:** `days_since_epoch()`, `ProcessError`, `KnownTopology.Shadow`, parametrized date matrices including epoch-day integers and `YYYY-MM-DD`.
- **Dependencies:** `pytest`, `pytest_mh.conn.ProcessError`, `framework.roles.shadow.Shadow`, `shadow.tools.getent.shadow`.
- **Integration role:** Confirms wrapper `shadow.chage(...)` correctly mutates shadow fields (`last_changed`, `expiration_date`) and preserves state on command failure.
- **Risks:** Tests assume specific parsing semantics for `-1` and `''` as “clear field”; behavior may vary across shadow versions. Invalid tokens like `today`/`tomorrow` may become accepted in future implementations.
- **Study notes:** Compare with `useradd/usermod` expiry tests for consistency; verify `shadow.chage` quoting behavior around `''`.

## `sources/base-system/shadow/tests/system/tests/test_chgpasswd.py`
- **Purpose:** Verifies group password updates via `chgpasswd` from stdin-like payload and file input.
- **Important symbols/config:** `shadow_password_pattern()` regex validation; `@pytest.mark.builtwith(shadow="gshadow")`.
- **Dependencies:** `re`, `pytest`, `Shadow`, `getent.gshadow`, `shadow.fs.write`.
- **Integration role:** Ensures batch group password updates integrate with gshadow backend and produce hashed shadow-style password values.
- **Risks:** Uses fixed temp path in `/tmp`; potential collision in parallel runs. Regex checks format, not exact hash algorithm/policy.
- **Study notes:** Inspect `shadow.chgpasswd` to confirm input-mode switching (`passwords_data` vs `file`) and newline handling.

## `sources/base-system/shadow/tests/system/tests/test_chpasswd.py`
- **Purpose:** Tests batch user password updates with `chpasswd` via inline data and file.
- **Important symbols/config:** `days_since_epoch()`, `shadow_password_pattern()`, checks for default aging fields (`min=0`, `max=99999`, `warn=7`).
- **Dependencies:** `re`, `pytest`, Shadow role, `getent.shadow`.
- **Integration role:** Validates password update path also refreshes expected shadow aging metadata.
- **Risks:** Asserts exact defaults that may differ by distro/policy config; could be brittle outside controlled topology.
- **Study notes:** Cross-check with `passwd`/`usermod -p` tests to map differences in how `last_changed` and policy fields are touched.

## `sources/base-system/shadow/tests/system/tests/test_gpasswd.py`
- **Purpose:** Covers `gpasswd` member/admin mutations under root and delegated non-root admin workflows.
- **Important symbols/config:** `shadow.host.features["gshadow"]` conditional checks; `run_as="tadmin"` path.
- **Dependencies:** `pytest`, `Shadow`, `getent.group`, `getent.gshadow`.
- **Integration role:** Verifies group membership/admin updates propagate correctly to both `/etc/group` and `/etc/gshadow` when available.
- **Risks:** Authorization behavior for non-root admin can vary by distro build/options; conditional gshadow checks may hide regressions on non-gshadow builds.
- **Study notes:** Review `shadow.gpasswd` run-as implementation (privilege context switch + command invocation reliability).

## `sources/base-system/shadow/tests/system/tests/test_groupadd.py`
- **Purpose:** Tests basic group creation and `-U ''` edge case for empty membership at creation.
- **Important symbols/config:** Hardcoded expected initial GID `1001`; gshadow password expected `"!"`.
- **Dependencies:** `pytest`, Shadow role, group/gshadow getent readers.
- **Integration role:** Sanity coverage for group creation baseline and newer `-U` semantics.
- **Risks:** Fixed GID assumption can break if fixture state changes or ID allocation differs. Empty-string quoting behavior may be shell-sensitive.
- **Study notes:** Confirm test environment resets ID namespace per test.

## `sources/base-system/shadow/tests/system/tests/test_groupdel.py`
- **Purpose:** Verifies `groupdel` removes both group and gshadow entries.
- **Important symbols/config:** No feature-gate around gshadow lookup; expects `None`.
- **Dependencies:** `pytest`, Shadow role, `getent.group/gshadow`.
- **Integration role:** Minimal deletion regression guard for group lifecycle.
- **Risks:** On systems without gshadow support, behavior of `getent.gshadow` abstraction must consistently return `None`.
- **Study notes:** Compare with other tests that explicitly gate by `host.features["gshadow"]`.

## `sources/base-system/shadow/tests/system/tests/test_groupmod.py`
- **Purpose:** Validates `groupmod` GID change and membership replacement with `-U` (empty and explicit lists).
- **Important symbols/config:** Member-count assertions before/after update; checks both group and gshadow member lists.
- **Dependencies:** `pytest`, Shadow role, group/gshadow getent.
- **Integration role:** Exercises mutation semantics where `-U` acts as full replacement, not additive change.
- **Risks:** Relies on deterministic user/group IDs and strict list outcomes; may be sensitive to preexisting memberships.
- **Study notes:** Useful reference for expected `-U` behavior differences between `groupadd` (initial set) and `groupmod` (replace set).

## `sources/base-system/shadow/tests/system/tests/test_newgrp.py`
- **Purpose:** Tests switching effective group via `newgrp` for a user already added to the group.
- **Important symbols/config:** `cmd, gid = shadow.newgrp(...)`; asserts `cmd.rc == 0` and expected gid `1002`.
- **Dependencies:** `pytest`, Shadow role, `usermod -a -G`, `newgrp`.
- **Integration role:** Covers command wrapper that returns process result plus parsed resulting GID.
- **Risks:** Hardcoded target GID depends on creation order and clean environment; can be flaky if IDs drift.
- **Study notes:** Inspect `shadow.newgrp` parsing logic for how it captures post-command gid.

## `sources/base-system/shadow/tests/system/tests/test_newusers.py`
- **Purpose:** End-to-end bulk user provisioning via `newusers` from stdin payload and file.
- **Important symbols/config:** Verifies passwd/shadow/group/gshadow entries plus home directory existence for each user.
- **Dependencies:** `pytest`, `days_since_epoch`, Shadow role, filesystem helper `shadow.fs.write/exists`.
- **Integration role:** Broadest provisioning integration check across multiple account databases and filesystem side effects.
- **Risks:** Repeats many strict defaults (aging fields, gshadow password `"*"`, UID/GID values), making it sensitive to distro policy differences.
- **Study notes:** Strong candidate for shared assertion helper to reduce duplication and improve maintainability.

## `sources/base-system/shadow/tests/system/tests/test_passwd.py`
- **Purpose:** Tests `passwd` command modes: root `--stdin`, root interactive, and lock (`-l`).
- **Important symbols/config:** Password hash pattern checks; `last_changed` and default aging assertions; lock expects leading `"!"`.
- **Dependencies:** `re`, `pytest`, `days_since_epoch`, `shadow_password_pattern`, Shadow role.
- **Integration role:** Confirms password-management wrapper supports multiple input modes and lock semantics.
- **Risks:** `--stdin` support is distro-dependent; test assumes availability in target topology.
- **Study notes:** Missing unlock test here (covered in `usermod`); cross-file behavior alignment should be reviewed.

## `sources/base-system/shadow/tests/system/tests/test_useradd.py`
- **Purpose:** Comprehensive `useradd` suite: baseline create, recreate after delete, expiry handling, UID/GID edge cases, primary/supplementary groups, `CREATE_HOME` override.
- **Important symbols/config:** `ProcessError` RC assertions (`3`, `4`, `6`), distro shell conditional (`/bin/sh` on Debian else `/bin/bash`), `shadow.login_defs["CREATE_HOME"]="no"`.
- **Dependencies:** `pytest`, `ProcessError`, `days_since_epoch`, Shadow role, getent/id/fs helpers.
- **Integration role:** Core behavior contract for account creation across many flags and failure modes; effectively defines expected wrapper behavior surface.
- **Risks:** Large file with many hardcoded IDs/dates and exact stderr strings; can be brittle across localized messages or upstream changes. Heavy duplication increases maintenance cost.
- **Study notes:** Key reference for command exit-code semantics in this suite; worth extracting reusable fixtures/assert helpers.

## `sources/base-system/shadow/tests/system/tests/test_userdel.py`
- **Purpose:** Verifies `userdel -r` removes account records and home directory.
- **Important symbols/config:** Checks passwd/shadow/group/gshadow/home deletion.
- **Dependencies:** `pytest`, Shadow role.
- **Integration role:** Deprovisioning regression check for account lifecycle.
- **Risks:** Likely typo/coverage bug: looks up `gshadow("tuser1")` after deleting `tuser`; this can pass even if `tuser` gshadow entry remains.
- **Study notes:** High-priority fix candidate: change lookup key to deleted username to avoid false positives.

## `sources/base-system/shadow/tests/system/tests/test_usermod.py`
- **Purpose:** Covers `usermod` rename, expiry date management, rename-with-secondary-group, password hash update (`-p`), and lock/unlock (`-L/-U`).
- **Important symbols/config:** `sha512_crypt.hash(...)`, `ProcessError` for invalid dates, explicit equality check of stored hash.
- **Dependencies:** `pytest`, `passlib.hash.sha512_crypt`, Shadow role, getent helpers.
- **Integration role:** Validates mutable account attributes and credential state transitions post-creation.
- **Risks:** Asserting exact hash equality is valid here because provided hash is literal input; however passlib version/format changes may affect generated prefixes/options.
- **Study notes:** Rename tests intentionally show primary group/home unchanged unless additional options are used; useful behavioral baseline.

## `sources/base-system/shadow/tests/system/tests/test_vipw.py`
- **Purpose:** Tests `vipw`-family editing flows for passwd, shadow, group, and gshadow entries through scripted editor sessions.
- **Important symbols/config:** `editor_script` strings (`Go`, appended line, `:wq` / `:wq!`), flags `-s`, `-g`, `-gs`; gshadow test gated by build marker.
- **Dependencies:** `pytest`, Shadow role, getent readers.
- **Integration role:** Exercises interactive editor-mediated admin paths, including lock/write behavior simulation.
- **Risks:** Highly coupled to editor emulation semantics in wrapper; script commands may be brittle if editor backend changes.
- **Study notes:** Good place to inspect how `shadow.vipw` injects `EDITOR` and replays scripted keystrokes.


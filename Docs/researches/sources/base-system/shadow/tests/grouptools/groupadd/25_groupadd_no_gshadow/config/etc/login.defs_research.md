# Research: sources/base-system/shadow/tests/grouptools/groupadd/25_groupadd_no_gshadow/config/etc/login.defs

Source group: `group-006107-37c79733b12d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `groupadd` tests; defines existing group namespace and GID occupancy.
- **Important symbols/config:**
  - System groups occupy low GIDs (`root:0`, `daemon:1`, etc.).
  - Regular range examples include `users:100`, `crontab:101`, `Debian-exim:102`.
  - `nogroup:65534` present as high sentinel.
- **Dependencies:** Must stay aligned with `/etc/passwd` primary GIDs and (when used) `/etc/gshadow` group names.
- **Integration role:** `groupadd` will scan this file to detect name/GID conflicts and to choose next GID within `login.defs` policy.
- **Risks:** Any drift vs `passwd`/`gshadow` can produce inconsistent account metadata; tests may become flaky if expected GID allocation order changes.
- **Study notes:** Current content leaves `GID_MIN=100` range already partially consumed (100–102), so next auto-created non-system group should start after these.

## `config/etc/gshadow`
- **Purpose:** Shadow-group database fixture (group admin/member/password metadata).
- **Important symbols/config:**
  - Most entries use `*` (locked/unset group password).
  - `crontab` and `Debian-exim` use `x` in password field (distinct from most others).
- **Dependencies:** Should mirror `/etc/group` group name set one-to-one for normal operation.
- **Integration role:** `groupadd`/`gpasswd` typically maintain this alongside `/etc/group`; test name suggests behavior when this file is missing or unavailable.
- **Risks:** Mismatch with `/etc/group` can cause tool errors or partial updates; test intent may rely on deliberate absence despite fixture containing a template copy.
- **Study notes:** For this case, verify harness setup to see whether `gshadow` is deleted/hidden before invoking `groupadd`.

## `config/etc/login.defs`
- **Purpose:** Policy input for shadow tools; especially relevant to automatic UID/GID assignment and account defaults.
- **Important symbols/config:**
  - `GID_MIN 100`, `GID_MAX 60000` directly affect `groupadd` allocation.
  - `UID_MIN 1000`, `UID_MAX 60000` for `useradd` scope.
  - `USERGROUPS_ENAB yes` may affect user/group lifecycle semantics in related tests.
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
- **Dependencies:** Consumed by shadow utilities (`groupadd`, `useradd`, etc.); PAM-related notes indicate some settings are informational/obsolete in modern flows.
- **Integration role:** Defines deterministic boundaries for test expectations around generated IDs.
- **Risks:** If `GID_MIN/GID_MAX` differs from test assumptions, expected created GID can shift; obsolete options can distract from effective settings.
- **Study notes:** In this fixture, low system GIDs exist below `GID_MIN`, so non-system auto-allocation behavior should be judged from `>=100`.

## `config/etc/passwd`
- **Purpose:** User account fixture used to keep UID/GID relationships realistic for group/user tool tests.
- **Important symbols/config:**
  - Standard system principals plus `Debian-exim`.
  - Primary GIDs reference entries in `/etc/group` (e.g., `www-data:33`, `Debian-exim:102`).
  - `nobody` uses `65534`.
- **Dependencies:** Must remain consistent with `/etc/group` and `/etc/shadow` user-name set.
- **Integration role:** Not the direct target of `groupadd`, but validates that existing group IDs are in active use by accounts.
- **Risks:** Broken UID/GID mappings can mask or confound group-management test failures.
- **Study notes:** Good cross-check target when diagnosing whether a newly added group should be “free” or already referenced.

## `config/etc/shadow`
- **Purpose:** Password-aging/authentication shadow database fixture for users in `/etc/passwd`.
- **Important symbols/config:**
  - `root` has a legacy MD5-style hash (`$1$...`).
  - Most system accounts are locked with `*`; `Debian-exim` locked with `!`.
  - Aging fields align with `login.defs` defaults (max `99999`, warn `7`).
- **Dependencies:** Entry names should match `/etc/passwd` exactly.
- **Integration role:** Primarily environmental completeness for shadow suite; `groupadd` itself is group-focused but tests often run in full passwd/group/shadow context.
- **Risks:** Name mismatches vs `passwd` can break tooling assumptions in shared test harnesses.
- **Study notes:** Authentication state is mostly inert for group tests; consistency, not credential validity, is the key property here.


# Research: sources/base-system/shadow/tests/grouptools/groupmod/35_groupmod_set_password_group_without_shadow_pwd_no_gshadow_group/config/etc/login.defs

Source group: `group-006290-21e0fb827819`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary fixture for group database state before `groupmod` runs in this test case.
- **Important symbols/configuration:** Contains `foo:oldpass:1000:` with a password field set directly in `/etc/group` (legacy/non-shadow group password storage). Most other groups use `x`.
- **Dependencies:** Parsed by `groupmod`/`libshadow` group-handling logic alongside `/etc/gshadow`.
- **Integration role:** Core trigger condition for this scenario: target group exists in `/etc/group` with an inline password while corresponding gshadow data is missing.
- **Risks:** If tooling assumes group passwords must live in `/etc/gshadow`, this fixture stresses fallback/compatibility paths; parsers that normalize `x`/`*` semantics differently may behave unexpectedly.
- **Study notes:** The `foo` entry is the key datum; its absence from companion auth files appears intentional for negative/edge-path coverage.

### `config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `/etc/group`.
- **Important symbols/configuration:** Standard entries exist, but **no `foo` group entry** is present. Some groups use `*`, `crontab`/`Debian-exim` use `x`.
- **Dependencies:** Consumed by `groupmod` when group shadowing is enabled/available.
- **Integration role:** Establishes mismatch state (`foo` in group, absent in gshadow) needed for this test variant.
- **Risks:** Behavior can differ across builds/configs depending on whether missing gshadow entries are auto-created, ignored, or treated as errors.
- **Study notes:** This file is the strongest indicator that the test is about password-setting behavior when no shadow-group record exists for the target group.

### `config/etc/login.defs`
- **Purpose:** Baseline login/shadow utility configuration fixture for deterministic test environment behavior.
- **Important symbols/configuration:** Includes standard defaults (e.g., `GID_MIN 100`, `GID_MAX 60000`, password-aging values, logging toggles). Nothing obviously custom to `foo`.
- **Dependencies:** Read by shadow suite tools (`groupmod`, `useradd`, related utilities) for policy defaults.
- **Integration role:** Provides stable global config so test outcomes focus on group/gshadow state rather than host-specific defaults.
- **Risks:** Large, distro-like defaults may hide which keys truly affect this test; future parser/semantic changes in `login.defs` handling can cause incidental failures.
- **Study notes:** Likely mostly environmental scaffolding; the test’s critical logic appears in group/gshadow fixtures, not here.

### `config/etc/passwd`
- **Purpose:** User account database fixture to complete a coherent `/etc` set for tool execution.
- **Important symbols/configuration:** Standard system users only; **no `foo` user**. `Debian-exim` present; shells and home paths are typical Debian-like defaults.
- **Dependencies:** Referenced by account/group tools for UID/GID lookups and sanity checks.
- **Integration role:** Ensures group test runs with realistic passwd context while isolating target to a **group-only** object (`foo` group).
- **Risks:** If test logic accidentally assumes matching user/group names, absence of `foo` user can expose hidden coupling.
- **Study notes:** Confirms fixture intent is group-password mutation independent of user account creation.

### `config/etc/shadow`
- **Purpose:** User shadow password fixture complementing `/etc/passwd`.
- **Important symbols/configuration:** Standard hashed/locked entries; **no `foo` user shadow record**.
- **Dependencies:** Used by shadow utilities for account password metadata; indirectly relevant for shared parsing/runtime setup.
- **Integration role:** Keeps user-auth state consistent while not introducing any `foo` account-side data that could confound group-focused assertions.
- **Risks:** Legacy hash formats and fixed day counters can be brittle if tests ever validate exact values instead of behavior.
- **Study notes:** Serves mostly as environmental completeness; key edge condition remains `foo` in `/etc/group` without `/etc/gshadow` peer entry.


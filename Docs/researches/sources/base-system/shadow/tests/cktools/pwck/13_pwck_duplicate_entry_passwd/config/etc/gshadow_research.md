# Research: sources/base-system/shadow/tests/cktools/pwck/13_pwck_duplicate_entry_passwd/config/etc/gshadow

Source group: `group-004973-3575a4be47c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for the test fixture; provides valid group definitions including `foo:x:1000:` so group-side data is mostly consistent.
- **Important symbols/configuration:** Standard `/etc/group` format `name:passwd:gid:members`. Most entries are system groups; `foo` is a regular group with GID `1000`.
- **Dependencies:** Must align with `gshadow` (same group names expected) and with `passwd` GID references (users’ primary GIDs should exist here).
- **Integration role:** Supports `pwck` consistency checks by removing unrelated group errors, isolating passwd-focused behavior.
- **Risks/edge points:** `passwd` contains `foo` users with GIDs `1000` and `1001`; only `1000` exists in group, so one account also implies a missing primary group condition (`1001`) in addition to duplicate login name.
- **Study notes:** This file appears intentionally “mostly clean” so the core trigger comes from `passwd`, not from broad group corruption.

### `config/etc/gshadow`
- **Purpose:** Companion secure group database for the same fixture.
- **Important symbols/configuration:** `/etc/gshadow` format `name:passwd:admins:members`; nearly all passwords are `*` (locked/no direct group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Should mirror group names from `/etc/group` one-to-one.
- **Integration role:** Ensures group shadow data exists and is coherent enough that `pwck` test focus stays on passwd duplication logic.
- **Risks/edge points:** Mixed `*`/`x` password markers may be policy-relevant in some tools, but not obviously the primary fault here.
- **Study notes:** Presence of `foo:*::` matches `/etc/group`’s `foo`, reducing noise from group-shadow mismatch.

### `config/etc/passwd`
- **Purpose:** Primary fault-injection file for this case: duplicate passwd entry by login name.
- **Important symbols/configuration:** `/etc/passwd` format `login:passwd:uid:gid:gecos:home:shell`. Two entries share login `foo`:
  - `foo:x:1000:1000::/home:/bin/sh`
  - `foo:x:1001:1001::/home:/bin/sh`
- **Dependencies:** Must be cross-checked against `/etc/shadow` (by login name) and `/etc/group` (by GID existence).
- **Integration role:** Drives test `13_pwck_duplicate_entry_passwd`; expected to trigger duplicate-login detection in `pwck`.
- **Risks/edge points:** Duplicate login names create ambiguous account resolution; only one `foo` shadow record exists, so one passwd row is effectively unmatched. GID `1001` also lacks a corresponding group.
- **Study notes:** This is a multi-error fixture: duplicate username is explicit, plus likely secondary consistency errors (shadow/group linkage) depending on checker behavior.

### `config/etc/shadow`
- **Purpose:** Shadow password database paired with passwd entries.
- **Important symbols/configuration:** `/etc/shadow` format `login:hash:lastchg:min:max:warn:inactive:expire:flag`. Contains a single `foo:!:...` (locked account marker `!`).
- **Dependencies:** One shadow row expected per passwd login name; checker correlates by login.
- **Integration role:** Helps expose the duplicate-passwd edge case because two passwd `foo` entries map to one shadow `foo`.
- **Risks/edge points:** One-to-many mapping ambiguity for `foo` can produce “duplicate passwd entry” and/or passwd-shadow mismatch diagnostics.
- **Study notes:** The fixture keeps shadow mostly standard so diagnostic output should center on passwd duplication semantics rather than unusual aging fields.


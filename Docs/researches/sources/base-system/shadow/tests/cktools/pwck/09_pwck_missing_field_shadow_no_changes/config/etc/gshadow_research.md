# Research: sources/base-system/shadow/tests/cktools/pwck/09_pwck_missing_field_shadow_no_changes/config/etc/gshadow

Source group: `group-004963-09784667f47e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Group database fixture for a `pwck`/shadow test case; provides many standard system groups plus `foo`.

**Important symbols/configuration**
- Format is `group_name:passwd_placeholder:gid:members`.
- Uses `x` in password field (delegates real group password data to `gshadow`).
- Includes broad Debian-like system GID set (`root`, `daemon`, `sudo`, `nogroup`, etc.) and `foo:x:1000:`.

**Dependencies**
- Must align with `gshadow` by group name (one-to-one expected for consistency checks).
- GIDs referenced by `passwd` users should exist here (e.g., `foo` user uses GID `1000` matching `foo` group).

**Integration role**
- Acts as the group-side input for consistency validation in the test harness.

**Risks**
- Name/order mismatches versus `gshadow` can trigger unrelated failures.
- Changing `foo` GID/name may break intended cross-file coherence with `passwd`.

**Study notes**
- All member lists are empty, so this fixture isolates structural/account consistency, not membership semantics.

---

### `config/etc/gshadow`
**Purpose**
- Shadow group database paired with `group` for the same test fixture.

**Important symbols/configuration**
- Format is `group_name:encrypted_passwd:admins:members`.
- Most entries use `*` (locked/no direct group password); `crontab` and `Debian-exim` use `x`.
- Entries are present for the same group names seen in `group`, including `foo:*::`.

**Dependencies**
- Should mirror `group` group-name inventory exactly.
- Password-placeholder semantics (`x`/`*`) are interpreted by shadow tools and can affect warnings.

**Integration role**
- Provides the secure/extended group metadata that `pwck`-related checks may cross-validate.

**Risks**
- Divergence from `group` (missing/extra names) would confound a test intended for another condition.
- `x` vs `*` differences can alter diagnostic output in subtle ways.

**Study notes**
- Empty admin/member fields throughout suggest focus on file-shape/account presence rather than group administration logic.

---

### `config/etc/passwd`
**Purpose**
- Primary account database fixture for users validated by `pwck`.

**Important symbols/configuration**
- Format is `user:passwd_placeholder:uid:gid:gecos:home:shell`.
- Uses `x` password placeholder for all users (password hashes expected in `shadow`).
- Includes system accounts and one custom account: `foo:x:1000:1000::/home:/bin/sh`.
- `foo` has empty GECOS and a generic `/home` home path (not `/home/foo`).

**Dependencies**
- Usernames must have corresponding entries in `shadow`.
- GIDs should exist in `group` (e.g., GID `1000` via `foo` group).

**Integration role**
- Baseline account list against which shadow consistency and field-validity checks run.

**Risks**
- Any missing partner entry in `shadow` could produce failures unrelated to the intended “missing field in shadow” scenario.
- Nonstandard home (`/home`) may trigger extra warnings in stricter tools/configs.

**Study notes**
- Small user set reduces noise, making `foo` likely the targeted account for edge-condition assertions.

---

### `config/etc/shadow`
**Purpose**
- Secure password-aging database paired to `passwd` for `pwck` validation behavior.

**Important symbols/configuration**
- Format is `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- Contains matching users for all `passwd` entries, including `foo`.
- Password markers:
  - `root` has a hash.
  - Most service users use `*` (disabled login).
  - `foo` uses `!` (locked).
- `foo` line ends with fewer trailing colon fields than others:  
  `foo:!:12977:0:99999:7::` (partial trailing fields), consistent with test name indicating a missing field condition.

**Dependencies**
- Must stay username-aligned with `passwd` to isolate the targeted malformed-field behavior.
- `passwd` uses `x`, so shadow presence is required for each account.

**Integration role**
- Central malformed-input trigger for this case: likely exercises `pwck` handling of a missing trailing field without applying modifications (“no changes”).

**Risks**
- Editing trailing colons/field count can change the exact parser outcome and invalidate the test’s intent.
- If tools normalize missing trailing fields differently by version, expected diagnostics may vary.

**Study notes**
- The anomaly appears intentionally minimal (single-entry structural deviation), which is ideal for pinpointing regression behavior.


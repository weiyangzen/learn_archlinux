# Research: sources/base-system/shadow/tests/cktools/pwck/28_pwck_no_shadow_file/config/etc/gshadow

Source group: `group-005014-07c4816be45f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Provides the group database fixture for this test case, with mostly standard low-numbered system groups plus custom entries (`crontab`, `Debian-exim`, `foo`).

**Important symbols / configuration**
- Format: `group_name:passwd_field:gid:members`.
- `x` in password field means group password is expected in `gshadow`.
- No explicit group member lists (4th field empty for all rows).
- Notable IDs: `nogroup` uses `65534`; `foo` uses `gid 1000`.

**Dependencies**
- Must align with [`gshadow`](#configetcgshadow) by group name.
- `gid` values should map from users’ primary GIDs in [`passwd`](#configetcpasswd).

**Integration role**
- Acts as the canonical group map for account consistency checks in the `pwck` test fixture set.

**Risks / anomalies to study**
- No direct structural corruption here, but correctness depends on cross-file consistency.
- Empty membership lists can hide supplemental-group intent in tests unless defined elsewhere.

**Study notes**
- Use this file as the baseline for GID/name existence checks while validating `passwd` anomalies.

---

### `config/etc/gshadow`
**Purpose**
- Shadow-group fixture paired with `group`, storing protected group password/admin/member fields.

**Important symbols / configuration**
- Format: `group_name:passwd:admins:members`.
- Most entries use `*` (typically locked/no group password).
- `crontab`, `Debian-exim`, and `foo` use `x` instead of `*`, intentionally mixed semantics.
- Admin/member fields are empty for all groups.

**Dependencies**
- Should have one-to-one group-name coverage with [`group`](#configetcgroup).

**Integration role**
- Enables validation of group shadow coherence (name alignment and field format behavior).

**Risks / anomalies to study**
- Mixed `*` vs `x` may be intentional to test parser/validator behavior.
- Empty admin/member fields everywhere reduces coverage of membership parsing paths.

**Study notes**
- Compare strictly by group names and cardinality with `group`; pay attention to whether tool treats `x` here as unusual but valid.

---

### `config/etc/passwd`
**Purpose**
- Primary passwd fixture containing both normal system users and intentionally problematic records for checker behavior.

**Important symbols / configuration**
- Format: `user:passwd:uid:gid:gecos:home:shell`.
- Includes clear anomalies:
- Duplicate username `foo` appears twice (UID 1000 and UID 1001).
- Duplicate UID `1000` used by `foo`, `foo2`, `foo3`.
- `foo3` has empty shell field.
- `foo2` has nonstandard shell `/bin/shs`.
- One `foo` entry uses `pass` in passwd field (not `x`), implying local password hash placeholder style mismatch with shadowed setups.

**Dependencies**
- Usernames should align with [`shadow`](#configetcshadow) when shadowing is enabled.
- Primary GIDs should exist in [`group`](#configetcgroup).

**Integration role**
- Core input for `pwck`-style account validation: uniqueness, field completeness, and passwd/shadow coherence.

**Risks / anomalies to study**
- Duplicate login names are critical and can cause ambiguous identity resolution.
- UID collisions can break ownership/security assumptions.
- Invalid/empty shell values may trigger warnings/errors depending on checker strictness.
- `pass` vs `x` password-field mismatch is relevant to shadow/no-shadow mode behavior.

**Study notes**
- This file carries most deliberate negative-test signal; treat it as the primary fault-injection artifact.

---

### `config/etc/shadow`
**Purpose**
- Shadow password fixture for passwd-shadow consistency checks.

**Important symbols / configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- Uses mixed password states:
- Real hash for `root`.
- `*` for many system accounts (locked/non-login).
- `!` for `Debian-exim` and `foo` (locked).
- Contains only one `foo` entry despite duplicate `foo` in passwd.
- No entries for `foo2`/`foo3`.

**Dependencies**
- Should map one-to-one by username with [`passwd`](#configetcpasswd) in normal shadowed configurations.

**Integration role**
- Exercises pwck behavior for missing/extra shadow mappings and account lock semantics.

**Risks / anomalies to study**
- Name-set mismatch with passwd (missing `foo2`, `foo3`; ambiguous `foo`) is a high-value consistency fault.
- If this test truly simulates “no shadow file,” harness behavior likely manipulates visibility of this file; this fixture still documents expected data shape when present.

**Study notes**
- Focus on passwd↔shadow reconciliation logic: duplicate names and absent shadow records are likely the key assertions.


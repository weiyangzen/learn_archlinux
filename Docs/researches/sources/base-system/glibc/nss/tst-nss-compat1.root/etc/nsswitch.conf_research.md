# Research: sources/base-system/glibc/nss/tst-nss-compat1.root/etc/nsswitch.conf

Source group: `group-002497-e641b64566be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nss/tst-nss-compat1.root/etc/group`

**Purpose**
- Minimal group database fixture for NSS compat test root.

**Important symbols / configuration**
- `wilma:x:100:`  
  - Group name: `wilma`
  - Placeholder password field: `x`
  - GID: `100`
  - Empty member list

**Dependencies**
- Parsed via libc NSS `files`/`compat` paths depending on `nsswitch.conf`.
- Indirectly relevant to passwd lookups if tests validate UID/GID consistency.

**Integration role**
- Provides a known local group entry in the isolated test root (`tst-nss-compat1.root`).

**Risks**
- Sparse data may hide edge cases (no members, single group only).
- If tests assume specific supplementary groups, this file will not provide them.

**Study notes**
- Check whether test assertions only care about passwd/shadow expansion or also group resolution behavior.

---

### `sources/base-system/glibc/nss/tst-nss-compat1.root/etc/nsswitch.conf`

**Purpose**
- Declares NSS resolution policy used by this test fixture.

**Important symbols / configuration**
- `passwd : compat`
- `passwd_compat : test1`

Interpretation:
- `passwd` lookups use `compat` mode (`+`/`-` semantics in `/etc/passwd`).
- Backend/service name `test1` is selected for compat expansion (`passwd_compat`).

**Dependencies**
- glibc NSS compat module behavior.
- A `test1` NSS provider/module expected by the test harness (not shown here).

**Integration role**
- Core switchboard wiring local file entries plus `+name...` inclusions to external compat source.

**Risks**
- Nonstandard `test1` backend must exist in the test environment; otherwise lookups fail.
- Only `passwd`/`passwd_compat` are configured; other databases may fall back to defaults.

**Study notes**
- In glibc tests, `passwd_compat` is often used to redirect compat source away from NIS to a controlled mock backend.

---

### `sources/base-system/glibc/nss/tst-nss-compat1.root/etc/passwd`

**Purpose**
- Local passwd fixture combining a concrete local user and compat include directives.

**Important symbols / configuration**
- `name5:x:5:555:name5 for testing:/home/name5:/bin/nologin`
  - Baseline local account (UID 5, GID 555).
- `+name100`
- `+name30`
  - Compat include tokens requesting these users from `passwd_compat` backend (`test1`).

**Dependencies**
- `compat` policy from `nsswitch.conf`.
- External `test1` NSS data for `name100` and `name30`.

**Integration role**
- Exercises mixed-source passwd resolution: local static entry + externally imported named entries.

**Risks**
- Behavior depends on backend response shape/order for `name100`/`name30`.
- If backend missing/inconsistent, only `name5` remains resolvable.

**Study notes**
- `+name` lines are explicit inclusions (not `+` wildcard), useful for deterministic tests.

---

### `sources/base-system/glibc/nss/tst-nss-compat1.root/etc/shadow`

**Purpose**
- Shadow fixture mirroring compat inclusions for imported passwd users.

**Important symbols / configuration**
- `+name100`
- `+name30`
  - Requests shadow data for these users from compat backend.

**Dependencies**
- NSS shadow compat handling (separate from passwd, but aligned with same identities).
- Backend `test1` providing corresponding shadow records.

**Integration role**
- Ensures passwd users pulled via compat also have shadow lookup paths in test scenarios.

**Risks**
- No local concrete shadow entries; test outcomes rely entirely on backend for these users.
- Mismatch between passwd/shadow backend records could trigger auth/account inconsistencies.

**Study notes**
- Presence of matching `+name` entries in both passwd and shadow suggests test coverage for coherent cross-database NSS compat resolution.


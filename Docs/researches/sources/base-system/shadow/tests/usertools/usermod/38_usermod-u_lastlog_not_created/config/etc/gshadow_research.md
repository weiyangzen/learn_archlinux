# Research: sources/base-system/shadow/tests/usertools/usermod/38_usermod-u_lastlog_not_created/config/etc/gshadow

Source group: `group-008163-a20e8e615e7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**: Baseline `/etc/group` fixture for the `usermod` test case `38_usermod-u_lastlog_not_created`; defines group database state before/after UID-change behavior is validated.

**Important symbols/configuration**:
- Standard system groups (`root`, `daemon`, `adm`, etc.) plus test-facing principals (`foo:x:1000:` and `users:x:100:foo`).
- `foo` appears as a supplemental member in several groups (`adm`, `lp`, `fax`, `floppy`, `users`), giving the test non-trivial membership state.
- Mixed membership patterns (empty member lists vs populated) exercise parser/writeback paths.

**Dependencies**:
- Consumed with matching `passwd`, `shadow`, and `gshadow` fixtures.
- Parsed by Shadow tools (`usermod`/libmisc paths) through traditional NSS-style flat files.

**Integration role**:
- Provides the group-side identity graph that must remain coherent when `usermod -u` runs and the test checks side effects (implicitly including “no `lastlog` creation” from test name).

**Risks**:
- Any rewrite logic that reorders, drops, or normalizes members can cause fixture diffs unrelated to UID/lastlog behavior.
- Cross-file inconsistencies with `gshadow` can trigger unexpected failures in strict sync checks.

**Study notes**:
- Track `foo` across all group entries when analyzing test assertions.
- Compare `group` vs `gshadow` membership semantics (member list vs admin/member split).

---

### `config/etc/gshadow`
**Purpose**: Companion secure group database fixture (`/etc/gshadow`) aligned to the same test scenario.

**Important symbols/configuration**:
- Most entries use locked password marker `*`; some use `x` (`crontab`, `Debian-exim`) for variation.
- Includes explicit admin/member fields for selected groups, e.g. `fax:*:foo:foo`, `cdrom:*:foo:foo`.
- `foo` appears in selected group admin/member positions, not uniformly mirroring `/etc/group`.

**Dependencies**:
- Must be interpreted together with `/etc/group`; Shadow tools may update both on group-related operations.

**Integration role**:
- Ensures test environment covers dual-file group state handling when account metadata changes.

**Risks**:
- Desync between `group` and `gshadow` entries can produce noisy failures if tool under test enforces consistency.
- Field-position mistakes (admin vs member) are easy to miss and can alter effective permissions in test behavior.

**Study notes**:
- Validate whether the test expects strict `grpconv`-style consistency or tolerates fixture drift.
- Focus on `foo`-related entries to detect unintended rewrite behavior.

---

### `config/etc/passwd`
**Purpose**: Primary account database fixture defining users, UIDs/GIDs, homes, and shells for the test.

**Important symbols/configuration**:
- Target user likely `foo:x:1000:1000::/home/foo:/bin/false` (non-login shell, regular UID range).
- Includes typical system/service accounts and `nobody`.
- `Debian-exim` and `foo` use `/bin/false`, minimizing login/runtime side effects during tests.

**Dependencies**:
- UID/GID references depend on `/etc/group`.
- Authentication/aging data externalized to `/etc/shadow`.

**Integration role**:
- Central file for `usermod -u` operation; updates here should coordinate with companion files while preserving test intent.

**Risks**:
- UID changes without synchronized group/shadow handling can break fixture integrity.
- Shell/home defaults may hide behavior that only appears with interactive accounts.

**Study notes**:
- Treat `foo` as the probable mutation target and track UID/GID relations before/after operation.
- Note service-account density: test may verify no collateral edits outside target user.

---

### `config/etc/shadow`
**Purpose**: Password/aging fixture for the same account set, supporting `usermod` behavior checks without real authentication flows.

**Important symbols/configuration**:
- System accounts mostly `*` (locked), while `Debian-exim` and `foo` use `!` (explicitly disabled).
- Consistent aging fields (`12977:0:99999:7`) across most entries; `root` differs (`12991` and hashed password).
- Presence of `foo:!` pairs with `/etc/passwd` test account.

**Dependencies**:
- Username alignment with `/etc/passwd` is required.
- Consumed by Shadow utilities during account modification routines.

**Integration role**:
- Confirms account metadata operations don’t accidentally alter password-aging state while UID changes are performed.

**Risks**:
- Any username mismatch or line reformatting can fail parser or golden-file comparisons.
- Accidental unlock/hash mutation would be a high-severity regression even if UID logic passes.

**Study notes**:
- For this test family, verify only intended fields change; shadow entries should generally remain stable.
- Root’s distinct hashed entry is a useful sentinel for unintended global rewrites.


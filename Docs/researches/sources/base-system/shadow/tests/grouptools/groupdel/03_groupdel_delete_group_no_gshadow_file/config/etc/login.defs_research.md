# Research: sources/base-system/shadow/tests/grouptools/groupdel/03_groupdel_delete_group_no_gshadow_file/config/etc/login.defs

Source group: `group-006126-946beebbdbfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Primary group database fixture for a `groupdel` test case targeting deletion when `/etc/gshadow` is missing.

**Important symbols/config**
- Standard system groups plus `foo:x:1000:`.
- `foo` has no listed members (4th field empty), making it a clean deletion candidate.
- `nogroup:x:65534:` and many low-ID system groups provide realistic baseline state.

**Dependencies**
- Must align with `gshadow` entries for normal consistency (same group names, especially `foo`).
- Should not conflict with users’ primary GIDs in `passwd`.

**Integration role**
- Core input file that `groupdel` edits; expected post-test change is removal of `foo` from this file.

**Risks**
- If any user had primary GID `1000`, deletion should fail; fixture currently avoids that.
- Fixture realism can hide intent unless test assertions explicitly check only `foo` removal.

**Study notes**
- Key test signal: presence of deletable `foo` group with unused GID and empty membership.

---

### `config/etc/gshadow`
**Purpose**
- Shadow group database counterpart for the same test fixture.

**Important symbols/config**
- Contains matching entries for nearly all groups in `group`, including `foo:*::`.
- Mix of `*` and `x` password markers (e.g., `crontab:x::`, `Debian-exim:x::`).

**Dependencies**
- Normally coupled to `/etc/group`; entry parity is expected.
- In this test scenario, case name implies runtime condition where this file becomes unavailable/absent.

**Integration role**
- Serves as baseline consistency input before simulating “no gshadow file” behavior.

**Risks**
- If the harness does not actually remove/hide this file, scenario name and effective behavior diverge.
- Desync between `group` and `gshadow` can cause non-target failures.

**Study notes**
- Verify test harness step that enforces “no gshadow” rather than assuming from fixture contents.

---

### `config/etc/login.defs`
**Purpose**
- Global shadow-utils config baseline included in test environment.

**Important symbols/config**
- `GID_MIN 100`, `GID_MAX 60000` (group ID allocation bounds).
- `USERGROUPS_ENAB yes` (relevant to user/group lifecycle behavior generally).
- Many authentication/login defaults are present but mostly orthogonal to this specific `groupdel` deletion case.

**Dependencies**
- Parsed by shadow utilities in test runs; acts as ambient config.
- Indirect relationship to group tools, mostly for defaults/policy rather than direct deletion logic.

**Integration role**
- Stabilizes tool behavior across tests by providing explicit distro-like defaults.

**Risks**
- Overly broad config can introduce side effects if utility behavior changes across versions.
- Deprecated/obsolete keys are present as comments; low operational risk, but can distract analysis.

**Study notes**
- For this case, treat as environment scaffolding, not primary assertion surface.

---

### `config/etc/passwd`
**Purpose**
- User account database fixture used to validate group deletion safety constraints.

**Important symbols/config**
- No user with primary GID `1000`.
- Service/system users mapped to expected system GIDs; `Debian-exim` present with GID `102`.

**Dependencies**
- `groupdel` should check whether target group is any user’s primary group via this file.
- Must remain coherent with `group` GID assignments.

**Integration role**
- Negative constraint file: proves `foo` can be deleted without orphaning user primary-group references.

**Risks**
- If fixture is edited later to add a user with GID `1000`, expected test outcome flips.
- Inconsistencies with `group` can create false failures unrelated to missing `gshadow`.

**Study notes**
- Primary relevance is absence of GID `1000` references.

---

### `config/etc/shadow`
**Purpose**
- Password shadow database fixture for full `/etc` realism in test sandbox.

**Important symbols/config**
- Conventional locked system accounts (`*`) and one disabled account marker (`!` for `Debian-exim`).
- Includes aging fields but no data directly tied to group deletion logic.

**Dependencies**
- Coupled with `passwd` by username parity.
- Typically not directly consumed by `groupdel` for this scenario.

**Integration role**
- Environmental completeness; helps run utilities in a realistic account database context.

**Risks**
- Username mismatch vs `passwd` would indicate fixture corruption and may cause unrelated test noise.
- Sensitive-looking hashes are test data; still should be handled as fixture-only credentials.

**Study notes**
- Low-impact file for this case; mainly confirms test harness provides a coherent account stack.


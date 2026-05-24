# Research: sources/base-system/shadow/tests/failures/newusers/07_newusers_rename_group_failure/config/etc/login.defs

Source group: `group-005395-9b33d3a0289e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose:** Primary group database fixture for failure test `07_newusers_rename_group_failure`; defines baseline GID/name state before `newusers` runs.

**Important symbols/configuration:**
- Standard system groups (`root`, `daemon`, `users`, `nogroup`, etc.).
- `foo:x:1000:` is the key non-system group likely involved in rename/failure behavior.
- `GID` ranges reflect Debian-like layout (system low IDs, regular IDs from 1000+).

**Dependencies:**
- Must stay consistent with `config/etc/gshadow` entries by group name.
- Referenced indirectly by `config/etc/passwd` via users’ primary GIDs.

**Integration role:**
- Acts as the authoritative group-name/GID source that `newusers`/group-management code mutates.
- In a rename-failure scenario, this file is a likely mutation target checked for rollback/correct partial-write behavior.

**Risks:**
- Name/GID drift versus `gshadow` can produce inconsistent group metadata.
- Rename edge cases can leave old/new names split across files if update ordering is wrong.

**Study notes:**
- Focus on how the test expects `foo` to be handled (renamed, conflicted, or rolled back).
- Track file-locking and transactional behavior across `group` + `gshadow`.

---

## `config/etc/gshadow`
**Purpose:** Shadowed group security database paired with `group`; used to validate synchronized updates during failure paths.

**Important symbols/configuration:**
- One record per group name from `group`, including `foo:*::`.
- Mostly `*` locked passwords; `crontab` and `Debian-exim` use `x` marker here.

**Dependencies:**
- Strict name-level coupling with `config/etc/group`.
- Consumed by shadow utilities that require privileged group metadata consistency.

**Integration role:**
- Secondary file that must be updated atomically with `group` during rename operations.
- Critical for reproducing rename failures where one file updates and the other does not.

**Risks:**
- Partial rename can orphan group security entries.
- Mismatch with `group` can break administration commands and test invariants.

**Study notes:**
- Compare expected post-failure state of `foo` in both files.
- Check whether failure injection targets `gshadow` write/rename specifically.

---

## `config/etc/login.defs`
**Purpose:** Global shadow-suite policy config for UID/GID allocation, password aging, logging, and behavior defaults used by account-management tools.

**Important symbols/configuration:**
- `UID_MIN 1000`, `UID_MAX 60000`
- `GID_MIN 100`, `GID_MAX 60000`
- `USERGROUPS_ENAB yes`
- Password aging defaults (`PASS_MAX_DAYS 99999`, etc.)
- Path and login behavior settings (`ENV_PATH`, `ENV_SUPATH`, `DEFAULT_HOME yes`)

**Dependencies:**
- Parsed by shadow utilities (`newusers`, `useradd`, `groupadd`, related tools).
- Influences how new IDs are selected and policy defaults are applied during test execution.

**Integration role:**
- Provides deterministic policy context so failure test runs with controlled ID ranges and behaviors.
- Supports reproducibility across environments.

**Risks:**
- If test logic assumes different `GID_MIN`/`UID_MIN`, allocation-related assertions may fail.
- Legacy/obsolete knobs may be ignored, causing false assumptions in test interpretation.

**Study notes:**
- For this failure case, `GID_*` and `USERGROUPS_ENAB` are the most relevant knobs.
- Distinguish policy effects from rename-transaction effects when debugging.

---

## `config/etc/passwd`
**Purpose:** User account database fixture; supplies primary-GID references into `group` for consistency checks during group rename failures.

**Important symbols/configuration:**
- System users mapped to known groups (`daemon:1`, `www-data:33`, etc.).
- No explicit user tied to GID `1000` in this snapshot (group `foo` appears unused as primary group here).

**Dependencies:**
- Primary GID field depends on entries in `config/etc/group`.
- Password placeholder style aligns with `config/etc/shadow` separation.

**Integration role:**
- Baseline user state ensures rename failure testing is about group metadata flow, not user creation complexity.
- Can expose regressions if group rename unintentionally impacts unrelated user records.

**Risks:**
- If a renamed group GID is referenced indirectly (supplementary memberships not shown here), hidden coupling may exist outside this file.
- Inconsistent passwd/group mapping can mask true failure root cause.

**Study notes:**
- Verify whether test asserts no `passwd` changes on group-rename failure.
- Correlate only by numeric GID; names are not stored in `passwd` group field.

---

## `config/etc/shadow`
**Purpose:** Shadow password database fixture corresponding to `passwd`; establishes authentication metadata baseline for the test environment.

**Important symbols/configuration:**
- Root has hashed password entry; most system users are locked (`*`), `Debian-exim` uses `!`.
- Standard aging fields present and uniform for many users.

**Dependencies:**
- One-to-one account-name coupling with `config/etc/passwd`.
- Parsed by shadow tools when processing account updates.

**Integration role:**
- Mostly control/background state for this group-rename failure test.
- Helps ensure account-auth files are valid so failures isolate to group-handling path.

**Risks:**
- Name mismatch with `passwd` would cause broad tool failures unrelated to target scenario.
- Unexpected shadow mutation during group operations would indicate cross-file side effects/regression.

**Study notes:**
- Treat as stability sentinel: expected to remain unchanged in pure group-rename failure tests.
- Use diffs to confirm failure handling does not leak into user password metadata.


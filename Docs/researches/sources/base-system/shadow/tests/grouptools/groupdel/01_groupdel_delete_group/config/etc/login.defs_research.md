# Research: sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/config/etc/login.defs

Source group: `group-006118-62033a7572f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Primary group database fixture for `groupdel` test case `01_groupdel_delete_group`; defines a realistic baseline plus target group `foo`.
- **Important symbols/config:** `foo:x:1000:` is the deletion target; standard system groups are present; `nogroup:x:65534:` and mixed low/high GIDs provide coverage of normal namespace.
- **Dependencies:** Must stay consistent with `gshadow` (matching group names) and with `passwd` primary GIDs (to avoid deleting an in-use primary group unless that is the scenario).
- **Integration role:** `groupdel` should remove the `foo` entry from this file when test executes successfully.
- **Risks:** If `foo` were referenced as a primary/supplementary group elsewhere, deletion behavior would differ; duplicate names/GIDs would make assertions ambiguous.
- **Study notes:** `foo` has no listed members and GID `1000` is in normal user range, making it a clean deletion candidate.

## `config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `group`; validates secure-group metadata updates during deletion.
- **Important symbols/config:** `foo:*::` mirrors target group; most groups use `*` (locked/no usable password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Name-level 1:1 alignment with `group` is critical for deterministic tool behavior.
- **Integration role:** `groupdel` should delete `foo` here as well, not only in `group`.
- **Risks:** Orphaned entries if only one of `group`/`gshadow` is updated; mismatched fixtures can cause false failures unrelated to deletion logic.
- **Study notes:** Empty admin/member fields (`::`) keep the case focused on record removal, not membership migration.

## `config/etc/login.defs`
- **Purpose:** Global shadow-suite defaults file included in fixture environment; provides policy context for account/group tools.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `USERGROUPS_ENAB yes`, plus extensive login/password defaults.
- **Dependencies:** Parsed by shadow utilities infrastructure; exact impact on `groupdel` in this test is limited/indirect.
- **Integration role:** Supplies realistic system config so test runs under expected parser/environment conditions rather than minimal synthetic files.
- **Risks:** Large config surface can introduce accidental coupling if tests start relying on unrelated defaults.
- **Study notes:** For this case, key relevance is mostly that `foo` GID (`1000`) sits inside configured group allocation range.

## `config/etc/passwd`
- **Purpose:** User account fixture used to check group ownership constraints during deletion.
- **Important symbols/config:** Contains only system/service users and `Debian-exim`; no user has primary GID `1000`.
- **Dependencies:** Cross-check target group usage from `group` by primary GID references.
- **Integration role:** Supports expected success path: deleting `foo` should not be blocked by primary-group ownership.
- **Risks:** If any passwd entry used GID `1000`, `groupdel` could fail or require different expected output.
- **Study notes:** Absence of a `foo`-associated user is the core precondition for “delete group” baseline behavior.

## `config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture for users listed in `passwd`; completes a realistic `/etc` account dataset.
- **Important symbols/config:** Standard shadow fields present; mostly locked service accounts (`*`), `Debian-exim:!`, and one hashed root password.
- **Dependencies:** Entry names align with `passwd`; not directly tied to group deletion target.
- **Integration role:** Likely environmental completeness for shadow tools test harness rather than a direct `groupdel` decision input.
- **Risks:** Name mismatches with `passwd` could destabilize setup and mask groupdel-specific outcomes.
- **Study notes:** No `foo` user exists, reinforcing that test target is strictly group record deletion, not user cleanup side effects.


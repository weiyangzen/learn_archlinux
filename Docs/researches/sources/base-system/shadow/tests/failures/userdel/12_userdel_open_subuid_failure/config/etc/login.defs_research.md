# Research: sources/base-system/shadow/tests/failures/userdel/12_userdel_open_subuid_failure/config/etc/login.defs

Source group: `group-005569-a2508c71c6f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `config/etc/group`
**Purpose**  
Defines system and local groups for the fixture user database used by the `userdel` failure test.

**Important symbols/configuration**  
- `foo:x:1000:` creates target user’s primary group.
- Standard low-ID system groups (`root`, `daemon`, `sudo`, etc.) make the dataset realistic.

**Dependencies**  
- Must align with `passwd` GIDs and `gshadow` group names.
- `foo` group should match `foo` user primary GID in `passwd`.

**Integration role**  
Used by `userdel`/NSS-shadow tools when evaluating group cleanup behavior (especially with `USERGROUPS_ENAB`).

**Risks**  
- If `foo` group entry diverges from `passwd`, test behavior may shift from subuid-open failure to account-db inconsistency errors.

**Study notes**  
- This file appears structurally valid and intentionally minimal beyond baseline Debian-like groups.

---

## FILE: `config/etc/gshadow`
**Purpose**  
Shadow group metadata companion to `group`, needed for full shadow-suite account operations.

**Important symbols/configuration**  
- `foo:x::` exists for the target group.
- Most groups use `*` (locked/no group password), some use `x`.

**Dependencies**  
- One-to-one name correspondence expected with `group`.
- Parsed by shadow utilities during account/group maintenance.

**Integration role**  
Ensures `userdel` runs in an environment with both public and shadow group DBs present.

**Risks**  
- Mismatch with `group` can cause early validation failures unrelated to subuid/subgid handling.

**Study notes**  
- No explicit admins/members listed; this keeps focus away from supplementary-group edge cases.

---

## FILE: `config/etc/login.defs`
**Purpose**  
Global shadow tools configuration; controls `userdel` behavior defaults in this fixture.

**Important symbols/configuration**  
- `USERGROUPS_ENAB yes`: allows removing user private group when empty.
- `MAIL_DIR /var/mail`: mailbox cleanup path context for user deletion tools.
- `UID_MIN 1000`, `GID_MIN 100`: puts `foo` in “regular user” range.
- `PASS_*`, logging, and path settings are mostly baseline noise for realism.

**Dependencies**  
- Read by shadow utilities (`useradd/usermod/userdel` family).
- Interacts indirectly with `passwd/group` data and deletion flow.

**Integration role**  
Provides deterministic policy so test isolates subuid-open error path rather than policy ambiguity.

**Risks**  
- Changing `USERGROUPS_ENAB` could alter side effects (group removal), obscuring primary failure assertions.

**Study notes**  
- Most PAM-obsoleted options are commented; active settings are conservative and conventional.

---

## FILE: `config/etc/passwd`
**Purpose**  
Primary account database; defines users, UIDs/GIDs, homes, shells for test execution.

**Important symbols/configuration**  
- Target account: `foo:x:1000:1000::/home/foo:/bin/false`.
- `foo` uses non-login shell (`/bin/false`), reducing unrelated runtime effects.
- System users present for realistic baseline.

**Dependencies**  
- UID/GID linkage to `group` (`foo` group id 1000).
- Username linkage to `shadow` entry.

**Integration role**  
`userdel` operates on this entry; deletion should cascade to other DB files and subordinate ID files.

**Risks**  
- Any typo/missing `foo` entry would invalidate test intent and move failure earlier (`user not found`).

**Study notes**  
- `foo` is a straightforward non-privileged local user, ideal for subordinate-ID cleanup tests.

---

## FILE: `config/etc/shadow`
**Purpose**  
Secure password-aging/auth record set corresponding to `passwd`.

**Important symbols/configuration**  
- `foo:!:` indicates locked password (common for service/non-login test users).
- Aging fields are populated uniformly (`0:99999:7` style defaults).

**Dependencies**  
- Must contain entries matching `passwd` usernames.
- Read/updated by shadow utilities during account removal.

**Integration role**  
Ensures deletion path includes shadow DB mutation, not just passwd-only logic.

**Risks**  
- Missing `foo` shadow entry could trigger consistency checks and mask intended subuid-open failure behavior.

**Study notes**  
- Hash style and epoch fields are fixture artifacts; not central to this failure scenario.

---

## FILE: `config/etc/subgid`
**Purpose**  
Subordinate GID allocation file for user namespace mappings.

**Important symbols/configuration**  
- File is present but empty.

**Dependencies**  
- Accessed by shadow tools that manage subordinate ID ranges during user deletion.

**Integration role**  
Critical to this test’s failure theme (`open_subuid_failure` companion context likely includes subordinate ID file handling).

**Risks**  
- Empty content is valid, but accessibility/permissions/path handling becomes the likely failure trigger in harness logic.
- If file is absent instead of empty, behavior may change to a different error path.

**Study notes**  
- Distinguish “empty file” from “cannot open file”; test name suggests open failure is injected externally, not by content.

---

## FILE: `config/etc/subuid`
**Purpose**  
Subordinate UID allocation file for user namespace mappings.

**Important symbols/configuration**  
- File is present but empty.

**Dependencies**  
- Consulted by `userdel` when removing subordinate UID ranges for a deleted user.

**Integration role**  
Primary artifact implicated by test name `12_userdel_open_subuid_failure`.

**Risks**  
- Content does not reference `foo`, so normal path would be “no range to remove”; test likely depends on forced open error conditions.
- Fixture fragility if harness expects specific file mode/ownership not shown here.

**Study notes**  
- This file, together with empty `subgid`, narrows focus to file-open/error-handling logic rather than parsing/removal logic.


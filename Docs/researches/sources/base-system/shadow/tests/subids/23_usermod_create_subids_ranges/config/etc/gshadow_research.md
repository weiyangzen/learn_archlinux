# Research: sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config/etc/gshadow

Source group: `group-007067-b2a010d6accc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config/etc/group`

**Purpose**
- Group database fixture for a `shadow` test case around `usermod` and subordinate ID range creation.
- Establishes baseline primary/supplementary groups before test actions.

**Important symbols / configuration**
- Canonical format: `group_name:x:GID:member1,member2`.
- Includes system groups (`root`, `daemon`, etc.) plus test user group `foo:x:1000:`.
- `foo` appears as member in several groups (`adm`, `lp`, `fax`, `floppy`, `users`) to exercise membership handling.

**Dependencies**
- Must stay consistent with `passwd` (`foo` UID/GID 1000) and `gshadow` group names.
- Parsed by shadow-suite tools/tests expecting valid `/etc/group` syntax.

**Integration role**
- Input state used by the test harness when invoking `usermod`.
- Helps confirm subid operations do not corrupt normal group data.

**Risks**
- Any mismatch with `gshadow` membership/admin fields can cause test noise unrelated to subid logic.
- Duplicate/missing group entries would break parser behavior and invalidate test assumptions.

**Study notes**
- Presence of realistic Debian-like groups suggests fixture is designed to mimic a real host, not a minimal synthetic file.

---

### FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config/etc/gshadow`

**Purpose**
- Secure group-shadow counterpart fixture to `/etc/group` for the same `usermod` subid test.

**Important symbols / configuration**
- Format: `group_name:password:admins:members`.
- Mostly locked groups (`*`), some explicit admin/member combos (for example `fax:*:foo:foo`, `cdrom:*:foo:foo`).
- Contains `foo:*::` entry aligned with `/etc/group`.

**Dependencies**
- Must match `/etc/group` group names exactly.
- Consumed by tools that update both group databases atomically.

**Integration role**
- Validates that running `usermod` for subids does not break shadow-group metadata coherence.

**Risks**
- Inconsistencies with `/etc/group` can produce false failures in tests attributed to subids.
- Nonstandard lock markers or malformed fields could alter tool behavior.

**Study notes**
- Includes both `*` and `x` password markers (`crontab`, `Debian-exim`), useful for parser-path coverage.

---

### FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config/etc/passwd`

**Purpose**
- User account fixture defining baseline identities before subordinate UID/GID range creation.

**Important symbols / configuration**
- Format: `user:passwd:UID:GID:GECOS:home:shell`.
- Test account: `foo:x:1000:1000::/home/foo:/bin/false`.
- System/service users present with expected low IDs and non-login shells.

**Dependencies**
- `foo`’s primary GID must exist in `/etc/group` (`foo` group at GID 1000).
- Names must map to entries in `/etc/shadow`.

**Integration role**
- `usermod` target account source of truth for UID/GID identity while subid files are created/updated.

**Risks**
- UID/GID mismatches across passwd/group can cause failures unrelated to subid allocation.
- Shell/home choices may influence ancillary checks if tests inspect login capability or home existence.

**Study notes**
- `foo` is intentionally non-login (`/bin/false`), indicating subid behavior is decoupled from interactive login.

---

### FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config/etc/shadow`

**Purpose**
- Password aging/authentication fixture paired with `/etc/passwd`.

**Important symbols / configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- Most accounts locked (`*`), `Debian-exim` and `foo` explicitly locked with `!`.
- `root` has an actual hash and standard aging values.

**Dependencies**
- One-to-one username alignment with `/etc/passwd`.
- Parsed by shadow tools during account modifications even if password fields are not changed.

**Integration role**
- Ensures `usermod` subid operations run in a realistic account database context.

**Risks**
- Username drift from `/etc/passwd` can break account update flows.
- Malformed aging fields could trigger parsing or validation failures that mask subid logic.

**Study notes**
- Locked `foo` account again reinforces that the test focus is metadata mutation, not authentication.

---

### FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config/etc/subgid`

**Purpose**
- Baseline subordinate GID allocation file for the test.

**Important symbols / configuration**
- File is empty (no preexisting subordinate GID ranges).

**Dependencies**
- Used with `subuid`; both are expected subordinate ID backends for `usermod` subid features.

**Integration role**
- Critical precondition: test likely verifies `usermod` creates new ranges from an empty state.

**Risks**
- If harness accidentally seeds this file, test semantics change from “create” to “append/update.”

**Study notes**
- Empty fixture strongly indicates this case targets first-time range provisioning logic.

---

### FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config/etc/subuid`

**Purpose**
- Baseline subordinate UID allocation file for the test.

**Important symbols / configuration**
- File is empty (no preexisting subordinate UID ranges).

**Dependencies**
- Coupled with `subgid`; allocation behavior may be coordinated across both files by `usermod`.

**Integration role**
- Provides the “no existing subuid ranges” starting state for create-range test assertions.

**Risks**
- Unexpected prepopulation or formatting artifacts (even whitespace-sensitive parser issues) can alter expected outcomes.

**Study notes**
- Combined with empty `subgid`, this fixture isolates creation path and avoids merge/conflict edge cases.


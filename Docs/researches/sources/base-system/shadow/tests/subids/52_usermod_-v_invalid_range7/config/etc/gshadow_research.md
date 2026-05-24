# Research: sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/config/etc/gshadow

Source group: `group-007183-fcee9e334281`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a shadow test case around `usermod -v` invalid subordinate-ID range handling.
- **Important symbols/config**:  
  - Primary test user group: `foo:x:1000:`.  
  - Standard system groups (low GIDs) plus `users:x:100:foo`.  
  - Several supplemental memberships for `foo` (`adm`, `lp`, `fax`, `floppy`), useful to ensure unrelated group state is preserved.
- **Dependencies**: Must align with `passwd` (primary GID 1000 for `foo`) and partially with `gshadow`.
- **Integration role**: Acts as one of the core account DB inputs read/rewritten by shadow tools during test execution.
- **Risks**: Intentional fixture oddities may exist (e.g., membership differences vs `gshadow`), so edits can invalidate expected test behavior.
- **Study notes**: Focus on whether `usermod -v` operations leave group content unchanged when subordinate range input is invalid.

### FILE: `sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/config/etc/gshadow`

- **Purpose**: Shadow-group companion fixture to `/etc/group` for the same invalid-range test.
- **Important symbols/config**:  
  - `foo:*::` group entry exists.  
  - Some entries include admins/members (`fax:*:foo:foo`, `cdrom:*:foo:foo`), enabling consistency checks during tool writes.
- **Dependencies**: Paired with `/etc/group`; shadow utilities often keep both in sync.
- **Integration role**: Verifies that failed/invalid `usermod -v` actions do not corrupt privileged group metadata.
- **Risks**: `group`/`gshadow` inconsistencies may be deliberate for regression coverage; “fixing” them can break test intent.
- **Study notes**: Compare post-test diffs in both files, not just `/etc/group`, when validating failure-path safety.

### FILE: `sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/config/etc/passwd`

- **Purpose**: User database fixture providing account identities and UID/GID mapping context.
- **Important symbols/config**:  
  - Target account: `foo:x:1000:1000::/home/foo:/bin/false`.  
  - Mostly Debian-like system accounts; `nobody` and `Debian-exim` included as realistic noise.
- **Dependencies**:  
  - `foo` primary GID links to `/etc/group` (`foo` group, GID 1000).  
  - Password state delegated to `/etc/shadow`.
- **Integration role**: Supplies canonical user identity for subordinate UID operations (`subuid` management usually keyed by username).
- **Risks**: Changing UID/name of `foo` would alter lookup behavior and could mask intended invalid-range path.
- **Study notes**: Keep `foo` stable across fixtures; this test appears to target range validation rather than identity mutation.

### FILE: `sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/config/etc/shadow`

- **Purpose**: Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/config**:  
  - `foo:!:` and `Debian-exim:!:` indicate locked passwords.  
  - `root` has a hash; others mostly `*`.
- **Dependencies**: Must retain entry alignment with `/etc/passwd` usernames.
- **Integration role**: Ensures account DB is complete/valid so subid tests isolate `usermod -v` range logic rather than failing on auth DB issues.
- **Risks**: Username drift vs `/etc/passwd` can cause tool failures unrelated to subid validation.
- **Study notes**: In this scenario, shadow password fields are likely non-focal; presence/integrity matters more than values.

### FILE: `sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/config/etc/subgid`

- **Purpose**: Initial subordinate GID allocation fixture.
- **Important symbols/config**:  
  - Single range: `foo:100000:10000`.
- **Dependencies**: Account name `foo` must exist in `/etc/passwd`.
- **Integration role**: Baseline used to assert whether invalid `usermod -v` input causes unintended `subgid` changes.
- **Risks**: Even though test name references `-v` (subuid option), some implementations may touch both subid files; regression checks should include this file.
- **Study notes**: Track whether this file remains byte-identical after rejected operations.

### FILE: `sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/config/etc/subuid`

- **Purpose**: Core subordinate UID fixture for the `usermod -v` invalid range test.
- **Important symbols/config**:  
  - Two existing ranges for `foo`: `100000:10000` and `200000:10000`.  
  - Multi-range starting state is likely intentional to test parsing/validation against preexisting allocations.
- **Dependencies**: `foo` user from `/etc/passwd`; logic exercised by `usermod` subid handling.
- **Integration role**: Primary assertion target for `-v` behavior under invalid range input (expected rejection/no unintended mutation).
- **Risks**: Parser edge cases with multiple entries are central here; accidental normalization or deduplication may fail tests.
- **Study notes**: When analyzing failures, check exact line preservation and ordering, not only semantic range set.


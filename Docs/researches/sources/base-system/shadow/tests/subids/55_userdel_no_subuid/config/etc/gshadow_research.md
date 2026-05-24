# Research: sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config/etc/gshadow

Source group: `group-007195-97493fe26565`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config/etc/group`
- **Purpose:** Group database fixture for a `userdel` subid test scenario.
- **Important symbols/config:** Standard `name:x:GID:members` entries; target user is `foo` with primary group `foo:x:1000:` and memberships in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must align with `passwd` (primary GID 1000 for `foo`) and be cross-checked by `gshadow` for shadow-group metadata.
- **Integration role:** Provides supplementary group membership state that `userdel` should clean up when deleting `foo`.
- **Risks:** Potentially intentional inconsistencies vs `gshadow` (for example `tty` and `users`) can mask whether failures are due to subid logic or group/gshadow drift.
- **Study notes:** Focus on whether `userdel` removes `foo` from all group member lists and handles primary group retention/deletion policy in this fixture.

### FILE: `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config/etc/gshadow`
- **Purpose:** Shadow-group fixture paired with `group` for the same deletion test.
- **Important symbols/config:** Format `group:passwd:admins:members`; mostly locked (`*`), with explicit admin/member examples (`fax`, `cdrom`, `tty`).
- **Dependencies:** Coupled to `group`; both files are typically updated together by account-management tools.
- **Integration role:** Validates that deletion/account cleanup logic doesn’t break on shadow-group metadata while handling subids.
- **Risks:** Membership/admin mismatches with `group` may trigger edge behavior depending on parser/update path.
- **Study notes:** Check whether test expects strict synchronization or merely non-crashing behavior when `gshadow` is imperfect.

### FILE: `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config/etc/passwd`
- **Purpose:** User account fixture; defines deletable subject `foo`.
- **Important symbols/config:** `foo:x:1000:1000::/home/foo:/bin/false`; system users also present to emulate realistic baseline.
- **Dependencies:** Links to `group`/`gshadow` via GID/member references and to `shadow` for password aging/auth state.
- **Integration role:** Primary source for `userdel` target resolution (UID/GID/home/shell).
- **Risks:** If fixture cleanup logic assumes interactive shells/home semantics, `foo`’s `/bin/false` and possibly absent home content may alter code paths.
- **Study notes:** Verify test assertions around account removal, primary group handling, and non-target user preservation.

### FILE: `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config/etc/shadow`
- **Purpose:** Password-aging/authentication shadow fixture corresponding to `passwd`.
- **Important symbols/config:** `foo:!` and `Debian-exim:!` are locked accounts; root has a hash; aging fields present (`lastchg:min:max:warn` pattern).
- **Dependencies:** One-to-one user mapping with `passwd`.
- **Integration role:** Ensures `userdel` removes shadow entry for `foo` alongside passwd/group-related updates.
- **Risks:** Missing or mismatched entries would shift failure mode away from subid behavior.
- **Study notes:** Confirm test checks for proper removal of `foo` shadow line and no unintended modifications to other accounts.

### FILE: `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config/etc/subgid`
- **Purpose:** Subordinate GID allocation fixture for `foo`.
- **Important symbols/config:** Single range `foo:100000:10000`.
- **Dependencies:** Used by shadow subid handling (`userdel`/libsubid paths) together with `subuid`.
- **Integration role:** Creates a positive subid record that should be considered during deletion.
- **Risks:** If only `subgid` exists and `subuid` is absent/empty, code must avoid assuming symmetric records.
- **Study notes:** Key edge case is cleanup behavior when one subid namespace exists and the other does not.

### FILE: `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config/etc/subuid`
- **Purpose:** Explicitly empty subordinate UID fixture.
- **Important symbols/config:** No entries at all.
- **Dependencies:** Paired conceptually with `subgid`; consumed by same subid management paths.
- **Integration role:** Drives the named scenario (`no_subuid`): deleting `foo` should not fail when no `subuid` mapping exists.
- **Risks:** Parsers/updaters that assume at least one line or a `foo` entry can fail/crash or emit incorrect errors.
- **Study notes:** Core assertion likely: `userdel foo` succeeds and still handles other account artifacts (including `subgid`) correctly despite empty `subuid`.


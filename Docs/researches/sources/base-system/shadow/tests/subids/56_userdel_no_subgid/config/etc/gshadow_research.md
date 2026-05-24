# Research: sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config/etc/gshadow

Source group: `group-007199-bba93ea2fede`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config/etc/group`

**Purpose**
Defines the pre-test group database fixture for `56_userdel_no_subgid`, including membership relationships for user `foo`.

**Important symbols / configuration**
- `foo:x:1000:` creates primary group `foo` (GID 1000).
- `users:x:100:foo`, `adm:x:4:root,foo`, `lp:x:7:foo,root`, etc. place `foo` in supplementary groups.
- Standard system groups (`root`, `daemon`, `nogroup`, etc.) provide realistic baseline state.

**Dependencies**
- Must align with `passwd` (`foo` has primary GID 1000).
- Should stay consistent with `gshadow` group names and membership/admin fields.

**Integration role**
Used by `userdel`/group-handling test logic to verify account deletion behavior with normal group state and existing supplementary memberships.

**Risks**
- Drift between `group` and `gshadow` can cause false failures unrelated to subid logic.
- If `foo` memberships are changed, test expectations for cleanup side effects may break.

**Study notes**
- This fixture intentionally keeps full distro-like group entries to mimic real `/etc/group`, not a minimal synthetic file.

---

## `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config/etc/gshadow`

**Purpose**
Shadow-group companion fixture for `/etc/group`, used to validate group metadata consistency during the test.

**Important symbols / configuration**
- Parallel entries for nearly all groups in `group`.
- `foo:*::` exists, matching group `foo`.
- Some entries include admins/members (e.g., `adm:*::root,foo`, `fax:*:foo:foo`), providing nontrivial state.

**Dependencies**
- Must track group names from `group`.
- Member/admin fields should not contradict `group` membership for tested users.

**Integration role**
Ensures `userdel` and related tools operate with both visible and shadow group databases present, as on real systems.

**Risks**
- Mismatch with `group` may trigger parsing or consistency errors that mask the specific `subgid` test objective.
- Password markers (`*`, `x`) differ across entries; unintended edits could alter tool behavior.

**Study notes**
- Mixed formatting across groups helps cover parser robustness while still focusing scenario on subid handling.

---

## `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config/etc/passwd`

**Purpose**
Defines account fixture before running `userdel` in a scenario where subuid exists but subgid is absent.

**Important symbols / configuration**
- Target user: `foo:x:1000:1000::/home/foo:/bin/false`.
- System/service users included for realism (`root`, `daemon`, `www-data`, `Debian-exim`, etc.).
- `foo` uses primary UID/GID 1000, matching group fixture.

**Dependencies**
- UID/GID linkage with `group` and `gshadow`.
- Password status details correspond to `shadow` (`foo:!` there).

**Integration role**
Primary identity source for `userdel`; deletion behavior begins from this record and cascades to related files.

**Risks**
- If `foo` UID/GID or name diverges from `subuid`/`group`, the test may exercise a different path than intended.
- Changing shell/home may affect side behaviors in broader userdel tests.

**Study notes**
- Presence of many non-target users likely ensures tools do not assume single-user/minimal databases.

---

## `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config/etc/shadow`

**Purpose**
Provides secure password-aging fixture corresponding to `/etc/passwd`.

**Important symbols / configuration**
- `foo:!` and `Debian-exim:!` indicate locked password entries.
- Most system users use `*` (non-login/service style).
- Standard aging fields (`12977:0:99999:7`) are populated consistently.

**Dependencies**
- Username set must match `passwd`.
- `foo` record must exist for full account dataset consistency before deletion.

**Integration role**
Allows `userdel` tests to validate removal/update behavior across password databases, not just `passwd`.

**Risks**
- Missing or mismatched `foo` line could shift test failure to shadow consistency checks.
- Altering lock markers may influence auth-related branches in utilities under test.

**Study notes**
- Root has a real hash while others are blocked; this mirrors typical fixture conventions in shadow tests.

---

## `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config/etc/subgid`

**Purpose**
Represents the key negative condition for this case: no subordinate GID allocation exists.

**Important symbols / configuration**
- File is empty.

**Dependencies**
- Contrasts with non-empty `subuid` for `foo`.

**Integration role**
Drives the `no_subgid` branch in `userdel` subid cleanup logic: user deletion should tolerate absence of subgid mapping.

**Risks**
- Any accidental entry here would invalidate the test premise.
- Some parsers may treat empty vs missing file differently; fixture depends on “present but empty” semantics if that is what harness expects.

**Study notes**
- This is the central differentiator of the scenario compared to paired subid tests.

---

## `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config/etc/subuid`

**Purpose**
Provides existing subordinate UID allocation for `foo` to verify selective cleanup behavior when only subuid exists.

**Important symbols / configuration**
- `foo:100000:10000` allocates a range of 10,000 subordinate UIDs starting at 100000.

**Dependencies**
- Username must match `passwd` target account (`foo`).
- Complementary with empty `subgid` to form asymmetric subid state.

**Integration role**
Validates that `userdel` handles/removes `foo`’s subuid entry correctly even when no corresponding subgid entry exists.

**Risks**
- Range format errors would cause parser failures unrelated to deletion semantics.
- Username mismatch would bypass intended cleanup path.

**Study notes**
- The asymmetry (`subuid` present, `subgid` absent) is likely the exact regression guard for this test case.


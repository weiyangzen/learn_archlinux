# Research: sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config/etc/gshadow

Source group: `group-007063-d0ae9bbc3988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config/etc/group`

- **Purpose**: Group database fixture for a Shadow test case (`22_usermod_create_subgid_range`) that likely exercises `usermod` behavior around subordinate GID allocation.
- **Important symbols/config**:
  - Standard system groups with fixed low GIDs (`root:0`, `daemon:1`, etc.).
  - Test account group `foo:x:1000:`.
  - Mixed membership entries (`adm`, `lp`, `fax`, `floppy`, `users`) provide nontrivial membership state.
  - `nogroup:x:65534:` gives high-reserved GID edge value.
- **Dependencies**:
  - Must align with `gshadow` group names and membership semantics.
  - Must align with `passwd` primary GIDs (e.g., `foo` uses GID `1000`).
- **Integration role**: Baseline `/etc/group` state consumed by test harness before running `usermod`; used to validate post-change group/subgid effects.
- **Risks**:
  - Inconsistency with `gshadow` can cause failures unrelated to subid logic.
  - Pre-existing `foo` group/GID can affect assumptions about newly created ranges.
- **Study notes**:
  - Compare this fixture with expected post-test `group`/`subgid` outputs to isolate what `usermod` is intended to create.
  - Membership noise appears intentional for regression coverage of unrelated fields.

## FILE: `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config/etc/gshadow`

- **Purpose**: Secure group database fixture paired with `/etc/group`.
- **Important symbols/config**:
  - Mostly locked groups (`*`), some admin/member fields populated (`sys`, `adm`, `tty`, `fax`, `cdrom`, `floppy`).
  - `foo:*::` exists, matching group presence in `/etc/group`.
  - `crontab:x::` and `Debian-exim:x::` differ from many `*` entries, adding variation.
- **Dependencies**:
  - Must stay name-synchronized with `/etc/group`.
  - Password/admin/member columns must remain parse-valid for Shadow tools.
- **Integration role**: Ensures `usermod` and related utilities run against realistic dual-file group state.
- **Risks**:
  - Drift vs `/etc/group` (missing/extra group names) can break test setup.
  - Member list mismatches may mask true subgid behavior with group-db errors.
- **Study notes**:
  - Validate whether test assertions care about `gshadow` updates or only `subgid`.
  - Keep focus on structural consistency rather than credential semantics in this fixture.

## FILE: `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config/etc/passwd`

- **Purpose**: User account fixture for the same subid/usermod scenario.
- **Important symbols/config**:
  - System accounts plus test user `foo:x:1000:1000::/home/foo:/bin/false`.
  - `foo` has local UID/GID 1000 and non-login shell, suitable for controlled mutation.
  - `nobody`/`65534` present as boundary-like account.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Names must match `/etc/shadow`.
- **Integration role**: Defines target user identity for `usermod` operation that is expected to trigger subordinate GID range creation.
- **Risks**:
  - If `foo` attributes differ from test assumptions (UID/GID/shell/home), subid creation path may not trigger as intended.
  - Incoherence with `shadow` can cause auth/account parsing failures.
- **Study notes**:
  - `foo` is the likely mutation subject; track any test script references to username vs UID.

## FILE: `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config/etc/shadow`

- **Purpose**: Password aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - `foo:!` and `Debian-exim:!` indicate locked password entries.
  - Most system accounts use `*`; root has hashed password.
  - Uniform aging fields (`12977:0:99999:7`) provide stable baseline.
- **Dependencies**:
  - Username set must match `/etc/passwd`.
  - Field formatting must satisfy Shadow parsers.
- **Integration role**: Supplies complete account database so `usermod` can execute in a realistic environment without missing-shadow errors.
- **Risks**:
  - Name mismatch with `/etc/passwd` can invalidate test setup.
  - Accidental edits to field count/order can cause parser rejection.
- **Study notes**:
  - This file likely is not the primary assertion target for subgid tests but is required scaffolding.

## FILE: `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config/etc/subgid`

- **Purpose**: Initial subordinate GID mapping state for test.
- **Important symbols/config**:
  - File is empty (no preassigned subgid ranges).
- **Dependencies**:
  - Consumed by `usermod` subid logic and Shadow subid parsers.
- **Integration role**: Critical precondition: test likely verifies that `usermod` creates a new subgid range from empty state.
- **Risks**:
  - If harness expects explicit newline/permissions and they differ, behavior may vary.
  - Empty baseline means allocator defaults become central to expected output.
- **Study notes**:
  - Compare with post-test artifact to infer allocator start/size policy.

## FILE: `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config/etc/subuid`

- **Purpose**: Initial subordinate UID mapping state in same fixture set.
- **Important symbols/config**:
  - File is empty.
- **Dependencies**:
  - May be read by shared subid logic even if test is subgid-focused.
- **Integration role**: Establishes “no existing subordinate ranges” environment consistently across UID/GID maps.
- **Risks**:
  - Unexpected coupling in `usermod` between subuid/subgid handling could affect results.
- **Study notes**:
  - Check whether this specific test asserts no changes to `subuid` while creating `subgid`; that would be an important regression guard.


# Research: sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config/etc/gshadow

Source group: `group-007131-a97595149279`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config/etc/group`
- **Purpose:** Group database fixture for a `shadow` subids test case (`usermod -w invalid range`).
- **Important symbols/config:** `foo:x:1000:` defines primary test user group; many system groups are present to mimic a realistic `/etc/group`.
- **Notable data points:** `foo` appears in secondary memberships (`adm`, `lp`, `fax`, `floppy`, `users`), giving non-trivial group state during mutation tests.
- **Dependencies:** Must stay coherent with `passwd` (GID 1000 for user `foo`) and `gshadow` (group admin/member lists).
- **Integration role:** Baseline auth/group state loaded by test harness before running `usermod` subid range validation.
- **Risks/study notes:** Intentional or accidental mismatches with `gshadow` can change behavior; preserve ordering/content unless the test explicitly expects normalization.

### `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group`.
- **Important symbols/config:** Entries for all groups; `foo:*::` exists; selected groups include admins/members (e.g., `adm`, `lp`, `fax`, `cdrom`, `floppy`).
- **Notable data points:** Some memberships differ from `/etc/group` (e.g., `tty` has `foo` here but empty in `group`), which may be deliberate fixture complexity.
- **Dependencies:** Coupled to `/etc/group`; tools under test may reconcile or validate both files.
- **Integration role:** Ensures test exercises code paths touching shadow-group semantics, not only plain group file parsing.
- **Risks/study notes:** Divergence between `group` and `gshadow` can introduce side effects unrelated to subid range logic; good candidate to verify if test failures appear non-deterministic.

### `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config/etc/passwd`
- **Purpose:** User account fixture for the same test scenario.
- **Important symbols/config:** Target account `foo:x:1000:1000::/home/foo:/bin/false`; system accounts included for realistic namespace.
- **Notable data points:** `foo` is non-login (`/bin/false`), minimizing unrelated auth behavior; primary group GID 1000 aligns with `/etc/group`.
- **Dependencies:** Must align with `/etc/shadow` entry for `foo` and with group/gshadow records.
- **Integration role:** Provides account identity that `usermod` operates on when testing `-w` (subgid/subuid range handling).
- **Risks/study notes:** Any UID/GID drift from subid ownership records (`foo:` in `subuid/subgid`) can invalidate test assumptions.

### `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config/etc/shadow`
- **Purpose:** Password-aging/auth shadow fixture corresponding to `passwd`.
- **Important symbols/config:** `foo:!:` and `Debian-exim:!:` indicate locked passwords; standard aging fields (`12977/99999/7`) across most accounts.
- **Notable data points:** `foo` exists and is locked, consistent with non-login test user setup.
- **Dependencies:** One-to-one username mapping with `passwd`.
- **Integration role:** Completes required account database set so `usermod` can run in a realistic environment without auth-file missing errors.
- **Risks/study notes:** If usernames diverge from `passwd`, account-modification tools may fail earlier than the intended subid validation path.

### `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config/etc/subgid`
- **Purpose:** Subordinate GID allocation fixture for `foo`.
- **Important symbols/config:** Single range `foo:100000:10000`.
- **Notable data points:** Only one `subgid` range exists, unlike `subuid` which has two ranges.
- **Dependencies:** Username must match `passwd`/`shadow` user `foo`.
- **Integration role:** Input to `usermod -w` validation logic for subordinate group ID ranges; likely part of invalid-range update test.
- **Risks/study notes:** Off-by-one or overlap semantics are typically sensitive here; single-range baseline helps isolate `-w` behavior.

### `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config/etc/subuid`
- **Purpose:** Subordinate UID allocation fixture central to invalid-range testing.
- **Important symbols/config:** Two ranges for same user: `foo:100000:10000` and `foo:200000:10000`.
- **Notable data points:** Multi-range state suggests test targets parsing/validation of range updates rather than first-time assignment.
- **Dependencies:** Must match `foo` identity from `passwd`; often processed in tandem with `subgid`.
- **Integration role:** Primary dataset for `usermod -w` failure-path exercise (invalid range input against existing allocations).
- **Risks/study notes:** Duplicate-owner multi-line layout is a key edge case; whitespace/order/format changes can alter parser behavior and expected diagnostics.


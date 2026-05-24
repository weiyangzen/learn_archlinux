# Research: sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/gshadow

Source group: `group-007075-dc31c1faf3e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/group`

- **Purpose**: Group database fixture for the `25_usermod_add_range` subids test; defines baseline supplemental groups and memberships before `usermod` operations.
- **Important symbols/config**:
  - System groups (`root`, `daemon`, etc.) with expected low GIDs.
  - User group `foo:x:1000:` aligns with user `foo` in `passwd`.
  - `users:x:100:foo` gives `foo` at least one explicit supplemental group.
- **Dependencies**:
  - Must stay coherent with [`gshadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/gshadow) for group metadata.
  - Links to [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/passwd) via usernames.
- **Integration role**: Input to NSS-style account/group resolution during test execution; affects `usermod` behavior when adding/removing ranges or memberships.
- **Risks**:
  - Membership divergence from `gshadow` can produce tool-dependent behavior.
  - Hardcoded IDs assume deterministic test environment.
- **Study notes**: Good fixture to verify whether `usermod` preserves unrelated group membership while modifying subid ranges.

## FILE: `sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/gshadow`

- **Purpose**: Secure group-shadow fixture paired with `group` for the same test case.
- **Important symbols/config**:
  - Mostly `*` locked group passwords.
  - Some entries include admins/members (e.g., `adm`, `fax`, `cdrom`), not always mirrored exactly in `group`.
  - `crontab`/`Debian-exim` use `x` instead of `*`, introducing variation.
- **Dependencies**:
  - Should correspond structurally to [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/group).
- **Integration role**: Exercises shadow-utils handling of gshadow parsing/consistency while subid operations run.
- **Risks**:
  - Intentional inconsistencies (e.g., `tty`, `users`) may trigger warnings or branch-specific behavior.
- **Study notes**: Useful for checking whether `usermod` touches only intended files/fields and leaves gshadow semantics intact.

## FILE: `sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/passwd`

- **Purpose**: User account baseline fixture.
- **Important symbols/config**:
  - Target user: `foo:x:1000:1000::/home/foo:/bin/false`.
  - System/service accounts with standard low UIDs and non-login shells.
  - `nobody` and `Debian-exim` included for realism.
- **Dependencies**:
  - Username/GID linkage with [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/group).
  - Password status in [`shadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/shadow).
- **Integration role**: Provides principal identity (`foo`) whose subordinate ID ranges are modified/tested.
- **Risks**:
  - If UID/GID drift from subuid/subgid owner name, test semantics change.
- **Study notes**: `foo` is non-login and locked in shadow, emphasizing identity metadata tests rather than authentication.

## FILE: `sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/shadow`

- **Purpose**: Password-aging/authentication state fixture corresponding to `passwd`.
- **Important symbols/config**:
  - `foo:!` and `Debian-exim:!` are locked.
  - Most service users use `*`.
  - Root has a hash; aging fields populated (`:12991:0:99999:7` pattern).
- **Dependencies**:
  - One-to-one username mapping with [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/passwd).
- **Integration role**: Ensures subid-related user modifications are tested in presence of realistic shadow states.
- **Risks**:
  - Any username mismatch with `passwd` can break account tool operations.
- **Study notes**: Authentication fields are mostly irrelevant to subid logic but important for realistic parser/path coverage.

## FILE: `sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/subgid`

- **Purpose**: Baseline subordinate GID allocation for `foo`.
- **Important symbols/config**:
  - `foo:100000:10000` => start `100000`, count `10000`.
- **Dependencies**:
  - Owner username must exist in [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/passwd).
  - Usually expected to track similar structure with [`subuid`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/subuid).
- **Integration role**: Direct target for `usermod` subid range add/change behavior under test.
- **Risks**:
  - Overlap/conflict logic is outside this fixture but likely central to test assertions.
- **Study notes**: Single-line minimal fixture isolates range-manipulation behavior.

## FILE: `sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/subuid`

- **Purpose**: Baseline subordinate UID allocation for `foo`.
- **Important symbols/config**:
  - `foo:100000:10000` mirrors `subgid`.
- **Dependencies**:
  - Username dependency on `passwd`; behavioral coupling with `subgid`.
- **Integration role**: Companion data for testing `usermod` add-range semantics across both UID and GID subordinate maps.
- **Risks**:
  - Any divergence from expected paired updates (`subuid` vs `subgid`) may indicate regression.
- **Study notes**: Symmetric with `subgid`, likely used to assert consistent dual-file updates by tooling.


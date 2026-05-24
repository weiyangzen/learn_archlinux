# Research: sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config/etc/gshadow

Source group: `group-007139-78407dcf6142`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config/etc/group`
- **Purpose**: Baseline group database for the test fixture.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:`; primary group IDs align with `passwd` users (notably `foo` GID 1000).
- **Dependencies**: Must stay consistent with `gshadow` group names and GIDs referenced by `passwd`.
- **Integration role**: Input state for `usermod`/subid test logic; establishes that `foo` already has a normal local group.
- **Risks**: Any group-name/GID drift versus `gshadow` or `passwd` can cause test failures unrelated to subid behavior.
- **Study notes**: No supplemental group memberships for `foo`; this keeps focus on account/subid behavior, not group membership side effects.

### FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config/etc/gshadow`
- **Purpose**: Shadowed group-password/admin data paired with `group`.
- **Important symbols/config**: Mostly `*` (locked/no usable group password). `crontab` and `Debian-exim` use `x`. `foo:*::` exists.
- **Dependencies**: Must mirror group names from `group` exactly.
- **Integration role**: Ensures group security metadata is present so account-management tools run in a realistic environment.
- **Risks**: Name mismatch with `group` would trigger consistency/parsing errors and obscure target test intent.
- **Study notes**: `foo` has no listed group admins/members here, reinforcing a minimal, controlled fixture.

### FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config/etc/passwd`
- **Purpose**: Account identity baseline for the test.
- **Important symbols/config**: `foo:x:1000:1000::/home/foo:/bin/false` (non-login shell). System accounts are standard Debian-like fixtures.
- **Dependencies**: Username/UID/GID must align with `shadow`, `group`, and `gshadow`.
- **Integration role**: Defines the target user (`foo`) that `usermod` likely operates on in this scenario.
- **Risks**: UID/GID or username inconsistency can break test setup before subuid/subgid logic is exercised.
- **Study notes**: `foo` appears intentionally non-interactive (`/bin/false`), matching a “locked/non-login” style setup.

### FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config/etc/shadow`
- **Purpose**: Password-aging and lock-state baseline.
- **Important symbols/config**: `foo:!:` and `Debian-exim:!:` indicate locked passwords; most system users use `*`; root has a hash.
- **Dependencies**: Must match usernames in `passwd`.
- **Integration role**: Critical to this test’s theme: target account is locked at password level while subid behavior is tested.
- **Risks**: If `foo` were not locked here, test semantics (“locked_subuid”) would change and could invalidate expectations.
- **Study notes**: Combined with `/bin/false`, `foo` is strongly constrained as a non-login account.

### FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config/etc/subgid`
- **Purpose**: Subordinate GID allocation file for user namespaces/subid tooling.
- **Important symbols/config**: Empty file.
- **Dependencies**: Consumed by shadow subid logic (`usermod`, `newgidmap`-related flows).
- **Integration role**: Establishes a zero-allocation starting state.
- **Risks**: Parser behavior for empty-but-existing file is under test implicitly; missing vs empty can matter in some code paths.
- **Study notes**: Emptiness likely intentional to validate whether locked-user operations avoid creating/updating subid ranges.

### FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config/etc/subuid`
- **Purpose**: Subordinate UID allocation file counterpart to `subgid`.
- **Important symbols/config**: Empty file.
- **Dependencies**: Used by `usermod` subuid management and related shadow subid code.
- **Integration role**: Same as `subgid`: clean baseline before the test action.
- **Risks**: If test expects “no allocation for locked account,” any unintended write here is a key regression signal.
- **Study notes**: Together with locked `foo`, this is the central fixture condition for this test case.


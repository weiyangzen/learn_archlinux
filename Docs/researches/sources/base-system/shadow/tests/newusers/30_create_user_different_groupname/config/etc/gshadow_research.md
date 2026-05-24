# Research: sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/config/etc/gshadow

Source group: `group-006708-c3bb2e063422`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `newusers` test case `30_create_user_different_groupname`, defining existing group namespace before mutation.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `bin`, etc.) with fixed low GIDs.
  - User-facing/shared groups: `users:x:100`, `nogroup:x:65534`.
  - Service/test-relevant groups: `crontab:x:101`, `Debian-exim:x:102`.
  - Format is canonical `name:passwd_placeholder:gid:members`.
- **Dependencies**:
  - Must stay UID/GID-consistent with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by `newusers`/shadow tools via NSS-style local files.
- **Integration role**: Acts as pre-state so the test can validate how `newusers` handles creating a user when username/groupname relationships differ from defaults.
- **Risks**:
  - Hardcoded numeric IDs may be brittle if test expectations assume distro-specific allocations.
  - Missing or reordered groups could change parser behavior in edge-case tests.
- **Study notes**:
  - Check whether the test asserts exact file content vs semantic state (existence/membership only).
  - Confirm which new group/user names are introduced by test input (not in this snippet).

## `config/etc/gshadow`
- **Purpose**: Secure-group counterpart to `group`, providing synchronized group entries for the same baseline.
- **Important symbols/config**:
  - One entry per group from `group`.
  - Mostly `*` password field (locked/no direct group password use).
  - `crontab` and `Debian-exim` use `x`, indicating shadowed/managed group password placeholder semantics.
  - Format: `name:passwd:admins:members`.
- **Dependencies**:
  - Name-level parity with `/etc/group` is required for shadow suite correctness.
  - Parsed by shadow utilities when updating group security metadata.
- **Integration role**: Ensures `newusers` operations can be validated against both group databases, not just `/etc/group`.
- **Risks**:
  - Desynchronization with `/etc/group` can produce failures unrelated to the target behavior.
  - Empty admin/member fields may hide membership-side effects unless explicitly asserted.
- **Study notes**:
  - Compare post-test updates to both `group` and `gshadow`; some tools update both atomically.

## `config/etc/passwd`
- **Purpose**: Baseline account database before running `newusers` in this scenario.
- **Important symbols/config**:
  - Standard system/service accounts with fixed UID:GID mappings.
  - `nobody:x:65534:65534` aligns with `nogroup` convention.
  - `Debian-exim:x:102:102` aligns with group fixture.
  - Shell choices (`/bin/sh`, `/bin/false`, `/bin/sync`) indicate expected non-login/service behavior.
- **Dependencies**:
  - Primary GIDs must exist in `group`.
  - Usernames must align with `shadow` entries.
- **Integration role**: Defines pre-existing users so `newusers` behavior (add vs conflict) can be evaluated deterministically.
- **Risks**:
  - If test input introduces a username already present here, failure reason shifts from groupname logic to duplicate-user logic.
  - Distro-flavored account set may make fixture portability assumptions implicit.
- **Study notes**:
  - Identify the exact newusers input file for this test to understand expected delta in passwd (new UID/GID and home/shell behavior).

## `config/etc/shadow`
- **Purpose**: Baseline password-aging/authentication metadata corresponding to `passwd`.
- **Important symbols/config**:
  - `root` has empty password hash field here; most others are locked (`*`), `Debian-exim` uses `!`.
  - Aging tuple pattern mostly `lastchg:12977/12991`, `min:0`, `max:99999`, `warn:7`.
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- **Dependencies**:
  - Entry-name parity with `passwd` is required.
  - Shadow tools rely on coherent update behavior when new users are added.
- **Integration role**: Provides auth metadata baseline so `newusers` can create/update shadow records during test execution.
- **Risks**:
  - Date fields are static epoch-day values; tests that compare exact numbers can become fragile if logic derives current day.
  - Mixed lock markers (`*` vs `!`) may matter if test indirectly touches account lock semantics.
- **Study notes**:
  - For this specific test intent, verify whether assertions check only presence of new shadow entry or also exact aging defaults.


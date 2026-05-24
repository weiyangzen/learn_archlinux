# Research: sources/base-system/shadow/tests/usertools/usermod/04_usermod_lock_already_locked_password1/config/etc/gshadow

Source group: `group-008030-eed9b565c2a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/04_usermod_lock_already_locked_password1/config/etc/group`

- **Purpose**: Fixture for `/etc/group` in a `usermod` test case; defines baseline supplementary group memberships.
- **Important symbols/config**:
  - Format: `group_name:x:GID:member1,member2`.
  - Test user/group present: `foo:x:1000:` and memberships like `adm`/`lp`/`fax`/`floppy`/`users`.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names/GIDs.
  - `foo` account in `passwd` depends on `foo` group (GID 1000) existing here.
- **Integration role**:
  - Supports NSS/group resolution while running the `usermod` test; mostly context, not the primary lock target.
- **Risks**:
  - Membership drift vs `gshadow` (some entries differ) can confuse tests if strict group-shadow consistency is enforced.
- **Study notes**:
  - For password lock behavior, this file is secondary; verify only that user/group identity is coherent for `foo`.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/04_usermod_lock_already_locked_password1/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) for the same test environment.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most group passwords are `*` (non-usable); `crontab` and `Debian-exim` use `x`.
  - `foo:*::` exists for group-private entry.
- **Dependencies**:
  - Group names must correspond to `/etc/group`.
  - Tools reading secure group metadata rely on this alongside `group`.
- **Integration role**:
  - Provides realistic full account DB state during `usermod` invocation, even if not directly modified by password lock operation.
- **Risks**:
  - Notable member-list mismatches with `/etc/group` can surface in strict validation paths.
- **Study notes**:
  - If test failures involve group consistency warnings, compare `group` vs `gshadow` before investigating `usermod -L` logic.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/04_usermod_lock_already_locked_password1/config/etc/passwd`

- **Purpose**: Base `/etc/passwd` fixture defining user identities, UIDs/GIDs, shells, and homes.
- **Important symbols/config**:
  - Test subject likely `foo:x:1000:1000::/home/foo:/bin/false`.
  - Password placeholder is `x`; actual password state is delegated to `/etc/shadow`.
  - System users included to mimic Debian-like baseline.
- **Dependencies**:
  - Primary GID links to `/etc/group` (`foo` group with GID 1000).
  - Password lock semantics depend on corresponding `/etc/shadow` line, not this file.
- **Integration role**:
  - Ensures `usermod` can resolve target account and preserve account metadata while mutating shadow password flags.
- **Risks**:
  - If `foo` missing or UID/GID mapping inconsistent, test may fail for identity resolution instead of lock behavior.
- **Study notes**:
  - In lock tests, expect little/no `passwd` changes; diffs should focus on `shadow`.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/04_usermod_lock_already_locked_password1/config/etc/shadow`

- **Purpose**: Core fixture for password-lock behavior under test (`usermod` on already locked password).
- **Important symbols/config**:
  - Format: `user:password:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:!oldpass:...` indicates `foo` is already locked (leading `!`).
  - `Debian-exim:!` shows another locked-style variant.
  - `*` entries for many system users indicate non-login/disabled password auth.
- **Dependencies**:
  - Must match users in `/etc/passwd`; `foo` entry is the key coupling for this test case.
- **Integration role**:
  - Primary assertion surface: test likely checks idempotent locking behavior (e.g., handling pre-locked `!oldpass` safely).
- **Risks**:
  - Incorrect lock-prefix handling can produce malformed states (`!!oldpass`, stripped hash/token, or unintended unlock/changes).
  - Legacy root hash (`$1$...`, MD5-crypt) is test-only but crypt-format-sensitive code may branch on it.
- **Study notes**:
  - Focus analysis on how `usermod -L` transforms leading `!` cases and whether non-target accounts remain untouched.


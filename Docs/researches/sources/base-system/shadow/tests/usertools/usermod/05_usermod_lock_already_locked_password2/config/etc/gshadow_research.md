# Research: sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/gshadow

Source group: `group-008033-7ad888a7de9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/group)
- Purpose: Primary group database fixture for a `usermod` test case focused on locking behavior when a password is already locked.
- Important symbols/config:
  - Standard `name:x:GID:members` format.
  - Test user `foo` exists as group `foo:x:1000:` and as member in several supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Core system groups and Debian-style service groups are present to simulate realistic `/etc/group`.
- Dependencies:
  - Must align with `/etc/passwd` for GID mappings (notably `foo` with GID `1000`).
  - Related private/admin metadata lives in `/etc/gshadow`.
- Integration role:
  - Used by account-management tooling during `usermod` execution to resolve and preserve group memberships while password lock logic runs.
- Risks:
  - Membership mismatches with `/etc/gshadow` can cause tool warnings or behavior differences depending on strictness.
- Study notes:
  - This fixture emphasizes broad, nontrivial group state so password-lock tests also cover “don’t break memberships” expectations.

### [sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/gshadow)
- Purpose: Secure group database companion fixture for the same `usermod` scenario.
- Important symbols/config:
  - `name:passwd:admins:members` format.
  - Mostly `*` or `x` in password field, indicating non-login/managed group passwords.
  - `foo` appears in selected member/admin slots (for example `fax`, `cdrom`, `tty`) to provide mixed privilege/membership cases.
- Dependencies:
  - Should correspond to `/etc/group` entries by group name and membership intent.
  - Used with shadow-aware group utilities during account changes.
- Integration role:
  - Ensures test exercises behavior when shadow-group metadata exists, not just plain group file handling.
- Risks:
  - Apparent membership divergences from `/etc/group` (for example `tty`/`users`) may be intentional edge coverage but can complicate assumptions in tooling.
- Study notes:
  - Presence of both `*` and `x` password markers is useful for validating parser tolerance across legacy/variant entries.

### [sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/passwd)
- Purpose: Account identity fixture with the key test signal for “already locked” state in passwd.
- Important symbols/config:
  - `name:passwd:UID:GID:GECOS:home:shell` format.
  - `foo:!blahblahblah:1000:1000::/home/foo:/bin/false` has `!` prefix in passwd field, indicating locked password marker.
  - `foo` is non-login (`/bin/false`), separating shell access from password-lock semantics.
- Dependencies:
  - UID/GID `1000` must match group file definitions (`foo` group).
  - Password authority may also involve `/etc/shadow`, creating a dual-source lock-state scenario.
- Integration role:
  - Provides one half of the lock-status inputs that `usermod` must interpret safely and idempotently.
- Risks:
  - If tooling prioritizes `/etc/shadow` over `/etc/passwd`, mixed lock markers can expose ordering/precedence bugs.
- Study notes:
  - This fixture likely targets “do not double-lock or corrupt hash prefixing” behavior when passwd already contains `!`.

### [sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/shadow)
- Purpose: Secure password database fixture that complements the passwd lock test condition.
- Important symbols/config:
  - `name:hash:lastchg:min:max:warn:inactive:expire:reserved` format.
  - `foo:blahblahblah:...` is not prefixed with `!` here, while passwd already has `!blahblahblah`.
  - Service/system accounts mostly use `*` or `!`, reflecting disabled auth entries.
- Dependencies:
  - Strongly coupled with `/etc/passwd` entry for `foo`; discrepancy is likely intentional to test lock-handling robustness.
  - Consumed by shadow-aware `usermod` code paths.
- Integration role:
  - Forces `usermod` logic to reconcile lock state across passwd/shadow without damaging existing hashes or markers.
- Risks:
  - Inconsistent lock markers across files can trigger regressions: duplicate `!`, wrong target file updated, or false “already locked” detection.
- Study notes:
  - This file is central to the `password2` variant: it appears designed to distinguish lock-state detection in passwd vs shadow.


# Research: sources/base-system/shadow/man/tr/man8/groupadd.8

Source group: `group-004507-acc12402577e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/man/tr/man8/groupadd.8`
- **Purpose**: Turkish man page for `groupadd(8)`, documenting creation of new groups and option behavior.
- **Important symbols/config**:
  - Options: `-g` (explicit GID), `-o` (allow non-unique GID with `-g`), `-r` (system group), `-f` (force/no-fail when group exists; alters `-g` conflict behavior).
  - GID policy described as defaulting above 500; `0-499` reserved for system accounts (historical convention).
- **Dependencies**:
  - Account DB files: `/etc/group`, `/etc/gshadow`.
  - Related tooling: `groupdel`, `groupmod`, `useradd`, `usermod`, etc.
- **Integration role**: Part of localized admin documentation for the `shadow` user/group management toolchain.
- **Risks**:
  - Historical numeric ranges and “Red Hat added” notes may not match modern distro defaults.
  - `-f` semantics can hide operator mistakes (group already exists / non-unique GID fallback).
- **Study notes**:
  - Compare with English upstream man page for drift.
  - Validate behavior against current `login.defs` and distro patches when using operationally.

### FILE: `sources/base-system/shadow/man/tr/man8/groupdel.8`
- **Purpose**: Turkish man page for `groupdel(8)`, documenting group deletion constraints.
- **Important symbols/config**:
  - Command form: `groupdel grup`.
  - Limitation: cannot remove a group that is any existing user’s primary group.
- **Dependencies**:
  - Writes `/etc/group`, `/etc/gshadow`.
  - References peer account-management commands.
- **Integration role**: Documents destructive group lifecycle action in the same `shadow` CLI set.
- **Risks**:
  - Warns admin must manually scan filesystems for orphaned GID ownership after deletion.
  - Operational failure if primary-group dependency is not resolved first.
- **Study notes**:
  - Pair with `groupmod`/`usermod` flows for safe pre-migration before deletion.

### FILE: `sources/base-system/shadow/man/tr/man8/groupmod.8`
- **Purpose**: Turkish man page for `groupmod(8)`, covering group rename/GID change.
- **Important symbols/config**:
  - Options: `-g` (new GID, unique unless `-o`), `-n` (new group name).
  - Notes reserved range `0-99` for system groups (historical statement).
- **Dependencies**:
  - Core files: `/etc/group`, `/etc/gshadow`.
  - Cross-command references to user/group admin suite.
- **Integration role**: Provides in-place mutation docs for groups, complementing add/delete pages.
- **Risks**:
  - Changing GID does **not** automatically retag all files globally; manual ownership correction is required.
  - Range guidance may be outdated on modern systems.
- **Study notes**:
  - Treat GID migration as a filesystem operation, not only an account DB edit.

### FILE: `sources/base-system/shadow/man/tr/man8/useradd.8`
- **Purpose**: Turkish man page for `useradd(8)`, covering new-user creation and defaults management (`-D` mode).
- **Important symbols/config**:
  - Creation options include identity/profile/home/shell/password/group controls (`-c -d -e -f -g -G -m -M -k -p -s -u -o -n -r`).
  - Defaults mode: `useradd -D` with `-b -e -f -g -s`.
  - Explicit mention of Red Hat behavior: per-user group creation unless `-n`; `-r` system-account behavior.
  - Config files: `/etc/default/useradd`, `/etc/login.defs`, `/etc/skel`.
- **Dependencies**:
  - Account DBs: `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`.
  - Uses `crypt(3)` format for `-p`.
- **Integration role**: Central entrypoint for provisioning users in the shadow suite, with policy inheritance from system config.
- **Risks**:
  - Man page shows duplicated `-g` description where one appears intended to be supplemental groups (`-G`), which can mislead readers.
  - UID/GID range guidance (`>99`, etc.) is legacy and distro-dependent.
  - Passing password hashes on CLI (`-p`) has exposure risk in process listings/history.
- **Study notes**:
  - Validate option semantics against current binary help/man to catch translation or historical drift.
  - Understand interplay between `-m/-M`, `/etc/login.defs`, and `/etc/skel` for deterministic home provisioning.

### FILE: `sources/base-system/shadow/man/tr/man8/userdel.8`
- **Purpose**: Turkish man page for `userdel(8)`, documenting user removal and optional file cleanup.
- **Important symbols/config**:
  - Syntax: `userdel [ -r ] kullanıcı`.
  - `-r` removes home directory and mail spool; does not clean other filesystems.
- **Dependencies**:
  - Edits `/etc/passwd`, `/etc/shadow`, `/etc/group`.
  - Operationally interacts with running processes and possibly NIS-managed identities.
- **Integration role**: Deprovisioning counterpart to `useradd/usermod` in lifecycle docs.
- **Risks**:
  - Fails/unsafe if user is logged in or has active processes.
  - Leaves residual files outside home unless admin performs manual cleanup.
  - NIS entries are not handled locally.
- **Study notes**:
  - Safe offboarding needs process termination + filesystem ownership sweep before/after `userdel`.

### FILE: `sources/base-system/shadow/man/tr/man8/usermod.8`
- **Purpose**: Turkish man page for `usermod(8)`, covering mutation of existing user attributes.
- **Important symbols/config**:
  - Options for profile/home/expiry/groups/login/shell/UID/password lock state (`-c -d -m -e -f -g -G -l -p -s -u -o -L -U`).
  - `-L/-U` lock/unlock by adding/removing leading `!` in encrypted password.
  - Notes on UID migration scope (home tree adjusted; external files may require manual changes).
- **Dependencies**:
  - Core DB files: `/etc/passwd`, `/etc/shadow`, `/etc/group`.
  - Related command ecosystem and `crypt(3)` format.
- **Integration role**: Mid-lifecycle account maintenance doc, bridging provisioning and deletion operations.
- **Risks**:
  - Same duplicated `-g` text issue appears where one section likely intended `-G`, creating ambiguity.
  - Renaming/changing UID for active users is constrained and can break ownership/process assumptions.
  - NIS, crontab ownership, and running jobs require manual/admin-side handling.
- **Study notes**:
  - For production changes, pair `usermod` with explicit checks: active sessions, file ownership outside home, scheduler/job metadata updates.


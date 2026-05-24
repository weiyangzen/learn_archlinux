# Research: sources/base-system/shadow/tests/subids/16_useradd_invalid_subgid_configuration2/config/etc/login.defs

Source group: `group-007039-a82df4137695`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose**: Baseline group database for the test fixture; provides canonical system groups and IDs used when `useradd` resolves primary/supplementary groups.
- **Important symbols/config**: Standard low GIDs (`root=0`, `daemon=1`, …), regular-user group `users:x:100`, sentinel `nogroup:x:65534`.
- **Dependencies**: Must stay consistent with `passwd` GID references and `gshadow` entries.
- **Integration role**: Gives `useradd` a realistic `/etc/group` state so failures can be attributed to subordinate GID config, not missing base groups.
- **Risks / study notes**: Drift between `group` and `gshadow` (or `passwd`) can create unrelated failures that mask the intended subgid validation path.

## `config/etc/gshadow`
- **Purpose**: Shadowed group metadata paired with `/etc/group` for group administration semantics.
- **Important symbols/config**: Mostly locked entries (`*`), with `crontab` and `Debian-exim` using `x`; empty admin/member lists throughout.
- **Dependencies**: 1:1 name alignment expected with `/etc/group`.
- **Integration role**: Completes group DB integrity checks some shadow tools perform before account operations.
- **Risks / study notes**: Inconsistency with `/etc/group` could fail early and hide the test target (invalid subgid configuration handling).

## `config/etc/login.defs`
- **Purpose**: Primary control file for `useradd` defaults and ID allocation policy in this fixture.
- **Important symbols/config**:
  - `UID_MIN 1000`, `UID_MAX 60000`
  - `GID_MIN 1000`, `GID_MAX 60000`
  - `SUB_GID_MIN 100000`
  - `SUB_GID_MAX 600100000`
  - `SUB_GID_COUNT 600100000`
  - `USERGROUPS_ENAB yes`
- **Dependencies**: Consumed by shadow utilities (`useradd` in particular), with subordinate ID state in `/etc/subgid`.
- **Integration role**: This is the likely fault-injection point for the test: subordinate GID allocation parameters are intentionally problematic relative to available range.
- **Risks / study notes**: `SUB_GID_COUNT` appears larger than the allocatable interval (`SUB_GID_MAX - SUB_GID_MIN + 1`), which should trigger validation/allocation failure logic; confirm exact parser/validator behavior in shadow source.

## `config/etc/passwd`
- **Purpose**: Baseline account database with only system/service users.
- **Important symbols/config**: No normal human user entries (UIDs mostly < 1000 except `nobody` 65534); shells mostly `/bin/sh`, service account `Debian-exim` with `/bin/false`.
- **Dependencies**: GIDs map into `/etc/group`; password state is delegated to `/etc/shadow`.
- **Integration role**: Ensures `useradd` runs in a clean namespace without preexisting target user collisions.
- **Risks / study notes**: Any UID/GID mismatch with `group` can introduce noise, but file looks internally conventional for a minimal Debian-like fixture.

## `config/etc/shadow`
- **Purpose**: Password-aging/auth shadow data corresponding to `/etc/passwd`.
- **Important symbols/config**: Most service users locked (`*`), `Debian-exim` disabled (`!`), root has empty hash field.
- **Dependencies**: Must align by username with `/etc/passwd`.
- **Integration role**: Provides complete NSS/auth fixture so account-creation tests focus on subid logic, not missing shadow state.
- **Risks / study notes**: Root empty password is test-fixture permissive behavior; not relevant to subgid path but important if tests accidentally invoke authentication-sensitive flows.

## `config/etc/subgid`
- **Purpose**: Existing subordinate GID allocation table (seed state).
- **Important symbols/config**: Empty file (no allocations).
- **Dependencies**: Used together with `login.defs` subordinate GID knobs.
- **Integration role**: Forces allocator to rely purely on policy/range calculations rather than conflict resolution with existing mappings.
- **Risks / study notes**: Empty state is useful for isolating config validation; if test still fails, cause is likely config sanity rather than overlap detection.

## `config/etc/subuid`
- **Purpose**: Existing subordinate UID allocation table (control/neutral companion file).
- **Important symbols/config**: Empty file.
- **Dependencies**: Relevant to subuid flows; indirect here since test name targets subgid.
- **Integration role**: Keeps environment symmetrical and minimal while avoiding unrelated subuid side effects.
- **Risks / study notes**: If code path validates both subuid/subgid configs together, empty `subuid` ensures no preexisting mapping interference.


# Research: sources/base-system/shadow/tests/grouptools/groupmod/03_groupmod_change_gid_no_gshadow_group/config/etc/login.defs

Source group: `group-006170-27189b5fc819`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- Purpose: Primary group database fixture for a `groupmod` test case focused on changing GID when the corresponding `gshadow` entry is missing.
- Important symbols/configuration:
  - Standard system groups (`root`, `daemon`, etc.) with expected low numeric GIDs.
  - Test-relevant entry: `foo:x:1000:` exists here.
  - `users:x:100:` and `nogroup:x:65534:` establish boundary-style/common distro defaults.
- Dependencies: Parsed by `groupmod` and NSS/group file handling logic; consistency is expected against `/etc/gshadow`.
- Integration role: Acts as the source of truth for group IDs during the test mutation (`foo` likely target).
- Risks:
  - `foo` exists in `group` but not in `gshadow`, which can trigger sync/error-path behavior.
  - Static numeric IDs can collide with assumptions if test harness reuses host state improperly.
- Study notes: Key invariant for this scenario is intentional `group`/`gshadow` divergence for `foo`.

### `config/etc/gshadow`
- Purpose: Shadow group database fixture paired with `group`; used to test behavior when a group entry is absent from `gshadow`.
- Important symbols/configuration:
  - Many groups mirror `/etc/group` with `*` or `x` password markers.
  - Notably missing: no `foo` entry.
- Dependencies: Used by shadow-utils group tools for secure group metadata synchronization/validation.
- Integration role: Provides the negative condition implied by test name (`no_gshadow_group`).
- Risks:
  - Tools may fail hard, warn, or auto-repair depending on implementation/config; this file drives that branch.
- Study notes: Compare expected post-`groupmod` behavior: whether `gshadow` is updated, regenerated, or left untouched.

### `config/etc/login.defs`
- Purpose: Global shadow-utils/login policy fixture; supplies defaults/ranges used by account/group management tools.
- Important symbols/configuration:
  - `GID_MIN 100`, `GID_MAX 60000` constrain normal group allocation range.
  - `UID_MIN 1000`, `UID_MAX 60000` define user allocation range.
  - `USERGROUPS_ENAB yes` and other policy flags present but mostly orthogonal to this specific test.
- Dependencies: Read by shadow utilities (`groupadd/groupmod/useradd/...`) for policy decisions.
- Integration role: Ensures deterministic tool behavior in test environment rather than host defaults.
- Risks:
  - If the test changes GID outside configured bounds, behavior may differ by tool/version.
  - Many options are PAM-obsoleted; relying on them for auth behavior would be misleading.
- Study notes: For this case, `GID_MIN/GID_MAX` are the most relevant knobs.

### `config/etc/passwd`
- Purpose: User account fixture to provide UID/GID mappings during group operations.
- Important symbols/configuration:
  - System users mapped to matching primary GIDs.
  - No user with primary group `foo` (GID 1000) is present.
- Dependencies: Consulted when tools evaluate impacts of group changes on user primary/supplementary IDs.
- Integration role: Supports a controlled scenario where target group may have no direct user primary-group linkage.
- Risks:
  - Absence of `foo`-linked users means test won’t exercise user-record rewrite paths.
- Study notes: Useful for isolating pure group/gshadow consistency behavior from passwd update logic.

### `config/etc/shadow`
- Purpose: Password shadow fixture accompanying `/etc/passwd`; required for realistic account database set.
- Important symbols/configuration:
  - Mostly locked/system-style hashes (`*`, `!`), with a real hash for `root`.
  - Aging fields populated (`max 99999`, `warn 7`) in classic format.
- Dependencies: Used by login/account tools; indirectly relevant to full shadow-utils environment fidelity.
- Integration role: Completes the minimal `/etc` account dataset expected by many shadow tool test harnesses.
- Risks:
  - Contains hash-like sensitive material (even if test-only); should remain confined to fixture context.
- Study notes: Not central to `groupmod` GID-change logic, but prevents unrelated failures from missing shadow data.


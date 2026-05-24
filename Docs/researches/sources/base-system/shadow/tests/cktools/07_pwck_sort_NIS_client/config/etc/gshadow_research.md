# Research: sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/config/etc/gshadow

Source group: `group-004846-9827b7e31b4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/config/etc/group`

- **Purpose**: Test fixture for `group` in a `pwck`/`cktools` scenario involving **sorting + NIS client syntax**.
- **Important symbols/config**:
  - Standard `name:x:GID:members` format.
  - Local groups plus NIS inclusion entries: `+:::`, `+miquels:::`, `+foo:::`.
  - `users:x:100:foo` ties user `foo` into supplemental group membership.
- **Dependencies**:
  - Must align with `gshadow` group names.
  - GIDs referenced by `passwd` primary groups should exist here.
  - NIS behavior depends on NSS/NIS parsing support in tooling.
- **Integration role**:
  - Provides group database input to checks that likely validate ordering and NIS handling.
  - Mix of local + NIS entries helps exercise merge/precedence logic.
- **Risks/edge cases**:
  - `+` entries can alter effective group set depending on runtime NSS config.
  - Potential local/NIS name overlap (`foo`) can expose precedence bugs.
- **Study notes**:
  - Compare ordering expectations (name vs numeric ID vs preserve-file-order).
  - Verify how `pwck`/related tools treat multiple `+` forms (global include vs named include).

### FILE: `sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/config/etc/gshadow`

- **Purpose**: Companion `gshadow` fixture for the same NIS-client sorting test.
- **Important symbols/config**:
  - `group:password:admins:members` format.
  - Mostly `*` (locked/no usable group password), with `x` for `crontab` and `Debian-exim`.
  - Contains `+:::` NIS include marker.
- **Dependencies**:
  - Should correspond to `/etc/group` names for consistency checks.
  - Tool behavior may depend on whether NIS marker coverage matches `group` exactly.
- **Integration role**:
  - Lets integrity checks compare `group` vs `gshadow` while NIS markers are present.
- **Risks/edge cases**:
  - NIS entries are not symmetric with `group` (`+miquels`, `+foo` absent here), which may be intentional to test warnings/errors.
  - Nonstandard password marker usage (`x` in gshadow field) can trigger parser/path differences.
- **Study notes**:
  - Inspect whether the tested tool requires strict one-to-one NIS marker parity between `group` and `gshadow`.

### FILE: `sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/config/etc/passwd`

- **Purpose**: `passwd` fixture intentionally arranged to test account checks with **unsorted entries and NIS client directives**.
- **Important symbols/config**:
  - `name:x:UID:GID:GECOS:home:shell` format.
  - Not in canonical sorted order (`root` appears after several accounts).
  - NIS lines: `+miquels::::::` and `+:*:::::/etc/NoShell` (wildcard include with forced shell).
- **Dependencies**:
  - Primary GIDs should map to `/etc/group`.
  - Password field `x` implies credential source in `/etc/shadow`.
- **Integration role**:
  - Core input for `pwck`-style validation of ordering, field sanity, and NIS include semantics.
- **Risks/edge cases**:
  - NIS wildcard include may redefine behavior for many users.
  - Account shells (`/bin/false`, `/etc/NoShell`) can affect interpretation in auth/account tools.
- **Study notes**:
  - Check whether test expects normalization/sort warnings vs hard failures.
  - Correlate `+miquels` here with NIS-related entries in other files (they are intentionally non-identical).

### FILE: `sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/config/etc/shadow`

- **Purpose**: `shadow` fixture paired with the above `passwd`, including NIS-style entries.
- **Important symbols/config**:
  - `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` uses an MD5-crypt hash (`$1$...`), many system users use `*`, some locked with `!`.
  - NIS markers: `+:::::::` and `+foo2:!:::::::`.
- **Dependencies**:
  - Must correspond to local `passwd` names for consistency checks.
  - NIS handling depends on NSS/shadow tool support for `+` entries.
- **Integration role**:
  - Enables tests for shadow/passwd coherence under NIS client rules and ordering checks.
- **Risks/edge cases**:
  - `+foo2` appears without a matching local passwd entry; likely intentional for validation behavior.
  - Mixed lock markers (`*` vs `!`) can expose subtle policy differences in parsers.
- **Study notes**:
  - Validate expected treatment of NIS `+` entries in `shadow` relative to `passwd` (`+miquels` vs `+foo2` mismatch).


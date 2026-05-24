# Research: sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/data/gshadow

Source group: `group-004693-a74cd600dfa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/data/group`
- **Purpose**: Static test fixture for `/etc/group` inside a chrooted `groupadd --root` test case.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:members`.
  - Contains standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus test-oriented entries:
    - `foo:x:1000:`
    - `myuser:x:424242:`
  - `nogroup` at `65534` checks high reserved GID behavior.
- **Dependencies**:
  - Consumed by shadow test harness and `groupadd` logic that parses/writes group database.
  - Expected to stay aligned with companion `gshadow` fixture.
- **Integration role**:
  - Provides baseline namespace/GID occupancy so tests can validate creation, collision handling, and file update behavior under `--root`.
- **Risks**:
  - Existing `foo` at GID `1000` can trigger “already exists” or GID-conflict paths depending on test inputs.
  - Divergence from `gshadow` entries can produce false failures not related to target behavior.
- **Study notes**:
  - Focus on how test assertions treat preexisting high/custom GIDs (`424242`) and common local-user GID (`1000`).
  - Verify whether membership field emptiness is intentional for all groups in this scenario.

### FILE: `sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/data/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for the same chroot `groupadd --root` test, modeling secure group metadata.
- **Important symbols/config**:
  - Format: `group_name:passwd:admins:members`.
  - Most groups use `*` (typically locked/no direct group password).
  - Specific entries use different states:
    - `crontab:x::`
    - `Debian-exim:x::`
    - `myuser:x::`
    - `foo:!::` (explicitly locked marker variant).
- **Dependencies**:
  - Parsed/updated alongside `group`; test correctness depends on synchronized group name presence across both files.
- **Integration role**:
  - Validates that `groupadd` updates secure group DB correctly in chroot mode, not only `/etc/group`.
- **Risks**:
  - Mixed password markers (`*`, `x`, `!`) can expose parser/normalization edge cases.
  - Missing or mismatched group entries relative to `group` can break atomic update expectations.
- **Study notes**:
  - Track whether the test expects preservation vs normalization of existing password markers.
  - Check if assertions include lock-state behavior for newly added groups in `gshadow`.


# Research: sources/base-system/shadow/tests/usertools/55_userdel_busy_user/config/etc/gshadow

Source group: `group-007527-6d10fd069834`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/55_userdel_busy_user/config/etc/group`
- **Purpose**: Test fixture for `/etc/group` in `55_userdel_busy_user`; defines baseline local groups and membership state before/after `userdel` behavior checks.
- **Important symbols/configuration**:
  - `foo:x:1000:` defines primary private group for user `foo` (GID 1000).
  - `users:x:100:foo` makes `foo` a supplementary member of `users`.
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) provide realistic distro-like context.
- **Dependencies**: Parsed by libc NSS `files` backend and shadow utilities (`userdel`, `groupdel`, `gpasswd`-related checks).
- **Integration role**: Works with `passwd/gshadow/shadow` fixtures to simulate a complete account DB for the busy-user deletion scenario.
- **Risks**:
  - Membership consistency must match `gshadow`; drift can cause tool warnings/failures in strict checks.
- **Study notes**:
  - Focus on what `userdel` is expected to remove/update: user entry, private group handling, supplementary membership cleanup.

### `sources/base-system/shadow/tests/usertools/55_userdel_busy_user/config/etc/gshadow`
- **Purpose**: Secure group database companion for the same test fixture.
- **Important symbols/configuration**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (no usable group password).
  - `foo:*::` present for GID 1000 group.
- **Dependencies**: Used by shadow suite tools when group security data is enabled; must align with `/etc/group`.
- **Integration role**: Validates that account/group operations in tests can touch both public and secure group files.
- **Risks**:
  - `users` has no explicit members here while `/etc/group` lists `foo`; this inconsistency may be intentional for fixture behavior but is a potential fragility point.
- **Study notes**:
  - Check whether the test asserts tolerant behavior under mild `group`/`gshadow` divergence.

### `sources/base-system/shadow/tests/usertools/55_userdel_busy_user/config/etc/passwd`
- **Purpose**: Test fixture for account identities and shell/home metadata.
- **Important symbols/configuration**:
  - `foo:x:1000:1000:::/bin/bash` is the target account (UID/GID 1000), with empty GECOS and empty home path.
  - Includes common system/service accounts to mimic a realistic environment.
- **Dependencies**: Core input for `userdel`; cross-referenced with `/etc/group` (GID/member cleanup) and `/etc/shadow` (password aging entry removal).
- **Integration role**: Source of truth for user existence and UID/GID mapping during deletion tests.
- **Risks**:
  - Empty home for `foo` may affect tests that expect home-directory deletion behavior (`-r`) unless intentionally excluded.
- **Study notes**:
  - Identify whether the test is strictly about “busy user cannot be deleted” vs broader cleanup semantics.

### `sources/base-system/shadow/tests/usertools/55_userdel_busy_user/config/etc/shadow`
- **Purpose**: Secure password/aging fixture corresponding to `/etc/passwd`.
- **Important symbols/configuration**:
  - `foo` has an MD5-style hash (`$1$...`) and standard aging fields.
  - `Debian-exim:!:` indicates locked account.
  - `root` and `foo` share the same hash string in this fixture.
- **Dependencies**: Consumed by shadow-aware account tools for authentication state and aging metadata handling.
- **Integration role**: Ensures `userdel` path can validate/delete users that have shadow entries and normal aging fields.
- **Risks**:
  - Old hash format is fine for fixtures but not representative of modern production defaults.
- **Study notes**:
  - In this test family, shadow entry removal consistency is likely as important as `passwd` removal when deletion succeeds.


# Research: sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/data/userdel.err

Source group: `group-008016-70071f48b4a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/data/group`
- **Purpose**: Fixture for `/etc/group` in a `userdel` test scenario.
- **Important symbols/config**: Standard system groups with fixed GIDs; no explicit `foo` user/group entry in this static snapshot.
- **Dependencies**: Must stay name/GID-consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role**: Provides baseline group database so the test can verify user deletion behavior without unintended group-file side effects.
- **Risks**: Distro-specific group set/IDs could make assumptions brittle if reused outside this Debian-like fixture.
- **Study notes**: Empty member lists everywhere suggest the test is focused on home-dir/symlink behavior, not supplementary group membership cleanup.

### `sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/data/gshadow`
- **Purpose**: Fixture for `/etc/gshadow` paired with the `group` file.
- **Important symbols/config**: Most entries use `*` in password field; `crontab` and `Debian-exim` use `x` (notable, potentially intentional edge formatting).
- **Dependencies**: One-to-one group name alignment with `group`; parser behavior depends on valid gshadow field structure.
- **Integration role**: Ensures `userdel` path is exercised with both group metadata files present.
- **Risks**: Any `group`/`gshadow` drift can cause unrelated parse/update failures that mask the homedir-symlink test intent.
- **Study notes**: No admins/members listed, keeping this fixture minimal and deterministic.

### `sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/data/passwd`
- **Purpose**: Fixture for `/etc/passwd`.
- **Important symbols/config**: Only system/service accounts plus `nobody`; no visible `foo` account; homes mostly service paths, shells mostly `/bin/sh`.
- **Dependencies**: Username alignment with `shadow`; GID references depend on `group`.
- **Integration role**: Baseline account database before test actions (likely setup steps outside this file add/delete the target user).
- **Risks**: Running this fixture standalone may be confusing since expected stderr references `/home/foo` but no `foo` is present here.
- **Study notes**: Indicates this test likely validates behavior during a staged mutation, not purely static file comparison.

### `sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/data/shadow`
- **Purpose**: Fixture for `/etc/shadow`.
- **Important symbols/config**: `root` has a real hash (`$1$...`, MD5-crypt format); many accounts are locked with `*`; `Debian-exim` uses `!`; standard aging fields populated.
- **Dependencies**: Must match `passwd` usernames exactly for shadow-tool consistency.
- **Integration role**: Supports `userdel` execution in a realistic auth-db state.
- **Risks**: Real-looking hash material in test data may trigger policy concerns in stricter environments, even if non-production.
- **Study notes**: Aging values are old/static and likely irrelevant to this specific symlink-removal behavior.

### `sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/data/userdel.err`
- **Purpose**: Golden stderr expectation for the test.
- **Important symbols/config**: Exact message: `userdel: /home/foo is a symbolic link, not removing`.
- **Dependencies**: Coupled to `userdel` stderr wording and to a setup where target home is a symlink.
- **Integration role**: Primary assertion artifact proving safe behavior: do not recursively remove symlinked home dirs.
- **Risks**: Fragile to message-text changes (localization, punctuation, upstream wording updates).
- **Study notes**: This file captures the core safety contract being tested in this case.

